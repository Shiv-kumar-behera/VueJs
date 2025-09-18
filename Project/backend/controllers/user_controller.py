from flask import request, jsonify
from config import Session
from models.user_model import UserModel
from config import get_token
from config import verify_token
import bcrypt

# User signup route
def signup():
    data = request.json
    username = data.get('username')
    password = data.get('password')
    if not username or not password:
        return jsonify({"error": "Username and password are required"}), 400
    
    session = Session()
    try:
        if session.query(UserModel).filter_by(username=username).first():
            return jsonify({"error": "Username already exists"}), 400
        hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
        new_user = UserModel(username=username, password=hashed_password.decode('utf-8'))
        session.add(new_user)
        session.commit()
        return jsonify({"token": get_token(new_user)}), 201
    except Exception as e:
        session.rollback()
        return jsonify({"error": str(e)}), 500

# User login route
def login():
    data = request.json
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({"error": "Username and password are required"}), 400
    
    session = Session()
    try:
        user = session.query(UserModel).filter_by(username=username).first()
        if not user:
            return jsonify({"error": "User not found"}), 404
        if user and bcrypt.checkpw(password.encode('utf-8'), user.password.encode('utf-8')):
            return jsonify({"token": get_token(user)}), 200
        else:
            return jsonify({"error": "Invalid password"}), 401
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# Get all users route
def get_users():
    session = Session()
    try:
        users = session.query(UserModel).all()
        user_list = [{"id": user.id, "username": user.username} for user in users]
        return jsonify(user_list), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        session.close()

# Get user by ID
def get_user(user_id):
    session = Session()
    try:
        user = session.query(UserModel).filter_by(id=user_id).first()
        if user:
            return jsonify({"id": user.id, "username": user.username}), 200
        else:
            return jsonify({"error": "User not found"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        session.close()

# Get user by username
def get_user_by_username(username):
    session = Session()
    try:
        user = session.query(UserModel).filter_by(username=username).first()
        if user:
            return jsonify({"id": user.id, "username": user.username}), 200
        else:
            return jsonify({"error": "User not found"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        session.close()

# Update username route
@verify_token
def update_user(current_user, user_id):
    data = request.json
    new_username = data.get('username')
    session = Session()
    try:
        if not new_username:
            return jsonify({"error": "New username is required"}), 400 
        if current_user["id"] != user_id:  
            return jsonify({"error": "Unauthorized"}), 403
        session.query(UserModel).filter_by(id=user_id).update({"username": new_username})
        session.commit()
        return jsonify({"message": "User updated successfully"}), 200
    except Exception as e:
        session.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        session.close()

# Update password route
@verify_token
def update_password(current_user, user_id):
    data = request.json
    new_password = data.get('password')
    session = Session()
    try:
        if not new_password:
            return jsonify({"error": "New password is required"}), 400
        if current_user["id"] != user_id:  
            return jsonify({"error": "Unauthorized"}), 403
        session.query(UserModel).filter_by(id=user_id).update({"password": new_password})
        session.commit()
        return jsonify({"message": "Password updated successfully"}), 200
    except Exception as e:
        session.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        session.close()

# Delete user route
@verify_token
def delete_user(current_user, user_id):
    session = Session()
    try:
        if current_user["id"] != user_id:  
            return jsonify({"error": "Unauthorized"}), 403
        session.query(UserModel).filter_by(id=user_id).delete()
        session.commit()
        return jsonify({"message": "User deleted successfully"}), 200
    except Exception as e:
        session.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        session.close()
