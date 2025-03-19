import json
import os
import uuid
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
from flask import session, redirect, url_for, flash

# Path to the users JSON file
USERS_FILE = 'data/users.json'

def get_users():
    """Get all users from the JSON file"""
    if not os.path.exists(USERS_FILE):
        return []
    
    try:
        with open(USERS_FILE, 'r') as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        return []

def save_users(users):
    """Save users to the JSON file"""
    with open(USERS_FILE, 'w') as f:
        json.dump(users, f, indent=4)

def get_user(email):
    """Get a user by email"""
    users = get_users()
    for user in users:
        if user['email'] == email:
            return user
    return None

def validate_login(email, password):
    """Validate user login credentials"""
    user = get_user(email)
    if not user:
        return False
    
    return check_password_hash(user['password'], password)

def register_user(email, password):
    """Register a new user"""
    users = get_users()
    
    # Check if user already exists
    if any(user['email'] == email for user in users):
        return None
    
    # Create new user
    user_id = str(uuid.uuid4())
    new_user = {
        'id': user_id,
        'email': email,
        'password': generate_password_hash(password)
    }
    
    # Add to users list and save
    users.append(new_user)
    save_users(users)
    
    return user_id

def login_required(f):
    """Decorator to require login for a route"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please log in to access this page', 'warning')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function
