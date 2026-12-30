import React, { createContext, useContext, useState } from 'react';

const AuthContext = createContext(null);

export function AuthProvider({ children }) {
  const [user, setUser] = useState(() => {
    try {
      const saved = localStorage.getItem('findback_user');
      return saved ? JSON.parse(saved) : null;
    } catch {
      return null;
    }
  });

  const loginSession = (token, userData) => {
    localStorage.setItem('findback_token', token);
    localStorage.setItem('findback_user', JSON.stringify(userData));
    setUser(userData);
  };

  const logoutSession = () => {
    localStorage.removeItem('findback_token');
    localStorage.removeItem('findback_user');
    setUser(null);
  };

  return (
    <AuthContext.Provider value={{ user, loginSession, logoutSession }}>
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  return useContext(AuthContext);
}
