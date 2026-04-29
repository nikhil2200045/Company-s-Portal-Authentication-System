# Testing Guide

Comprehensive testing guide for the Company Portal Authentication System.

## Table of Contents

1. [Manual Testing](#manual-testing)
2. [Postman Testing](#postman-testing)
3. [Test Cases](#test-cases)
4. [Expected Behaviors](#expected-behaviors)
5. [Troubleshooting](#troubleshooting)

---

## Manual Testing

### Prerequisites

- Backend server running on `http://localhost:5000`
- Frontend server running on `http://localhost:3000`
- Web browser (Chrome, Firefox, Safari recommended)

### Complete User Flow Test

#### Test 1: User Registration

1. **Navigate to Registration Page**
   - URL: `http://localhost:3000/register`
   
2. **Fill Registration Form:**
   - Name: `Test User`
   - Employee ID: `TEST001`
   - Email: `test@company.com`
   - Mobile: `9876543210`
   - Password: `test123456`
   - Confirm Password: `test123456`

3. **Expected Result:**
   - Success message appears
   - Automatic redirect to login page after 2 seconds

4. **Test Validation:**
   - Try submitting with empty fields → Error messages should appear
   - Try invalid email format → Email validation error
   - Try mobile number not starting with 6-9 → Mobile validation error
   - Try password mismatch → Password mismatch error

---

#### Test 2: User Login

1. **Navigate to Login Page**
   - URL: `http://localhost:3000/login`

2. **Enter Credentials:**
   - Employee ID: `TEST001`
   - Password: `test123456`

3. **Expected Result:**
   - Success message appears
   - Redirect to verification page

4. **Test Validation:**
   - Try wrong password → "Invalid credentials" error
   - Try non-existent employee ID → "Invalid credentials" error

---

#### Test 3: Mobile OTP Verification

1. **Enter Mobile Number:**
   - Mobile: `9876543210`
   - Click "Send OTP"

2. **Expected Result:**
   - Success message with OTP displayed (for demo)
   - OTP input field appears

3. **Enter OTP:**
   - Copy OTP from success message
   - Paste in OTP field
   - Click "Verify OTP"

4. **Expected Result:**
   - "Mobile number verified!" message
   - Automatic progression to Step 2 (PAN Card)

5. **Test Validation:**
   - Try wrong OTP → "Invalid OTP" error with attempts remaining
   - Wait 10+ minutes and try → "OTP expired" error

---

#### Test 4: PAN Card Verification

1. **Enter PAN Details:**
   - PAN Number: `ABCDE1234F`
   - Name: `Test User`
   - Click "Verify PAN"

2. **Expected Result:**
   - "PAN card verified successfully!" message
   - Automatic progression to Step 3 (Aadhaar)

3. **Test Validation:**
   - Try invalid PAN format (e.g., `ABC123`) → Format validation error
   - Try name mismatch → "Name does not match" error

---

#### Test 5: Aadhaar Verification

1. **Enter Aadhaar Number:**
   - Aadhaar: `123456789012`
   - Click "Send OTP"

2. **Expected Result:**
   - Success message with OTP displayed
   - OTP input field appears

3. **Enter OTP:**
   - Copy OTP from success message
   - Enter in OTP field
   - Click "Verify Aadhaar"

4. **Expected Result:**
   - "Aadhaar verified successfully!" message
   - Automatic progression to Step 4 (Biometric)

5. **Test Validation:**
   - Try invalid Aadhaar format (not 12 digits) → Validation error
   - Try wrong OTP → "Invalid OTP" error

---

#### Test 6: Biometric Enrollment

1. **Start Biometric Scan:**
   - Click "Start Scan"
   
2. **Expected Result:**
   - Scanning animation appears
   - "Scanning biometric..." message
   - After 3 seconds: "Biometric captured successfully!"
   - Checkmark appears in scanner

3. **Complete Enrollment:**
   - Click "Complete Enrollment"

4. **Expected Result:**
   - "All verifications completed!" message
   - Automatic redirect to dashboard

---

#### Test 7: Dashboard Access

1. **View Dashboard:**
   - Should see welcome message with user name
   - Profile information displayed
   - All verification statuses showing as "✓ Verified"

2. **Test Logout:**
   - Click "Logout" button
   - Should redirect to login page
   - Session token should be cleared

---

## Postman Testing

### Setup Postman Collection

1. Open Postman
2. Create new collection: "Company Portal Auth"
3. Set base URL variable: `{{base_url}}` = `http://localhost:5000`

### Test Sequence in Postman

#### Request 1: Health Check

```
GET {{base_url}}/
```

**Expected Response (200):**
```json
{
  "status": "success",
  "message": "Company Portal Authentication API is running",
  "version": "1.0.0"
}
```

---

#### Request 2: Register User

```
POST {{base_url}}/register
Content-Type: application/json

{
  "name": "Postman Test User",
  "employee_id": "POST001",
  "email": "postman@company.com",
  "mobile": "9123456789",
  "password": "postman123"
}
```

**Expected Response (201):**
```json
{
  "status": "success",
  "message": "User registered successfully",
  "data": {
    "employee_id": "POST001",
    "name": "Postman Test User",
    "email": "postman@company.com"
  }
}
```

---

#### Request 3: Login

```
POST {{base_url}}/login
Content-Type: application/json

{
  "employee_id": "POST001",
  "password": "postman123"
}
```

**Expected Response (200):**
```json
{
  "status": "success",
  "message": "Login successful",
  "data": {
    "session_token": "abc123...",
    "employee_id": "POST001",
    "name": "Postman Test User",
    "verification_status": {
      "mobile_verified": false,
      "pan_verified": false,
      "aadhaar_verified": false,
      "biometric_enrolled": false
    }
  }
}
```

**Important:** Save `session_token` from response for subsequent requests.

---

#### Request 4: Send Mobile OTP

```
POST {{base_url}}/send-otp
Content-Type: application/json

{
  "employee_id": "POST001",
  "mobile": "9123456789"
}
```

**Expected Response (200):**
```json
{
  "status": "success",
  "message": "OTP sent successfully",
  "data": {
    "mobile": "9123456789",
    "otp_sent": true,
    "expires_in": "10 minutes",
    "otp": "123456"
  }
}
```

**Important:** Note the OTP from response.

---

#### Request 5: Verify Mobile OTP

```
POST {{base_url}}/verify-otp
Content-Type: application/json

{
  "employee_id": "POST001",
  "mobile": "9123456789",
  "otp": "123456"
}
```

**Expected Response (200):**
```json
{
  "status": "success",
  "message": "Mobile number verified successfully",
  "data": {
    "employee_id": "POST001",
    "mobile_verified": true
  }
}
```

---

#### Request 6: Verify PAN

```
POST {{base_url}}/verify-pan
Content-Type: application/json

{
  "employee_id": "POST001",
  "pan_number": "ZYXWV9876K",
  "name": "Postman Test User"
}
```

**Expected Response (200):**
```json
{
  "status": "success",
  "message": "PAN card verified successfully",
  "data": {
    "employee_id": "POST001",
    "pan_number": "ZYXWV9876K",
    "pan_verified": true
  }
}
```

---

#### Request 7: Send Aadhaar OTP

```
POST {{base_url}}/send-aadhaar-otp
Content-Type: application/json

{
  "employee_id": "POST001",
  "aadhaar_number": "987654321098"
}
```

**Expected Response (200):**
```json
{
  "status": "success",
  "message": "Aadhaar OTP sent successfully",
  "data": {
    "aadhaar_number": "987654321098",
    "otp_sent": true,
    "expires_in": "10 minutes",
    "otp": "654321"
  }
}
```

---

#### Request 8: Verify Aadhaar

```
POST {{base_url}}/verify-aadhaar
Content-Type: application/json

{
  "employee_id": "POST001",
  "aadhaar_number": "987654321098",
  "otp": "654321"
}
```

**Expected Response (200):**
```json
{
  "status": "success",
  "message": "Aadhaar verified successfully",
  "data": {
    "employee_id": "POST001",
    "aadhaar_verified": true
  }
}
```

---

#### Request 9: Enroll Biometric

```
POST {{base_url}}/biometric-enroll
Content-Type: application/json

{
  "employee_id": "POST001",
  "biometric_data": "BIOMETRIC_FINGERPRINT_DATA_BASE64"
}
```

**Expected Response (200):**
```json
{
  "status": "success",
  "message": "Biometric enrolled successfully",
  "data": {
    "employee_id": "POST001",
    "biometric_enrolled": true
  }
}
```

---

#### Request 10: Get Dashboard

```
GET {{base_url}}/dashboard
Authorization: Bearer <session_token>
```

**Expected Response (200):**
```json
{
  "status": "success",
  "message": "Dashboard data retrieved successfully",
  "data": {
    "name": "Postman Test User",
    "employee_id": "POST001",
    "email": "postman@company.com",
    "mobile": "9123456789",
    "verification_status": {
      "mobile_verified": true,
      "pan_verified": true,
      "aadhaar_verified": true,
      "biometric_enrolled": true
    }
  }
}
```

---

#### Request 11: Logout

```
POST {{base_url}}/logout
Authorization: Bearer <session_token>
```

**Expected Response (200):**
```json
{
  "status": "success",
  "message": "Logged out successfully"
}
```

---

## Test Cases

### Positive Test Cases

| Test ID | Test Case | Expected Result |
|---------|-----------|-----------------|
| TC001 | Register with valid data | User created successfully |
| TC002 | Login with correct credentials | Session token received |
| TC003 | Send OTP to valid mobile | OTP sent successfully |
| TC004 | Verify with correct OTP | Mobile verified |
| TC005 | Verify valid PAN format | PAN verified |
| TC006 | Send Aadhaar OTP | OTP sent successfully |
| TC007 | Verify correct Aadhaar OTP | Aadhaar verified |
| TC008 | Enroll biometric data | Biometric enrolled |
| TC009 | Access dashboard with valid token | Dashboard data retrieved |
| TC010 | Logout | Session invalidated |

### Negative Test Cases

| Test ID | Test Case | Expected Result |
|---------|-----------|-----------------|
| TC011 | Register with existing employee ID | Error: Already registered |
| TC012 | Register with invalid mobile | Error: Invalid format |
| TC013 | Login with wrong password | Error: Invalid credentials |
| TC014 | Send OTP to unregistered mobile | Error: Mobile mismatch |
| TC015 | Verify with wrong OTP | Error: Invalid OTP |
| TC016 | Verify with expired OTP | Error: OTP expired |
| TC017 | Verify invalid PAN format | Error: Invalid format |
| TC018 | Verify PAN with name mismatch | Error: Name mismatch |
| TC019 | Verify invalid Aadhaar format | Error: Invalid format |
| TC020 | Access dashboard without token | Error: Unauthorized |
| TC021 | Access dashboard with expired token | Error: Session expired |

### Boundary Test Cases

| Test ID | Test Case | Expected Result |
|---------|-----------|-----------------|
| TC022 | Password with 6 characters | Accepted (minimum) |
| TC023 | Password with 5 characters | Error: Too short |
| TC024 | Mobile starting with 6 | Accepted |
| TC025 | Mobile starting with 5 | Error: Invalid |
| TC026 | OTP attempt 3 times wrong | Error: Max attempts exceeded |
| TC027 | OTP at 9:59 minutes | Valid |
| TC028 | OTP at 10:01 minutes | Error: Expired |

---

## Expected Behaviors

### Session Management
- Session token valid for 24 hours
- Token automatically included in requests after login
- Expired token triggers redirect to login

### OTP Validation
- OTP expires after 10 minutes
- Maximum 3 attempts allowed
- New OTP invalidates previous OTP

### Form Validation
- Real-time validation on form fields
- Error messages displayed immediately
- Submit button disabled during processing

### Navigation Flow
- Automatic progression after successful verification
- Back buttons available (except on final step)
- Dashboard accessible only after all verifications

---

## Troubleshooting

### Frontend Issues

**Issue:** Frontend won't start
```bash
# Solution: Clear npm cache and reinstall
cd frontend
rm -rf node_modules package-lock.json
npm install
npm start
```

**Issue:** API calls failing with CORS error
```
Solution: Ensure backend Flask-CORS is properly configured
Check that backend is running on port 5000
```

**Issue:** Page not redirecting after verification
```
Solution: Check browser console for errors
Verify API responses are successful
Clear browser localStorage
```

### Backend Issues

**Issue:** Backend won't start
```bash
# Solution: Reinstall dependencies
cd backend
pip install -r requirements.txt --break-system-packages
python app.py
```

**Issue:** OTP not being stored
```
Solution: Check console logs for errors
Verify request payload format
Ensure employee_id matches registered user
```

**Issue:** Session token not working
```
Solution: Check Authorization header format
Should be: "Bearer <token>"
Verify token hasn't expired (24 hours)
```

### Common Errors

**Error:** "User not found"
```
Solution: Ensure user is registered first
Verify employee_id is correct
```

**Error:** "Invalid OTP"
```
Solution: Check OTP is copied correctly (6 digits)
Ensure OTP hasn't expired (10 minutes)
Try requesting new OTP
```

**Error:** "Session expired"
```
Solution: Login again to get new session token
Check system time is synchronized
```

---

## Performance Testing

### Load Testing Checklist

- [ ] Register 100 users sequentially
- [ ] Send 50 concurrent OTP requests
- [ ] Verify response time < 2 seconds
- [ ] Check memory usage stays stable
- [ ] Verify no data loss under load

### Stress Testing

- [ ] Test maximum OTP attempts
- [ ] Test expired session handling
- [ ] Test concurrent user registrations
- [ ] Test API with malformed requests

---

## Security Testing

### Security Checklist

- [ ] Passwords are hashed (not plain text)
- [ ] Session tokens are unique
- [ ] OTP expires after timeout
- [ ] Failed attempts are limited
- [ ] Sensitive data not in error messages
- [ ] CORS properly configured
- [ ] Input sanitization working
- [ ] SQL injection prevention (when DB added)
- [ ] XSS prevention in forms

---

## Test Report Template

```
TEST REPORT
===========
Date: [Date]
Tester: [Name]
Environment: Development

SUMMARY:
Total Tests: [X]
Passed: [X]
Failed: [X]
Blocked: [X]

FAILED TESTS:
- [Test ID]: [Issue Description]
- [Test ID]: [Issue Description]

NOTES:
- [Any additional observations]

RECOMMENDATIONS:
- [Suggestions for improvement]
```

---

## Automated Testing (Future)

For production deployment, consider implementing:

1. **Unit Tests**
   - Backend: pytest for Flask routes
   - Frontend: Jest for React components

2. **Integration Tests**
   - API endpoint testing
   - Database operations (when implemented)

3. **E2E Tests**
   - Selenium/Playwright for user flows
   - Automated verification workflow testing

4. **CI/CD Pipeline**
   - Automated test execution
   - Code coverage reports
   - Deployment automation
