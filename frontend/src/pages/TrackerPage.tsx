import React, { useState, useEffect, useCallback } from 'react';
import { format, startOfMonth, endOfMonth, eachDayOfInterval, isSameMonth, isSameDay, addMonths, subMonths, getDay } from 'date-fns';
import { ChevronLeft, ChevronRight, Check, X } from 'lucide-react';

interface Habit {
  id: number;
  name: string;
  schedule: string;
  weekday?: string;
}

interface TrackerData {
  habit_id: number;
  habit_name: string;
  completed: boolean;
  date: string;
}

const TrackerPage: React.FC = () => {
  const [currentDate, setCurrentDate] = useState(new Date());
  const [habits, setHabits] = useState<Habit[]>([]);
  const [trackerData, setTrackerData] = useState<TrackerData[]>([]);
  const [loading, setLoading] = useState(true);
  const [selectedDate, setSelectedDate] = useState<Date | null>(null);

  console.log("TRACKER PAGE:")

  useEffect(() => {
    fetchHabits();
  }, []);

  const fetchHabits = async () => {
    try {
      const response = await fetch('/api/habits', {
        credentials: 'include',
      });
      if (response.ok) {
        const data = await response.json();
        setHabits(data);
      }
    } catch (error) {
      console.error('Error fetching habits:', error);
    }
  };

  const fetchTrackerData = useCallback(async () => {
    try {
      const startDate = startOfMonth(currentDate);
      const endDate = endOfMonth(currentDate);
      
      const promises = [];
      let current = startDate;
      
      while (current <= endDate) {
        promises.push(
          fetch(`/api/tracker/${format(current, 'yyyy-MM-dd')}`, {
            credentials: 'include',
          }).then(res => res.json())
        );
        current = new Date(current.getTime() + 24 * 60 * 60 * 1000);
      }
      
      const results = await Promise.all(promises);
      const allData: TrackerData[] = [];
      
      results.forEach((dayData, index) => {
        const date = new Date(startDate.getTime() + index * 24 * 60 * 60 * 1000);
        dayData.forEach((habit: TrackerData) => {
          allData.push({
            ...habit,
            date: format(date, 'yyyy-MM-dd'),
          });
        });
      });
      
      setTrackerData(allData);
    } catch (error) {
      console.error('Error fetching tracker data:', error);
    } finally {
      setLoading(false);
    }
  }, [currentDate]);

  useEffect(() => {
    if (habits.length > 0) {
      fetchTrackerData();
    } else {
      // If no habits, set loading to false immediately
      setLoading(false);
    }
  }, [habits, currentDate, fetchTrackerData]);

  const toggleHabitCompletion = async (habitId: number, date: string, completed: boolean) => {
    try {
      const response = await fetch(`/api/tracker/${date}`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          habit_id: habitId,
          completed: !completed,
        }),
        credentials: 'include',
      });

      if (response.ok) {
        // Update local state
        setTrackerData(prev => 
          prev.map(item => 
            item.habit_id === habitId && item.date === date
              ? { ...item, completed: !completed }
              : item
          )
        );
      }
    } catch (error) {
      console.error('Error updating habit completion:', error);
    }
  };

  const getHabitStatus = (habitId: number, date: string): boolean => {
    const habitData = trackerData.find(
      item => item.habit_id === habitId && item.date === date
    );
    return habitData?.completed || false;
  };

  const getHabitsForDay = (day: Date): Habit[] => {
    return habits.filter(habit => {
      if (habit.schedule === 'daily') {
        return true; // Daily habits appear every day
      } else if (habit.schedule === 'weekly' && habit.weekday) {
        // Weekly habits only appear on their scheduled weekday
        const dayOfWeek = getDay(day); // 0 = Sunday, 1 = Monday, etc.
        const weekdayMap: { [key: string]: number } = {
          'Sunday': 0,
          'Monday': 1,
          'Tuesday': 2,
          'Wednesday': 3,
          'Thursday': 4,
          'Friday': 5,
          'Saturday': 6
        };
        
        const shouldShow = weekdayMap[habit.weekday] === dayOfWeek;
        
        return shouldShow;
      }
      return false; // Unknown schedule type
    });
  };

  const calendarDays = eachDayOfInterval({
    start: startOfMonth(currentDate),
    end: endOfMonth(currentDate),
  });



  const previousMonth = () => setCurrentDate(subMonths(currentDate, 1));
  const nextMonth = () => setCurrentDate(addMonths(currentDate, 1));

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 dark:bg-gray-900 flex items-center justify-center transition-colors duration-200">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-indigo-600 dark:border-indigo-400"></div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50 dark:bg-gray-900 py-8 transition-colors duration-200">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="bg-white dark:bg-gray-800 rounded-lg shadow-lg p-6 transition-colors duration-200">
          {/* Header */}
          <div className="flex items-center justify-between mb-8">
            <h1 className="text-3xl font-bold text-gray-900 dark:text-white">Habit Tracker</h1>
            <div className="flex items-center space-x-4">
              <button
                onClick={previousMonth}
                className="p-2 rounded-full hover:bg-gray-100 dark:hover:bg-gray-700 transition-colors"
              >
                <ChevronLeft className="w-5 h-5 text-gray-600 dark:text-gray-400" />
              </button>
              <h2 className="text-xl font-semibold text-gray-700 dark:text-gray-300">
                {format(currentDate, 'MMMM yyyy')}
              </h2>
              <button
                onClick={nextMonth}
                className="p-2 rounded-full hover:bg-gray-100 dark:hover:bg-gray-700 transition-colors"
              >
                <ChevronRight className="w-5 h-5 text-gray-600 dark:text-gray-400" />
              </button>
            </div>
          </div>

          {habits.length === 0 ? (
            <div className="text-center py-12">
              <h3 className="text-lg font-medium text-gray-900 dark:text-white mb-2">No habits yet</h3>
              <p className="text-gray-600 dark:text-gray-400 mb-4">
                Create your first habit to start tracking your progress.
              </p>
              <a
                href="/add-habits"
                className="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-md text-white bg-indigo-600 hover:bg-indigo-700 dark:bg-indigo-500 dark:hover:bg-indigo-600"
              >
                Add Your First Habit
              </a>
            </div>
          ) : (
            <>
              {/* Calendar Grid */}
              <div className="grid grid-cols-7 gap-1 mb-6">
                {['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'].map((day) => (
                  <div key={day} className="p-2 text-center text-sm font-medium text-gray-500 dark:text-gray-400">
                    {day}
                  </div>
                ))}
              </div>

              <div className="grid grid-cols-7 gap-1">
                {/* Add padding for days before the first day of the month */}
                {Array.from({ length: getDay(calendarDays[0]) }, (_, i) => (
                  <div key={`empty-${i}`} className="min-h-[120px] p-2 border rounded-lg bg-gray-50 dark:bg-gray-700 border-gray-200 dark:border-gray-600"></div>
                ))}
                
                {calendarDays.map((day, index) => {
                  const isCurrentMonth = isSameMonth(day, currentDate);
                  const isToday = isSameDay(day, new Date());
                  const isSelected = selectedDate && isSameDay(day, selectedDate);
                  
                  return (
                    <div
                      key={day.toISOString()}
                      className={`
                        min-h-[160px] p-3 border rounded-lg cursor-pointer transition-colors
                        ${isCurrentMonth ? 'bg-white dark:bg-gray-800' : 'bg-gray-50 dark:bg-gray-700'}
                        ${isToday ? 'border-indigo-500 dark:border-indigo-400 bg-indigo-50 dark:bg-indigo-900/50' : 'border-gray-200 dark:border-gray-600'}
                        ${isSelected ? 'ring-2 ring-indigo-500 dark:ring-indigo-400' : ''}
                        hover:bg-gray-50 dark:hover:bg-gray-700
                      `}
                      onClick={() => setSelectedDate(day)}
                    >
                      <div className="text-sm font-medium text-gray-900 dark:text-white mb-3">
                        {format(day, 'd')}
                      </div>
                      
                      <div className="space-y-2">
                        {getHabitsForDay(day).map((habit) => {
                          const completed = getHabitStatus(habit.id, format(day, 'yyyy-MM-dd'));
                          const isWeekly = habit.schedule === 'weekly';
                          return (
                            <div
                              key={habit.id}
                              className={`flex items-center justify-between p-2 rounded text-sm ${
                                isWeekly ? 'bg-blue-50 dark:bg-blue-900/50 border-l-2 border-blue-300 dark:border-blue-600' : ''
                              }`}
                            >
                              <div className="flex items-center space-x-2 flex-1 min-w-0">
                                <span className="truncate text-gray-700 dark:text-gray-300 font-medium">{habit.name}</span>
                                {isWeekly && habit.weekday && (
                                  <span className="text-xs text-blue-600 dark:text-blue-400 font-medium flex-shrink-0">
                                    {habit.weekday.charAt(0).toUpperCase() + habit.weekday.slice(1)}
                                  </span>
                                )}
                              </div>
                              <button
                                onClick={(e) => {
                                  e.stopPropagation();
                                  toggleHabitCompletion(habit.id, format(day, 'yyyy-MM-dd'), completed);
                                }}
                                className={`
                                  w-6 h-6 rounded-full flex items-center justify-center transition-colors flex-shrink-0
                                  ${completed 
                                    ? 'bg-green-500 text-white hover:bg-green-600' 
                                    : 'bg-gray-200 dark:bg-gray-600 hover:bg-gray-300 dark:hover:bg-gray-500'
                                  }
                                `}
                              >
                                {completed ? (
                                  <Check className="w-4 h-4" />
                                ) : (
                                  <X className="w-4 h-4 text-gray-500 dark:text-gray-400" />
                                )}
                              </button>
                            </div>
                          );
                        })}
                      </div>
                    </div>
                  );
                })}
              </div>

              {/* Legend */}
              <div className="mt-6 flex items-center justify-center space-x-6 text-sm text-gray-600 dark:text-gray-400">
                <div className="flex items-center space-x-2">
                  <div className="w-4 h-4 bg-green-500 rounded-full flex items-center justify-center">
                    <Check className="w-3 h-3 text-white" />
                  </div>
                  <span>Completed</span>
                </div>
                <div className="flex items-center space-x-2">
                  <div className="w-4 h-4 bg-gray-200 dark:bg-gray-600 rounded-full flex items-center justify-center">
                    <X className="w-3 h-3 text-gray-500 dark:text-gray-400" />
                  </div>
                  <span>Not Completed</span>
                </div>
                <div className="flex items-center space-x-2">
                  <div className="w-4 h-4 bg-blue-50 dark:bg-blue-900/50 border-l-2 border-blue-300 dark:border-blue-600 rounded flex items-center justify-center">
                    <span className="text-xs text-blue-600 dark:text-blue-400">W</span>
                  </div>
                  <span>Weekly Habit</span>
                </div>
              </div>
            </>
          )}
        </div>
      </div>
    </div>
  );
};

export default TrackerPage; 