import React from 'react';
import { Link, NavLink } from 'react-router-dom';
import { QrCode, ShieldCheck, LogOut } from 'lucide-react';
import { useAuth } from '../context/AuthContext';

export default function Navbar() {
  const { user, logoutSession } = useAuth();

  return (
    <header className="fb-navbar">
      <div className="fb-nav-inner">
        <Link to="/" className="fb-brand">
          <QrCode size={24} color="#D4AF37" />
          <span>FindBack</span>
          <span className="fb-badge fb-badge-gold">QR Recovery</span>
        </Link>

        <nav className="fb-nav-links">
          <NavLink to="/" className="fb-nav-link">Home</NavLink>
          <NavLink to="/dashboard" className="fb-nav-link">My Belongings</NavLink>
          <NavLink to="/reports" className="fb-nav-link">Lost & Found</NavLink>
          <NavLink to="/scan/FB-9A4C-2026" className="fb-nav-link">Scan QR</NavLink>
          <NavLink to="/verification" className="fb-nav-link">Verification</NavLink>
          <NavLink to="/analytics" className="fb-nav-link">Analytics</NavLink>
          {user?.role === 'admin' && (
            <NavLink to="/admin" className="fb-nav-link">Admin</NavLink>
          )}
        </nav>

        <div className="fb-nav-links">
          {user ? (
            <>
              <span className="fb-badge fb-badge-found">
                <ShieldCheck size={14} /> {user.full_name} ({user.role})
              </span>
              <button type="button" className="fb-btn fb-btn-silver" onClick={logoutSession}>
                <LogOut size={15} /> Logout
              </button>
            </>
          ) : (
            <Link to="/auth" className="fb-btn fb-btn-gold">Sign In / Register</Link>
          )}
        </div>
      </div>
    </header>
  );
}
