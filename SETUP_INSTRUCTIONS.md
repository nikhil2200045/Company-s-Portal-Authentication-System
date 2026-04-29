# Quick Setup Instructions

Follow these steps to get the Company Portal Authentication System running on your machine.

## Prerequisites Check

Before starting, ensure you have:
- ✅ Python 3.8 or higher installed
- ✅ Node.js 16 or higher installed
- ✅ Terminal/Command Prompt access
- ✅ Internet connection (for downloading dependencies)

### Verify Installations

```bash
# Check Python version
python --version  # or python3 --version

# Check Node.js version
node --version

# Check npm version
npm --version
```

---

## Step 1: Extract Project Files

Extract the `company-portal-auth.zip` file to your desired location.

```bash
cd /path/to/company-portal-auth
```

---

## Step 2: Backend Setup (5 minutes)

### Open Terminal 1 - Backend

```bash
# Navigate to backend directory
cd backend

# Install Python dependencies
pip install -r requirements.txt --break-system-packages

# Start the Flask server
python app.py
```

**Expected Output:**
```
============================================================
Company Portal Authentication System - Backend API
============================================================
Server starting on http://localhost:5000
API Endpoints:
  POST /register - Register new user
  POST /login - User login
  ...
============================================================
 * Running on http://0.0.0.0:5000
```

**✅ Backend is now running on http://localhost:5000**

---

## Step 3: Frontend Setup (5 minutes)

### Open Terminal 2 - Frontend

```bash
# Navigate to frontend directory (from project root)
cd frontend

# Install Node.js dependencies
npm install

# Start the React development server
npm start
```

**Expected Output:**
```
Compiled successfully!

You can now view company-portal-auth-frontend in the browser.

  Local:            http://localhost:3000
  On Your Network:  http://192.168.x.x:3000
```

**✅ Frontend will automatically open in your browser at http://localhost:3000**

---

## Step 4: Test the Application (2 minutes)

### Register a New User

1. Click "Register" button on home page
2. Fill in the form:
   - Name: `Test User`
   - Employee ID: `TEST001`
   - Email: `test@example.com`
   - Mobile: `9876543210`
   - Password: `test123`
   - Confirm Password: `test123`
3. Click "Register"

### Login

1. Use credentials:
   - Employee ID: `TEST001`
   - Password: `test123`
2. Click "Login"

### Complete Verifications

Follow the on-screen instructions for:
1. ✅ Mobile OTP Verification (OTP shown in success message)
2. ✅ PAN Card Verification (Use format: ABCDE1234F)
3. ✅ Aadhaar Verification (Use 12 digits: 123456789012)
4. ✅ Biometric Enrollment (Click "Start Scan")

### Access Dashboard

After completing all verifications, you'll see your dashboard with all verification status as "✓ Verified"

---

## Troubleshooting

### Backend Issues

**Problem:** `pip: command not found`
```bash
# Try using pip3
pip3 install -r requirements.txt
```

**Problem:** Port 5000 already in use
```bash
# Find and kill the process using port 5000
# On Windows:
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# On Mac/Linux:
lsof -ti:5000 | xargs kill -9
```

### Frontend Issues

**Problem:** `npm: command not found`
```bash
# Install Node.js from https://nodejs.org/
# Then try again
```

**Problem:** Port 3000 already in use
```bash
# The system will ask if you want to use a different port
# Type 'Y' and press Enter
```

**Problem:** Module not found errors
```bash
# Clear cache and reinstall
rm -rf node_modules package-lock.json
npm install
```

---

## Default Test Credentials

Use these for quick testing:

**User Registration:**
- Name: `John Doe`
- Employee ID: `EMP001`
- Email: `john@company.com`
- Mobile: `9876543210`
- Password: `password123`

**PAN Verification:**
- PAN: `ABCDE1234F`
- Name: `John Doe`

**Aadhaar Verification:**
- Aadhaar: `123456789012`

**Note:** OTPs are displayed in the success messages for demo purposes.

---

## Quick Command Reference

### Start Backend
```bash
cd backend
python app.py
```

### Start Frontend
```bash
cd frontend
npm start
```

### Stop Servers
- Press `Ctrl+C` in the terminal window

### Restart Everything
1. Stop both servers (Ctrl+C)
2. Start backend: `python app.py`
3. Start frontend: `npm start`

---

## Project Structure Overview

```
company-portal-auth/
├── backend/              # Flask API server
│   ├── app.py           # Main application
│   └── requirements.txt # Python dependencies
├── frontend/            # React application
│   ├── public/          # Static files
│   ├── src/             # Source code
│   │   ├── pages/       # Page components
│   │   ├── services/    # API services
│   │   └── App.js       # Main component
│   └── package.json     # Node dependencies
└── README.md            # Full documentation
```

---

## Next Steps

After successful setup:

1. **Read Documentation:**
   - `README.md` - Complete project documentation
   - `API_DOCUMENTATION.md` - API reference
   - `TESTING_GUIDE.md` - Testing procedures

2. **Explore Features:**
   - Try all authentication flows
   - Test error handling
   - Check validation messages

3. **Test with Postman:**
   - Import API endpoints
   - Test backend independently
   - See `API_DOCUMENTATION.md` for examples

---

## Support

If you encounter issues:

1. Check terminal output for error messages
2. Verify both servers are running
3. Clear browser cache and try again
4. Check `TESTING_GUIDE.md` troubleshooting section
5. Review error logs in terminal

---

## Success Checklist

- [ ] Python 3.8+ installed
- [ ] Node.js 16+ installed
- [ ] Backend running on port 5000
- [ ] Frontend running on port 3000
- [ ] Can access http://localhost:3000
- [ ] Can register new user
- [ ] Can login successfully
- [ ] Can complete all verifications
- [ ] Can access dashboard

---

**Setup Time: ~10-15 minutes**

**Ready to go? Start with Step 1!** 🚀
