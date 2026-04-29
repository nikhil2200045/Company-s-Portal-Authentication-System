# API Documentation

Complete API reference for the Company Portal Authentication System.

## Base URL

```
http://localhost:5000
```

## Response Format

All API responses follow this standard format:

```json
{
  "status": "success" | "error",
  "message": "Descriptive message",
  "data": {} // Optional, contains response data
}
```

## Status Codes

- `200` - Success
- `201` - Created
- `400` - Bad Request
- `401` - Unauthorized
- `404` - Not Found
- `500` - Internal Server Error

---

## Authentication Endpoints

### 1. Health Check

Check if the API is running.

**Endpoint:** `GET /`

**Response:**
```json
{
  "status": "success",
  "message": "Company Portal Authentication API is running",
  "version": "1.0.0",
  "timestamp": "2025-03-05T12:00:00"
}
```

---

### 2. Register User

Register a new user in the system.

**Endpoint:** `POST /register`

**Request Body:**
```json
{
  "name": "John Doe",
  "employee_id": "EMP001",
  "email": "john.doe@company.com",
  "mobile": "9876543210",
  "password": "password123"
}
```

**Required Fields:**
- `name` (string): Full name
- `employee_id` (string): Unique employee identifier
- `email` (string): Valid email address
- `mobile` (string): 10-digit mobile number (starting with 6-9)
- `password` (string): Minimum 6 characters

**Success Response (201):**
```json
{
  "status": "success",
  "message": "User registered successfully",
  "data": {
    "employee_id": "EMP001",
    "name": "John Doe",
    "email": "john.doe@company.com"
  }
}
```

**Error Responses:**
- `400` - Missing required field
- `400` - Invalid mobile number format
- `400` - Employee ID already registered

---

### 3. User Login

Authenticate user and receive session token.

**Endpoint:** `POST /login`

**Request Body:**
```json
{
  "employee_id": "EMP001",
  "password": "password123"
}
```

**Success Response (200):**
```json
{
  "status": "success",
  "message": "Login successful",
  "data": {
    "session_token": "abc123def456...",
    "employee_id": "EMP001",
    "name": "John Doe",
    "verification_status": {
      "mobile_verified": false,
      "pan_verified": false,
      "aadhaar_verified": false,
      "biometric_enrolled": false
    }
  }
}
```

**Error Responses:**
- `400` - Missing credentials
- `401` - Invalid credentials

---

### 4. Logout

Invalidate user session.

**Endpoint:** `POST /logout`

**Headers:**
```
Authorization: Bearer <session_token>
```

**Success Response (200):**
```json
{
  "status": "success",
  "message": "Logged out successfully"
}
```

---

## OTP Verification Endpoints

### 5. Send Mobile OTP

Send OTP to registered mobile number.

**Endpoint:** `POST /send-otp`

**Request Body:**
```json
{
  "employee_id": "EMP001",
  "mobile": "9876543210"
}
```

**Success Response (200):**
```json
{
  "status": "success",
  "message": "OTP sent successfully",
  "data": {
    "mobile": "9876543210",
    "otp_sent": true,
    "expires_in": "10 minutes",
    "otp": "123456"
  }
}
```

**Note:** `otp` field is included for demo purposes only. Remove in production.

**Error Responses:**
- `400` - Missing required fields
- `400` - Mobile number mismatch
- `404` - User not found

---

### 6. Verify Mobile OTP

Verify the OTP sent to mobile number.

**Endpoint:** `POST /verify-otp`

**Request Body:**
```json
{
  "employee_id": "EMP001",
  "mobile": "9876543210",
  "otp": "123456"
}
```

**Success Response (200):**
```json
{
  "status": "success",
  "message": "Mobile number verified successfully",
  "data": {
    "employee_id": "EMP001",
    "mobile_verified": true
  }
}
```

**Error Responses:**
- `400` - Missing required fields
- `400` - Invalid OTP
- `400` - OTP expired
- `400` - Maximum attempts exceeded
- `404` - No OTP found

---

## PAN Verification Endpoints

### 7. Verify PAN Card

Verify PAN card details.

**Endpoint:** `POST /verify-pan`

**Request Body:**
```json
{
  "employee_id": "EMP001",
  "pan_number": "ABCDE1234F",
  "name": "John Doe"
}
```

**PAN Format:** `ABCDE1234F` (5 letters + 4 digits + 1 letter, all uppercase)

**Success Response (200):**
```json
{
  "status": "success",
  "message": "PAN card verified successfully",
  "data": {
    "employee_id": "EMP001",
    "pan_number": "ABCDE1234F",
    "pan_verified": true,
    "verified_at": "2025-03-05T12:00:00"
  }
}
```

**Error Responses:**
- `400` - Missing required fields
- `400` - Invalid PAN format
- `400` - Name mismatch
- `404` - User not found

---

## Aadhaar Verification Endpoints

### 8. Send Aadhaar OTP

Send OTP for Aadhaar verification.

**Endpoint:** `POST /send-aadhaar-otp`

**Request Body:**
```json
{
  "employee_id": "EMP001",
  "aadhaar_number": "123456789012"
}
```

**Aadhaar Format:** 12-digit number

