from flask import Flask, request, jsonify, session
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, date, timedelta, timezone

from sqlalchemy.orm import Mapped, mapped_column
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here' # Used for singing creds

app.permanent_session_lifetime = timedelta(days=30)  

app.config.update(
    REMEMBER_COOKIE_DURATION=timedelta(days=30),
    REMEMBER_COOKIE_SECURE=False,        # Set to True in production (HTTPS)
    REMEMBER_COOKIE_HTTPONLY=True,
    REMEMBER_COOKIE_SAMESITE="Lax",     # or "None" if you must do cross-site; then require HTTPS
    SESSION_COOKIE_SECURE=False,         # Set to True in production (HTTPS)
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
)
CORS(app,
    supports_credentials=True,                 # adds Access-Control-Allow-Credentials: true
    origins=["http://localhost:3001/"], # SET ALLOWED ORIGINS!
    methods=["GET","POST","PUT","DELETE","OPTIONS"],
    allow_headers=["Content-Type","Authorization"],
    expose_headers=["Content-Type"]
)



db_path = os.path.join(app.instance_path, "app.db")
app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{db_path}"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Flask 2.x specific configurations
app.config['JSON_SORT_KEYS'] = False
app.config['JSONIFY_PRETTYPRINT_REGULAR'] = True

CORS(app)
db = SQLAlchemy(app)
login_manager = LoginManager()
login_manager.init_app(app)

