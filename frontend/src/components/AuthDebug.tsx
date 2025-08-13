import React from 'react';

const AuthDebug: React.FC = () => {
  const user = localStorage.getItem('user');
  const token = localStorage.getItem('access_token');
  
  return (
    <div className="fixed bottom-4 right-4 bg-black bg-opacity-75 text-white p-4 rounded-lg text-xs max-w-xs">
      <div className="font-bold mb-2">🔐 Auth Debug</div>
      <div>User: {user ? '✅ Yes' : '❌ No'}</div>
      <div>Token: {token ? '✅ Yes' : '❌ No'}</div>
      <div>Token Preview: {token ? `${token.substring(0, 20)}...` : 'None'}</div>
      <button 
        onClick={() => {
          console.log('=== AUTH DEBUG INFO ===');
          console.log('User:', user);
          console.log('Token:', token);
          console.log('======================');
        }}
        className="mt-2 bg-blue-600 px-2 py-1 rounded text-xs hover:bg-blue-700"
      >
        Log to Console
      </button>
    </div>
  );
};

export default AuthDebug; 