**Success Response (200):**
```json
{
  "status": "success",
  "message": "Aadhaar OTP sent successfully",
  "data": {
    "aadhaar_number": "123456789012",
    "otp_sent": true,
    "expires_in": "10 minutes",
    "otp": "123456"
  }
}
```

**Error Responses:**
- `400` - Missing required fields
- `400` - Invalid Aadhaar format
- `404` - User not found

---

### 9. Verify Aadhaar OTP

Verify Aadhaar OTP.

**Endpoint:** `POST /verify-aadhaar`

**Request Body:**
```json
{
  "employee_id": "EMP001",
  "aadhaar_number": "123456789012",
  "otp": "123456"
}
```

**Success Response (200):**
```json
{
  "status": "success",
  "message": "Aadhaar verified successfully",
  "data": {
    "employee_id": "EMP001",
    "aadhaar_verified": true,
    "verified_at": "2025-03-05T12:00:00"
  }
}
```

**Error Responses:**
- `400` - Missing required fields
- `400` - Invalid OTP
- `400` - OTP expired
- `400` - Maximum attempts exceeded
- `404` - No OTP found

---

## Biometric Endpoints

### 10. Biometric Enrollment

Enroll biometric template.

**Endpoint:** `POST /biometric-enroll`

**Request Body:**
```json
{
  "employee_id": "EMP001",
  "biometric_data": "base64_encoded_biometric_data"
}
```

**Success Response (200):**
```json
{
  "status": "success",
  "message": "Biometric enrolled successfully",
  "data": {
    "employee_id": "EMP001",
    "biometric_enrolled": true,
    "enrolled_at": "2025-03-05T12:00:00"
  }
}
```

**Error Responses:**
- `400` - Missing required fields
- `404` - User not found

---

### 11. Biometric Authentication

Authenticate using biometric data.

**Endpoint:** `POST /biometric-auth`

**Request Body:**
```json
{
  "employee_id": "EMP001",
  "biometric_data": "base64_encoded_biometric_data"
}
```

**Success Response (200):**
```json
{
  "status": "success",
  "message": "Biometric authentication successful",
  "data": {
    "employee_id": "EMP001",
    "authenticated": true,
    "auth_method": "biometric"
  }
}
```

**Error Responses:**
- `400` - Missing required fields
- `401` - Authentication failed
- `404` - Biometric not enrolled

---

## User Data Endpoints

### 12. Get Dashboard

Retrieve user dashboard data.

**Endpoint:** `GET /dashboard`

**Headers:**
```
Authorization: Bearer <session_token>
```

**Success Response (200):**
```json
{
  "status": "success",
  "message": "Dashboard data retrieved successfully",
  "data": {
    "name": "John Doe",
    "employee_id": "EMP001",
    "email": "john.doe@company.com",
    "mobile": "9876543210",
    "verification_status": {
      "mobile_verified": true,
      "pan_verified": true,
      "aadhaar_verified": true,
      "biometric_enrolled": true
    },
    "account_created": "2025-03-05T10:00:00"
  }
}
```

**Error Responses:**
- `401` - Session token missing
- `401` - Invalid session token
- `401` - Session expired

---

## Error Handling

### Common Error Response Format

```json
{
  "status": "error",
  "message": "Descriptive error message"
}
```

### Validation Errors

For OTP verification with remaining attempts:

```json
{
  "status": "error",
  "message": "Invalid OTP",
  "attempts_remaining": 2
}
```

---

## Rate Limiting

- OTP requests: Maximum 3 attempts
- OTP validity: 10 minutes
- Session validity: 24 hours

---

## Authentication Flow

1. **Register** → Create account with basic details
2. **Login** → Authenticate and receive session token
3. **Mobile OTP** → Verify mobile number
4. **PAN Verification** → Validate identity document
5. **Aadhaar OTP** → Verify government ID
6. **Biometric Enrollment** → Register biometric data
7. **Dashboard Access** → Access secured portal

---

## Security Considerations

1. **Passwords:** Hashed using SHA-256
2. **Session Tokens:** 32-character alphanumeric strings
3. **OTP Storage:** Temporary, expires after 10 minutes
4. **Bearer Authentication:** Required for protected routes
5. **CORS:** Enabled for frontend origin

---

## Testing with cURL

### Register User
```bash
curl -X POST http://localhost:5000/register \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "employee_id": "EMP001",
    "email": "john@company.com",
    "mobile": "9876543210",
    "password": "password123"
  }'
```

### Login
```bash
curl -X POST http://localhost:5000/login \
  -H "Content-Type: application/json" \
  -d '{
    "employee_id": "EMP001",
    "password": "password123"
  }'
```

### Get Dashboard (with token)
```bash
curl -X GET http://localhost:5000/dashboard \
  -H "Authorization: Bearer <your_session_token>"
```

---

## Production Considerations

Before deploying to production:

1. Remove OTP from API responses
2. Integrate real SMS gateway
3. Connect to government APIs for PAN/Aadhaar
4. Use database instead of in-memory storage
5. Implement proper logging
6. Add rate limiting middleware
7. Use HTTPS
8. Add request validation middleware
9. Implement proper error handling
10. Add API versioning
