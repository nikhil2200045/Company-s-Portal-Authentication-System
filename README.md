# Company Portal Authentication System

A secure, scalable multi-layer authentication system built with React.js (Frontend) and Flask (Backend). This system implements advanced identity verification including mobile OTP, PAN card validation, Aadhaar authentication, and biometric enrollment.

## 🎯 Project Overview

This project demonstrates a complete enterprise-level authentication workflow that goes beyond traditional username/password login by implementing multiple verification layers to ensure secure access to organizational resources.

### Key Features

- **Multi-Factor Authentication (MFA)**
  - Mobile Number OTP Verification
  - PAN Card Validation
  - Aadhaar OTP-based Authentication
  - Biometric Enrollment (Simulated)

- **Security Features**
  - Password hashing with SHA-256
  - Session-based authentication with tokens
  - JWT-style bearer tokens
  - Client-side and server-side validation
  - Rate limiting on OTP attempts
  - Secure API communication

- **Modern Tech Stack**
  - React.js with React Router for frontend
  - Flask with RESTful API architecture for backend
  - Axios for HTTP requests
  - CORS enabled for cross-origin requests

## 📁 Project Structure

```
company-portal-auth/
├── backend/
│   ├── app.py                 # Main Flask application
│   └── requirements.txt       # Python dependencies
├── frontend/
│   ├── public/
│   │   └── index.html        # HTML template
│   ├── src/
│   │   ├── components/       # Reusable React components
│   │   ├── pages/            # Page components
│   │   │   ├── Home.js
│   │   │   ├── Register.js
│   │   │   ├── Login.js
│   │   │   ├── Verification.js
│   │   │   └── Dashboard.js
│   │   ├── services/
│   │   │   └── api.js        # API service layer
│   │   ├── App.js            # Main App component
│   │   ├── App.css           # Global styles
│   │   └── index.js          # Entry point
│   └── package.json          # Node dependencies
├── API_DOCUMENTATION.md       # API endpoint documentation
├── TESTING_GUIDE.md          # Testing instructions
└── README.md                 # This file
```

## 🚀 Installation Guide

### Prerequisites

- **Python 3.8+** installed on your system
- **Node.js 16+** and npm installed
- Terminal/Command Prompt access

### Backend Setup

1. **Navigate to backend directory:**
   ```bash
   cd backend
   ```

2. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt --break-system-packages
   ```
   
   Or using a virtual environment (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Run the Flask server:**
   ```bash
   python app.py
   ```

   The backend API will start on `http://localhost:5000`

### Frontend Setup

1. **Open a new terminal and navigate to frontend directory:**
   ```bash
   cd frontend
   ```

2. **Install Node dependencies:**
   ```bash
   npm install
   ```

3. **Start the React development server:**
   ```bash
   npm start
   ```

   The frontend application will open automatically at `http://localhost:3000`

## 🎮 Using the Application

### Step 1: Registration

1. Navigate to `http://localhost:3000/register`
2. Fill in the registration form:
   - Full Name
   - Employee ID (unique identifier)
   - Email Address
   - Mobile Number (10 digits)
   - Password (minimum 6 characters)
3. Click "Register"
4. On success, you'll be redirected to the login page

### Step 2: Login

1. Navigate to `http://localhost:3000/login`
2. Enter your Employee ID and Password
3. Click "Login"
4. You'll be redirected to the verification flow

### Step 3: Multi-Factor Verification

#### Mobile OTP Verification
- Enter your registered mobile number
- Click "Send OTP"
- **For demo purposes, the OTP is displayed in the success message**
- Enter the 6-digit OTP
- Click "Verify OTP"

#### PAN Card Verification
- Enter PAN number in format: ABCDE1234F
- Enter name as per PAN card
- Click "Verify PAN"

#### Aadhaar Verification
- Enter 12-digit Aadhaar number
- Click "Send OTP"
- **OTP is shown in the success message for demo**
- Enter the 6-digit OTP
- Click "Verify Aadhaar"

#### Biometric Enrollment
- Click "Start Scan" to simulate biometric capture
- Wait for the scanning animation (3 seconds)
- Click "Complete Enrollment"

### Step 4: Dashboard Access

After completing all verification steps, you'll be redirected to your secure dashboard showing:
- Profile information
- Verification status for all authentication layers
- Security information

## 🔧 API Endpoints

