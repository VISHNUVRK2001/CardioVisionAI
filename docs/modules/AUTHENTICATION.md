# Authentication Module Documentation

## Overview

The Authentication module handles user management, including registration, login functionality, and session control. It provides security features to protect patient data and ensure only authorized users can access the system.

## File Structure

- **`auth.py`**: Contains all authentication-related functions and the login decorator

## Dependencies

- **Flask**: For session management and request handling
- **JSON**: For storing user data in a JSON file
- **Werkzeug.security**: For password hashing and verification

## Core Functions

### `get_users()`

```python
def get_users():
    """Get all users from the JSON file"""
```

- **Purpose**: Retrieves all user records from the JSON storage
- **Returns**: List of user dictionaries containing ID, email, and password hash
- **Usage**: Used by other auth functions to access user data

### `save_users(users)`

```python
def save_users(users):
    """Save users to the JSON file"""
```

- **Purpose**: Persists user data to JSON storage
- **Parameters**: `users` - List of user dictionaries
- **Usage**: Called after user creation or modification

### `get_user(email)`

```python
def get_user(email):
    """Get a user by email"""
```

- **Purpose**: Retrieves a specific user record by email
- **Parameters**: `email` - Email address of the user to find
- **Returns**: User dictionary if found, None otherwise
- **Usage**: Used for login verification and to check if a user exists

### `validate_login(email, password)`

```python
def validate_login(email, password):
    """Validate user login credentials"""
```

- **Purpose**: Verifies user login credentials
- **Parameters**:
  - `email` - Email address entered by the user
  - `password` - Password entered by the user
- **Returns**: Boolean indicating if login is valid
- **Implementation**: Uses Werkzeug's `check_password_hash` for secure password verification
- **Usage**: Called from the login route in `app.py`

### `register_user(email, password)`

```python
def register_user(email, password):
    """Register a new user"""
```

- **Purpose**: Creates a new user account
- **Parameters**:
  - `email` - Email address for the new user
  - `password` - Password for the new user
- **Returns**: User ID if registration is successful, None otherwise
- **Implementation**:
  - Generates a unique user ID
  - Hashes the password using Werkzeug's `generate_password_hash`
  - Adds the user to storage
- **Usage**: Called from the register route in `app.py`

### `login_required(f)`

```python
def login_required(f):
    """Decorator to require login for a route"""
```

- **Purpose**: Decorator that restricts access to authenticated users only
- **Parameters**: `f` - The route function to be wrapped
- **Returns**: Decorated function that checks for authentication
- **Implementation**:
  - Verifies that a user ID exists in the session
  - Redirects to login page if not authenticated
  - Calls the original route function if authenticated
- **Usage**: Applied to routes that require authentication in `app.py`

## Security Measures

1. **Password Hashing**: Passwords are never stored in plain text; they are hashed using Werkzeug's security functions
2. **Session-based Authentication**: Uses Flask's session to maintain user authentication state
3. **Login Required Decorator**: Protects sensitive routes from unauthorized access

## Data Storage

User data is stored in `data/users.json` with the following structure:

```json
[
  {
    "id": "unique-id-1",
    "email": "user@example.com",
    "password": "hashed-password-string"
  },
  {
    "id": "unique-id-2",
    "email": "another@example.com",
    "password": "hashed-password-string"
  }
]
```

## Usage Example

```python
# Register a new user
user_id = register_user("doctor@hospital.com", "secure_password")

# Validate login
is_valid = validate_login("doctor@hospital.com", "secure_password")

# Get user by email
user = get_user("doctor@hospital.com")
```

## Protected Routes

The following routes in `app.py` are protected with the `@login_required` decorator:

- `/home` - Hospital mapping page
- `/patient-form` - Add new patient form
- `/submit-patient` - Patient data submission
- `/analysis-result` - View analysis results
- `/download-report` - Download PDF reports
- `/patient-records` - View all patient records

## Future Enhancements

Potential improvements for the authentication system:

1. **Email Verification**: Add email verification for new accounts
2. **Password Reset**: Implement password recovery functionality
3. **Role-Based Access Control**: Introduce different user roles with varying permissions
4. **Multi-factor Authentication**: Add optional 2FA for enhanced security
5. **Database Migration**: Move from JSON file storage to a SQL database for better scalability