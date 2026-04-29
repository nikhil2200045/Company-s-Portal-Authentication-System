import React from 'react';
import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';
import './App.css';

// Import pages
import Home from './pages/Home';
import Register from './pages/Register';
import Login from './pages/Login';
import Verification from './pages/Verification';
import Dashboard from './pages/Dashboard';

function App() {
  return (
    <Router>
      <div className="app-container">
        {/* Header */}
        <header className="app-header">
          <div className="header-content">
            <Link to="/" className="logo">
              <div className="logo-icon">🔒</div>
              <span>Company Portal</span>
            </Link>
            <nav>
              <ul className="nav-links">
                <li>
                  <Link to="/">Home</Link>
                </li>
                <li>
                  <Link to="/login">Login</Link>
                </li>
                <li>
                  <Link to="/register">Register</Link>
                </li>
              </ul>
            </nav>
          </div>
        </header>

        {/* Main Content */}
        <main>
          <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/register" element={<Register />} />
            <Route path="/login" element={<Login />} />
            <Route path="/verification" element={<Verification />} />
            <Route path="/dashboard" element={<Dashboard />} />
          </Routes>
        </main>

        {/* Footer */}
        <footer
          style={{
            textAlign: 'center',
            padding: '2rem',
            color: 'var(--text-secondary)',
            borderTop: '1px solid var(--border-color)',
            marginTop: 'auto',
          }}
        >
          <p>© 2025 Company Portal Authentication System</p>
          <p style={{ fontSize: '0.9rem', marginTop: '0.5rem' }}>
            Secure • Scalable • Enterprise-Grade
          </p>
        </footer>
      </div>
    </Router>
  );
}

export default App;