# Database Models
class User(UserMixin, db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(db.String(80), unique=True, nullable=False)
    email: Mapped[str] = mapped_column(db.String(120), unique=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(db.String(120), nullable=False)
    avatar_url: Mapped[str] = mapped_column(db.String(200), default='https://via.placeholder.com/150')
    created_at: Mapped[datetime] = mapped_column(db.DateTime, default=datetime.utcnow)
    
    habits = db.relationship('Habit', backref='user', lazy=True)
    habit_logs = db.relationship('HabitLog', backref='user', lazy=True)

class Habit(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(db.String(100), nullable=False)
    schedule: Mapped[str] = mapped_column(db.String(50), nullable=False)  # daily, weekly
    weekday: Mapped[str] = mapped_column(db.String(20), nullable=True)  # Monday, Tuesday, etc. (for weekly habits)
    user_id: Mapped[int] = mapped_column(db.ForeignKey('user.id'), nullable=False)
    created_at: Mapped[datetime] = mapped_column(db.DateTime, default=datetime.now(timezone.utc))
    
    habit_logs = db.relationship(
        'HabitLog',
        backref='habit',
        lazy=True,
        cascade='all, delete-orphan'
    )

class HabitLog(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    habit_id: Mapped[int] = mapped_column(db.ForeignKey('habit.id'), nullable=False)
    user_id: Mapped[int] = mapped_column(db.ForeignKey('user.id'), nullable=False)
    date: Mapped[date] = mapped_column(db.Date, nullable=False)
    completed: Mapped[bool] = mapped_column(db.Boolean, default=False)
    created_at: Mapped[datetime] = mapped_column(db.DateTime, default=datetime.now(timezone.utc))

@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))

# Error handlers for Flask 2.x
@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500

@app.errorhandler(400)
def bad_request(error):
    return jsonify({'error': 'Bad request'}), 400

# Routes
@app.route('/api/auth/register', methods=['POST'])
def register():
    data = request.get_json()
    
    # Input validation for Flask 2.x
    if not data or not all(key in data for key in ['username', 'email', 'password']):
        return jsonify({'error': 'Missing required fields'}), 400
    
    if len(data['username']) < 3:
        return jsonify({'error': 'Username must be at least 3 characters long'}), 400
    
    if len(data['password']) < 6:
        return jsonify({'error': 'Password must be at least 6 characters long'}), 400
    
    if db.session.query(User).filter_by(username=data['username']).first():
        return jsonify({'error': 'Username already exists'}), 400
    
    if db.session.query(User).filter_by(email=data['email']).first():
        return jsonify({'error': 'Email already exists'}), 400
    
    user = User(
        username=data['username'],
        email=data['email'],
        password_hash=generate_password_hash(data['password'])
    )
    
    db.session.add(user)
    db.session.commit()
    
    return jsonify({'message': 'User created successfully', 'user_id': user.id}), 201

@app.route('/api/auth/login', methods=['POST'])
def login():
    data = request.get_json() or {}

    print(f"\n\n login data: {data} \n\n")
    
    if not data or not all(key in data for key in ['username', 'password']):
        return jsonify({'error': 'Missing username or password'}), 400

    username = data.get('username')
    password = data.get('password')
    remember_me = bool(data.get('remember_me', False))

    # Look up and verify the user
    user = db.session.query(User).filter_by(username=username).first()
    if not user or not check_password_hash(user.password_hash, password):
        return jsonify({'error': 'Invalid credentials'}), 401

    # Store data in the Flask session
    session['user_id'] = user.id
    session['username'] = user.username
    session.permanent = remember_me  # only set long-lived cookie if user asked for it

    login_user(user)

    print(f"\n\n LOGIN SUCCESSFUL: session: {session} \n\n")

    return jsonify({
        'message': 'Login successful',
        'user': {'id': user.id, 'username': user.username},
        'remember_me': remember_me
    })


@app.route('/api/auth/logout', methods=['POST'])
@login_required
def logout():
    session.clear()
    logout_user()
    return jsonify({'message': 'Logout successful'})

@app.route('/api/habits', methods=['GET'])
@login_required
def get_habits():
    habits = db.session.query(Habit).filter_by(user_id=current_user.id).all()

    return jsonify([{
        'id': habit.id,
        'name': habit.name,
        'schedule': habit.schedule,
        'weekday': habit.weekday,
        'created_at': habit.created_at.isoformat()
    } for habit in habits])

@app.route('/api/habits', methods=['POST'])
@login_required
def create_habit():
    data = request.get_json()

    print("\n\n\n Data: ", data, end="\n\n\n")
    
    # Input validation for Flask 2.x
    if not data or not all(key in data for key in ['name', 'schedule']):
        return jsonify({'error': 'Missing required fields: name and schedule'}), 400
    
    if len(data['name'].strip()) < 1:
        return jsonify({'error': 'Habit name cannot be empty'}), 400
    
    valid_schedules = ['daily', 'weekly']
    if data['schedule'] not in valid_schedules:
        return jsonify({'error': f'Schedule must be one of: {", ".join(valid_schedules)}'}), 400
    
    # Additional validation for weekly habits
    if data['schedule'] == 'weekly':
        if not data.get('weekday'):
            return jsonify({'error': 'Weekly habits require weekday'}), 400
        
        valid_weekdays = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        if data['weekday'] not in valid_weekdays:
            return jsonify({'error': f'Weekday must be one of: {", ".join(valid_weekdays)}'}), 400
    
    habit = Habit(
        name=data['name'].strip(),
        schedule=data['schedule'],
        weekday=data.get('weekday'),
        user_id=current_user.id
    )
    
    db.session.add(habit)
    db.session.commit()
    
    return jsonify({
        'id': habit.id,
        'name': habit.name,
        'schedule': habit.schedule,
        'weekday': habit.weekday,
        'created_at': habit.created_at.isoformat()
    }), 201

@app.route('/api/habits/<int:habit_id>', methods=['PUT'])
@login_required
def update_habit(habit_id):
    habit = db.session.query(Habit).filter_by(id=habit_id, user_id=current_user.id).first()
    if not habit:
        return jsonify({'error': 'Habit not found'}), 404
    
    data = request.get_json()
    
    # Validate weekly habit requirements
    if data.get('schedule') == 'weekly':
        if not data.get('weekday'):
            return jsonify({'error': 'Weekly habits require weekday'}), 400
        
        valid_weekdays = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        if data['weekday'] not in valid_weekdays:
            return jsonify({'error': f'Weekday must be one of: {", ".join(valid_weekdays)}'}), 400
    
    habit.name = data.get('name', habit.name)
    habit.schedule = data.get('schedule', habit.schedule)
    habit.weekday = data.get('weekday', habit.weekday)
    
    db.session.commit()
    return jsonify({'message': 'Habit updated successfully'})

@app.route('/api/habits/<int:habit_id>', methods=['DELETE'])
@login_required
def delete_habit(habit_id):
    habit = db.session.query(Habit).filter_by(id=habit_id, user_id=current_user.id).first()
    if not habit:
        return jsonify({'error': 'Habit not found'}), 404
    
    db.session.delete(habit)
    db.session.commit()
    return jsonify({'message': 'Habit deleted successfully'})

@app.route('/api/tracker/<date_str>', methods=['GET'])
@login_required
def get_tracker_data(date_str):
    try:
        target_date = datetime.strptime(date_str, '%Y-%m-%d').date()
    except ValueError:
        return jsonify({'error': 'Invalid date format'}), 400
    
    habits = db.session.query(Habit).filter_by(user_id=current_user.id).all()
    tracker_data = []
    
    for habit in habits:
        log = db.session.query(HabitLog).filter_by(
            habit_id=habit.id,
            user_id=current_user.id,
            date=target_date
        ).first()
        
        tracker_data.append({
            'habit_id': habit.id,
            'habit_name': habit.name,
            'completed': log.completed if log else False,
            'date': date_str
        })
    
    return jsonify(tracker_data)

@app.route('/api/tracker/<date_str>', methods=['POST'])
@login_required
def track_habit(date_str):
    try:
        target_date = datetime.strptime(date_str, '%Y-%m-%d').date()
    except ValueError:
        return jsonify({'error': 'Invalid date format'}), 400
    
    data = request.get_json()
    habit_id = data.get('habit_id')
    completed = data.get('completed', False)
    
    habit = db.session.query(Habit).filter_by(id=habit_id, user_id=current_user.id).first()
    if not habit:
        return jsonify({'error': 'Habit not found'}), 404
    
    existing_log = db.session.query(HabitLog).filter_by(
        habit_id=habit_id,
        user_id=current_user.id,
        date=target_date
    ).first()
    
    if existing_log:
        existing_log.completed = completed
    else:
        new_log = HabitLog(
            habit_id=habit_id,
            user_id=current_user.id,
            date=target_date,
            completed=completed
        )
        db.session.add(new_log)
    
    db.session.commit()
    return jsonify({'message': 'Habit tracked successfully'})

@app.route('/api/statistics', methods=['GET'])
@login_required
def get_statistics():
    # Get date range from query parameter
    days = request.args.get('days', '30', type=int)
    end_date = date.today()
    start_date = end_date - timedelta(days=days-1)
    
    # Get all habits for the user
    habits = db.session.query(Habit).filter_by(user_id=current_user.id).all()
    
    # Calculate completion rates
    habit_stats = []
    for habit in habits:
        total_days = days
        completed_days = db.session.query(HabitLog).filter_by(
            habit_id=habit.id,
            user_id=current_user.id,
            completed=True
        ).filter(
            HabitLog.date >= start_date,
            HabitLog.date <= end_date
        ).count()
        
        completion_rate = (completed_days / total_days) * 100 if total_days > 0 else 0
        
        habit_stats.append({
            'habit_name': habit.name,
            'completion_rate': round(completion_rate, 2),
            'completed_days': completed_days,
            'total_days': total_days
        })
    
    # Get daily completion data for line chart
    daily_completions = []
    current_date = start_date
    while current_date <= end_date:
        day_completions = db.session.query(HabitLog).filter_by(
            user_id=current_user.id,
            date=current_date,
            completed=True
        ).count()
        
        daily_completions.append({
            'date': current_date.isoformat(),
            'completions': day_completions
        })
        
        current_date += timedelta(days=1)
    
    return jsonify({
        'habit_stats': habit_stats,
        'daily_completions': daily_completions
    })

@app.route('/api/user/profile', methods=['GET'])
@login_required
def get_user_profile():
    return jsonify({
        'id': current_user.id,
        'username': current_user.username,
        'email': current_user.email,
        'avatar_url': current_user.avatar_url,
        'created_at': current_user.created_at.isoformat()
    })

@app.route('/api/user/profile', methods=['PUT'])
@login_required
def update_user_profile():
    data = request.get_json()
    
    if 'email' in data:
        existing_user = db.session.query(User).filter_by(email=data['email']).first()
        if existing_user and existing_user.id != current_user.id:
            return jsonify({'error': 'Email already exists'}), 400
        current_user.email = data['email']
    
    if 'avatar_url' in data:
        current_user.avatar_url = data['avatar_url']
    
    db.session.commit()
    return jsonify({'message': 'Profile updated successfully'})

# Health check endpoint for Flask 2.x
@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.utcnow().isoformat(),
        'version': '1.0.0'
    })

# Favicon route to prevent 404 errors
@app.route('/favicon.ico')
def favicon():
    return '', 204  # No content response

if __name__ == '__main__':
    database_dir = os.path.dirname(db_path)
    os.makedirs(database_dir, exist_ok=True)
    
    with app.app_context():
        db.create_all()
    
    app.run(debug=True, host='0.0.0.0', port=5000, use_reloader=True) 