### Authentication Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Health check |
| POST | `/register` | Register new user |
| POST | `/login` | User login |
| POST | `/logout` | User logout |

### Verification Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/send-otp` | Send mobile OTP |
| POST | `/verify-otp` | Verify mobile OTP |
| POST | `/verify-pan` | Verify PAN card |
| POST | `/send-aadhaar-otp` | Send Aadhaar OTP |
| POST | `/verify-aadhaar` | Verify Aadhaar OTP |
| POST | `/biometric-enroll` | Enroll biometric |
| POST | `/biometric-auth` | Authenticate biometric |

### User Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/dashboard` | Get user dashboard data |

## 🧪 Testing the API

### Using Postman

1. **Register a new user:**
   ```
   POST http://localhost:5000/register
   Body (JSON):
   {
     "name": "John Doe",
     "employee_id": "EMP001",
     "email": "john@company.com",
     "mobile": "9876543210",
     "password": "password123"
   }
   ```

2. **Login:**
   ```
   POST http://localhost:5000/login
   Body (JSON):
   {
     "employee_id": "EMP001",
     "password": "password123"
   }
   ```

3. **Send OTP:**
   ```
   POST http://localhost:5000/send-otp
   Body (JSON):
   {
     "employee_id": "EMP001",
     "mobile": "9876543210"
   }
   ```

4. **Verify OTP:**
   ```
   POST http://localhost:5000/verify-otp
   Body (JSON):
   {
     "employee_id": "EMP001",
     "mobile": "9876543210",
     "otp": "123456"
   }
   ```

For complete API documentation, see `API_DOCUMENTATION.md`

## 📝 Sample Test Data

Use these sample values for testing:

**Registration:**
- Name: `John Doe`
- Employee ID: `EMP001`
- Email: `john.doe@company.com`
- Mobile: `9876543210`
- Password: `password123`

**PAN Card:**
- PAN Number: `ABCDE1234F`
- Name: `John Doe`

**Aadhaar:**
- Aadhaar Number: `123456789012`

## 🔒 Security Features

1. **Password Security:**
   - Passwords are hashed using SHA-256
   - Never stored in plain text

2. **Session Management:**
   - Secure session tokens
   - 24-hour token expiration
   - Automatic logout on token expiry

3. **Input Validation:**
   - Client-side validation for immediate feedback
   - Server-side validation for security
   - Format validation for PAN, Aadhaar, mobile numbers

4. **Rate Limiting:**
   - Maximum 3 OTP attempts
   - OTP expiration after 10 minutes

5. **API Security:**
   - CORS enabled for specific origins
   - Bearer token authentication
   - Error handling without exposing sensitive data

## 🛠️ Technology Stack

### Frontend
- React 18.2.0
- React Router DOM 6.20.0
- Axios 1.6.2
- CSS3 with custom design system

### Backend
- Python 3.8+
- Flask 3.0.0
- Flask-CORS 4.0.0

## 📊 Project Status

- ✅ User Registration
- ✅ User Login
- ✅ Mobile OTP Verification
- ✅ PAN Card Validation
- ✅ Aadhaar OTP Authentication
- ✅ Biometric Enrollment (Simulated)
- ✅ Dashboard
- ✅ Session Management
- ✅ Logout Functionality

## 🚧 Future Enhancements

- Integration with real SMS gateway for OTP
- Integration with government APIs for PAN/Aadhaar verification
- Real biometric device integration
- Database integration (PostgreSQL/MongoDB)
- JWT token implementation
- Password reset functionality
- Two-factor authentication via email
- Admin panel for user management
- Audit logging
- Docker containerization

## 🤝 Contributing

This is an internship project demonstrating authentication workflows. For suggestions or improvements, please contact the development team.

## 📄 License

This project is created for educational and demonstration purposes.

## 👥 Author

Created as part of an internship project on Company Portal Authentication System.

## 📞 Support

For technical support or queries:
- Check the `API_DOCUMENTATION.md` for detailed API information
- Review `TESTING_GUIDE.md` for testing procedures
- Contact the development team

---

**Note:** This is a demonstration project. In production environments:
- Use proper database systems (not in-memory storage)
- Implement real SMS gateway for OTP
- Integrate with official government APIs
- Use environment variables for configuration
- Implement proper logging and monitoring
- Add comprehensive error handling
- Conduct security audits
- Use HTTPS in production
