"""
Company Portal Authentication System - Backend API
Multi-layer authentication system with OTP, PAN, Aadhaar, and Biometric verification
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import re
import random
import string
from datetime import datetime, timedelta
import hashlib

app = Flask(__name__)
CORS(app)

# In-memory storage for demo purposes (use database in production)
users_db = {}
otp_storage = {}
sessions = {}
biometric_templates = {}

# ==================== HELPER FUNCTIONS ====================

def generate_otp():
    """Generate 6-digit OTP"""
    return ''.join(random.choices(string.digits, k=6))

def validate_pan(pan):
    """Validate PAN card format (ABCDE1234F)"""
    pattern = r'^[A-Z]{5}[0-9]{4}[A-Z]{1}$'
    return bool(re.match(pattern, pan.upper()))

def validate_aadhaar(aadhaar):
    """Validate Aadhaar number format (12 digits)"""
    pattern = r'^\d{12}$'
    return bool(re.match(pattern, aadhaar))

def validate_mobile(mobile):
    """Validate mobile number (10 digits)"""
    pattern = r'^[6-9]\d{9}$'
    return bool(re.match(pattern, mobile))

def hash_password(password):
    """Hash password using SHA256"""
    return hashlib.sha256(password.encode()).hexdigest()

def generate_session_token():
    """Generate unique session token"""
    return ''.join(random.choices(string.ascii_letters + string.digits, k=32))

# ==================== API ENDPOINTS ====================

@app.route('/', methods=['GET'])
def home():
    """API health check"""
    return jsonify({
        'status': 'success',
        'message': 'Company Portal Authentication API is running',
        'version': '1.0.0',
        'timestamp': datetime.now().isoformat()
    }), 200

@app.route('/register', methods=['POST'])
def register():
    """
    Register new user with basic details
    Required: name, employee_id, email, password, mobile
    """
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['name', 'employee_id', 'email', 'password', 'mobile']
        for field in required_fields:
            if field not in data or not data[field]:
                return jsonify({
                    'status': 'error',
                    'message': f'Missing required field: {field}'
                }), 400
        
        employee_id = data['employee_id']
        mobile = data['mobile']
        email = data['email']
        
        # Check if user already exists
        if employee_id in users_db:
            return jsonify({
                'status': 'error',
                'message': 'Employee ID already registered'
            }), 400
        
        # Validate mobile number
        if not validate_mobile(mobile):
            return jsonify({
                'status': 'error',
                'message': 'Invalid mobile number format'
            }), 400
        
        # Store user data
        users_db[employee_id] = {
            'name': data['name'],
            'employee_id': employee_id,
            'email': email,
            'password': hash_password(data['password']),
            'mobile': mobile,
            'is_verified': False,
            'pan_verified': False,
            'aadhaar_verified': False,
            'biometric_enrolled': False,
            'created_at': datetime.now().isoformat()
        }
        
        return jsonify({
            'status': 'success',
            'message': 'User registered successfully',
            'data': {
                'employee_id': employee_id,
                'name': data['name'],
                'email': email
            }
        }), 201
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'Registration failed: {str(e)}'
        }), 500

@app.route('/login', methods=['POST'])
def login():
    """
    User login with employee_id and password
    """
    try:
        data = request.get_json()
        
        employee_id = data.get('employee_id')
        password = data.get('password')
        
        if not employee_id or not password:
            return jsonify({
                'status': 'error',
                'message': 'Employee ID and password are required'
            }), 400
        
        # Check if user exists
        if employee_id not in users_db:
            return jsonify({
                'status': 'error',
                'message': 'Invalid credentials'
            }), 401
        
        user = users_db[employee_id]
        
        # Verify password
        if user['password'] != hash_password(password):
            return jsonify({
                'status': 'error',
                'message': 'Invalid credentials'
            }), 401
        
        # Generate session token
        session_token = generate_session_token()
        sessions[session_token] = {
            'employee_id': employee_id,
            'created_at': datetime.now(),
            'expires_at': datetime.now() + timedelta(hours=24)
        }
        
        return jsonify({
            'status': 'success',
            'message': 'Login successful',
            'data': {
                'session_token': session_token,
                'employee_id': employee_id,
                'name': user['name'],
                'verification_status': {
                    'mobile_verified': user['is_verified'],
                    'pan_verified': user['pan_verified'],
                    'aadhaar_verified': user['aadhaar_verified'],
                    'biometric_enrolled': user['biometric_enrolled']
                }
            }
        }), 200
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'Login failed: {str(e)}'
        }), 500

@app.route('/send-otp', methods=['POST'])
def send_otp():
    """
    Send OTP to registered mobile number
    Required: employee_id, mobile
    """
    try:
        data = request.get_json()
        
        employee_id = data.get('employee_id')
        mobile = data.get('mobile')
        
        if not employee_id or not mobile:
            return jsonify({
                'status': 'error',
                'message': 'Employee ID and mobile number are required'
            }), 400
        
        # Verify user exists
        if employee_id not in users_db:
            return jsonify({
                'status': 'error',
                'message': 'User not found'
            }), 404
        
        user = users_db[employee_id]
        
        # Verify mobile number matches
        if user['mobile'] != mobile:
            return jsonify({
                'status': 'error',
                'message': 'Mobile number does not match registered number'
            }), 400
        
        # Generate and store OTP
        otp = generate_otp()
        otp_storage[mobile] = {
            'otp': otp,
            'employee_id': employee_id,
            'created_at': datetime.now(),
            'expires_at': datetime.now() + timedelta(minutes=10),
            'attempts': 0
        }
        
        # In production, send OTP via SMS gateway
        print(f"OTP for {mobile}: {otp}")  # For testing purposes
        
        return jsonify({
            'status': 'success',
            'message': 'OTP sent successfully',
            'data': {
                'mobile': mobile,
                'otp_sent': True,
                'expires_in': '10 minutes',
                'otp': otp  # Remove this in production!
            }
        }), 200
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'Failed to send OTP: {str(e)}'
        }), 500

@app.route('/verify-otp', methods=['POST'])
def verify_otp():
    """
    Verify OTP for mobile number
    Required: employee_id, mobile, otp
    """
    try:
        data = request.get_json()
        
        employee_id = data.get('employee_id')
        mobile = data.get('mobile')
        otp = data.get('otp')
        
        if not all([employee_id, mobile, otp]):
            return jsonify({
                'status': 'error',
                'message': 'Employee ID, mobile number, and OTP are required'
            }), 400
        
        # Check if OTP exists
        if mobile not in otp_storage:
            return jsonify({
                'status': 'error',
                'message': 'No OTP found for this mobile number'
            }), 404
        
        otp_data = otp_storage[mobile]
        
        # Check if OTP expired
        if datetime.now() > otp_data['expires_at']:
            del otp_storage[mobile]
            return jsonify({
                'status': 'error',
                'message': 'OTP has expired. Please request a new one.'
            }), 400
        
        # Check attempts
        if otp_data['attempts'] >= 3:
            del otp_storage[mobile]
            return jsonify({
                'status': 'error',
                'message': 'Maximum OTP attempts exceeded'
            }), 400
        
        # Verify OTP
        if otp_data['otp'] != otp:
            otp_data['attempts'] += 1
            return jsonify({
                'status': 'error',
                'message': 'Invalid OTP',
                'attempts_remaining': 3 - otp_data['attempts']
            }), 400
        
        # OTP verified successfully
        users_db[employee_id]['is_verified'] = True
        del otp_storage[mobile]
        
        return jsonify({
            'status': 'success',
            'message': 'Mobile number verified successfully',
            'data': {
                'employee_id': employee_id,
                'mobile_verified': True
            }
        }), 200
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'OTP verification failed: {str(e)}'
        }), 500

@app.route('/verify-pan', methods=['POST'])
def verify_pan():
    """
    Verify PAN card details
    Required: employee_id, pan_number, name
    """
    try:
        data = request.get_json()
        
        employee_id = data.get('employee_id')
        pan_number = data.get('pan_number', '').upper()
        name = data.get('name')
        
        if not all([employee_id, pan_number, name]):
            return jsonify({
                'status': 'error',
                'message': 'Employee ID, PAN number, and name are required'
            }), 400
        
        # Verify user exists
        if employee_id not in users_db:
            return jsonify({
                'status': 'error',
                'message': 'User not found'
            }), 404
        
        # Validate PAN format
        if not validate_pan(pan_number):
            return jsonify({
                'status': 'error',
                'message': 'Invalid PAN card format. Expected format: ABCDE1234F'
            }), 400
        
        # Simulate PAN verification (in production, integrate with government API)
        user = users_db[employee_id]
        
        # Basic name matching (simplified)
        if name.lower() not in user['name'].lower():
            return jsonify({
                'status': 'error',
                'message': 'Name does not match with registered name'
            }), 400
        
        # Update user data
        users_db[employee_id]['pan_number'] = pan_number
        users_db[employee_id]['pan_verified'] = True
        users_db[employee_id]['pan_verified_at'] = datetime.now().isoformat()
        
        return jsonify({
            'status': 'success',
            'message': 'PAN card verified successfully',
            'data': {
                'employee_id': employee_id,
                'pan_number': pan_number,
                'pan_verified': True,
                'verified_at': datetime.now().isoformat()
            }
        }), 200
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'PAN verification failed: {str(e)}'
        }), 500

@app.route('/send-aadhaar-otp', methods=['POST'])
def send_aadhaar_otp():
    """
    Send OTP for Aadhaar verification
    Required: employee_id, aadhaar_number
    """
    try:
        data = request.get_json()
        
        employee_id = data.get('employee_id')
        aadhaar_number = data.get('aadhaar_number')
        
        if not employee_id or not aadhaar_number:
            return jsonify({
                'status': 'error',
                'message': 'Employee ID and Aadhaar number are required'
            }), 400
        
        # Verify user exists
        if employee_id not in users_db:
            return jsonify({
                'status': 'error',
                'message': 'User not found'
            }), 404
        
        # Validate Aadhaar format
        if not validate_aadhaar(aadhaar_number):
            return jsonify({
                'status': 'error',
                'message': 'Invalid Aadhaar number. Must be 12 digits.'
            }), 400
        
        # Generate and store OTP
        otp = generate_otp()
        aadhaar_key = f"aadhaar_{aadhaar_number}"
        otp_storage[aadhaar_key] = {
            'otp': otp,
            'employee_id': employee_id,
            'aadhaar_number': aadhaar_number,
            'created_at': datetime.now(),
            'expires_at': datetime.now() + timedelta(minutes=10),
            'attempts': 0
        }
        
        # In production, send OTP via Aadhaar gateway
        print(f"Aadhaar OTP for {aadhaar_number}: {otp}")  # For testing
        
        return jsonify({
            'status': 'success',
            'message': 'Aadhaar OTP sent successfully',
            'data': {
                'aadhaar_number': aadhaar_number,
                'otp_sent': True,
                'expires_in': '10 minutes',
                'otp': otp  # Remove this in production!
            }
        }), 200
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'Failed to send Aadhaar OTP: {str(e)}'
        }), 500

@app.route('/verify-aadhaar', methods=['POST'])
def verify_aadhaar():
    """
    Verify Aadhaar OTP
    Required: employee_id, aadhaar_number, otp
    """
    try:
        data = request.get_json()
        
        employee_id = data.get('employee_id')
        aadhaar_number = data.get('aadhaar_number')
        otp = data.get('otp')
        
        if not all([employee_id, aadhaar_number, otp]):
            return jsonify({
                'status': 'error',
                'message': 'Employee ID, Aadhaar number, and OTP are required'
            }), 400
        
        aadhaar_key = f"aadhaar_{aadhaar_number}"
        
        # Check if OTP exists
        if aadhaar_key not in otp_storage:
            return jsonify({
                'status': 'error',
                'message': 'No OTP found for this Aadhaar number'
            }), 404
        
        otp_data = otp_storage[aadhaar_key]
        
        # Check if OTP expired
        if datetime.now() > otp_data['expires_at']:
            del otp_storage[aadhaar_key]
            return jsonify({
                'status': 'error',
                'message': 'OTP has expired. Please request a new one.'
            }), 400
        
        # Check attempts
        if otp_data['attempts'] >= 3:
            del otp_storage[aadhaar_key]
            return jsonify({
                'status': 'error',
                'message': 'Maximum OTP attempts exceeded'
            }), 400
        
        # Verify OTP
        if otp_data['otp'] != otp:
            otp_data['attempts'] += 1
            return jsonify({
                'status': 'error',
                'message': 'Invalid OTP',
                'attempts_remaining': 3 - otp_data['attempts']
            }), 400
        
        # OTP verified successfully
        users_db[employee_id]['aadhaar_number'] = aadhaar_number
        users_db[employee_id]['aadhaar_verified'] = True
        users_db[employee_id]['aadhaar_verified_at'] = datetime.now().isoformat()
        del otp_storage[aadhaar_key]
        
        return jsonify({
            'status': 'success',
            'message': 'Aadhaar verified successfully',
            'data': {
                'employee_id': employee_id,
                'aadhaar_verified': True,
                'verified_at': datetime.now().isoformat()
            }
        }), 200
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'Aadhaar verification failed: {str(e)}'
        }), 500

@app.route('/biometric-enroll', methods=['POST'])
def biometric_enroll():
    """
    Enroll biometric template (simulated)
    Required: employee_id, biometric_data
    """
    try:
        data = request.get_json()
        
        employee_id = data.get('employee_id')
        biometric_data = data.get('biometric_data')  # Base64 encoded fingerprint/face data
        
        if not employee_id or not biometric_data:
            return jsonify({
                'status': 'error',
                'message': 'Employee ID and biometric data are required'
            }), 400
        
        # Verify user exists
        if employee_id not in users_db:
            return jsonify({
                'status': 'error',
                'message': 'User not found'
            }), 404
        
        # Store biometric template (in production, use secure biometric storage)
        biometric_hash = hashlib.sha256(biometric_data.encode()).hexdigest()
        biometric_templates[employee_id] = {
            'template_hash': biometric_hash,
            'enrolled_at': datetime.now().isoformat(),
            'type': 'fingerprint'  # or 'face'
        }
        
        # Update user status
        users_db[employee_id]['biometric_enrolled'] = True
        users_db[employee_id]['biometric_enrolled_at'] = datetime.now().isoformat()
        
        return jsonify({
            'status': 'success',
            'message': 'Biometric enrolled successfully',
            'data': {
                'employee_id': employee_id,
                'biometric_enrolled': True,
                'enrolled_at': datetime.now().isoformat()
            }
        }), 200
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'Biometric enrollment failed: {str(e)}'
        }), 500

@app.route('/biometric-auth', methods=['POST'])
def biometric_auth():
    """
    Authenticate using biometric data
    Required: employee_id, biometric_data
    """
    try:
        data = request.get_json()
        
        employee_id = data.get('employee_id')
        biometric_data = data.get('biometric_data')
        
        if not employee_id or not biometric_data:
            return jsonify({
                'status': 'error',
                'message': 'Employee ID and biometric data are required'
            }), 400
        
        # Check if biometric enrolled
        if employee_id not in biometric_templates:
            return jsonify({
                'status': 'error',
                'message': 'Biometric not enrolled for this user'
            }), 404
        
        # Verify biometric match
        biometric_hash = hashlib.sha256(biometric_data.encode()).hexdigest()
        stored_template = biometric_templates[employee_id]
        
        if stored_template['template_hash'] != biometric_hash:
            return jsonify({
                'status': 'error',
                'message': 'Biometric authentication failed'
            }), 401
        
        # Authentication successful
        return jsonify({
            'status': 'success',
            'message': 'Biometric authentication successful',
            'data': {
                'employee_id': employee_id,
                'authenticated': True,
                'auth_method': 'biometric'
            }
        }), 200
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'Biometric authentication failed: {str(e)}'
        }), 500

@app.route('/dashboard', methods=['GET'])
def dashboard():
    """
    Get user dashboard data
    Required: session_token in headers
    """
    try:
        session_token = request.headers.get('Authorization', '').replace('Bearer ', '')
        
        if not session_token:
            return jsonify({
                'status': 'error',
                'message': 'Session token is required'
            }), 401
        
        # Verify session
        if session_token not in sessions:
            return jsonify({
                'status': 'error',
                'message': 'Invalid session token'
            }), 401
        
        session = sessions[session_token]
        
        # Check if session expired
        if datetime.now() > session['expires_at']:
            del sessions[session_token]
            return jsonify({
                'status': 'error',
                'message': 'Session expired'
            }), 401
        
        employee_id = session['employee_id']
        user = users_db[employee_id]
        
        # Remove sensitive data
        dashboard_data = {
            'name': user['name'],
            'employee_id': user['employee_id'],
            'email': user['email'],
            'mobile': user['mobile'],
            'verification_status': {
                'mobile_verified': user['is_verified'],
                'pan_verified': user['pan_verified'],
                'aadhaar_verified': user['aadhaar_verified'],
                'biometric_enrolled': user['biometric_enrolled']
            },
            'account_created': user['created_at']
        }
        
        return jsonify({
            'status': 'success',
            'message': 'Dashboard data retrieved successfully',
            'data': dashboard_data
        }), 200
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'Failed to retrieve dashboard: {str(e)}'
        }), 500

@app.route('/logout', methods=['POST'])
def logout():
    """
    Logout user and invalidate session
    Required: session_token in headers
    """
    try:
        session_token = request.headers.get('Authorization', '').replace('Bearer ', '')
        
        if session_token in sessions:
            del sessions[session_token]
        
        return jsonify({
            'status': 'success',
            'message': 'Logged out successfully'
        }), 200
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'Logout failed: {str(e)}'
        }), 500

# ==================== ERROR HANDLERS ====================

@app.errorhandler(404)
def not_found(error):
    return jsonify({
        'status': 'error',
        'message': 'Endpoint not found'
    }), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({
        'status': 'error',
        'message': 'Internal server error'
    }), 500

# ==================== MAIN ====================

if __name__ == '__main__':
    print("=" * 60)
    print("Company Portal Authentication System - Backend API")
    print("=" * 60)
    print("Server starting on http://localhost:5000")
    print("API Endpoints:")
    print("  POST /register - Register new user")
    print("  POST /login - User login")
    print("  POST /send-otp - Send mobile OTP")
    print("  POST /verify-otp - Verify mobile OTP")
    print("  POST /verify-pan - Verify PAN card")
    print("  POST /send-aadhaar-otp - Send Aadhaar OTP")
    print("  POST /verify-aadhaar - Verify Aadhaar OTP")
    print("  POST /biometric-enroll - Enroll biometric")
    print("  POST /biometric-auth - Biometric authentication")
    print("  GET  /dashboard - User dashboard")
    print("  POST /logout - Logout user")
    print("=" * 60)
    app.run(debug=True, host='0.0.0.0', port=5000)
