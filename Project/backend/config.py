from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from functools import wraps
from flask import request, jsonify
import os
import cloudinary
import jwt
import time

load_dotenv()

DB_HOST = os.getenv("Host")
DB_NAME = os.getenv("Database")
DB_USER = os.getenv("User")
DB_PASSWORD = os.getenv("Password")
DB_PORT = os.getenv("Port")

cloud_name = os.getenv("cloud_name")
api_key = os.getenv("api_key")
api_secret = os.getenv("api_secret")

jwt_secret_key = os.getenv('jwt_secret_key')

cloudinary.config(
    cloud_name=cloud_name,
    api_key=api_key,
    api_secret=api_secret,
    secure=True
)

def get_token(user):
    token = jwt.encode({
                "username": user.username,
                "id": user.id,
                "exp": int(time.time()) + 2 * 3600
            },
            jwt_secret_key,
            algorithm="HS256")
    return token

def verify_token(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        if 'Authorization' in request.headers:
            token = request.headers['Authorization'].split(" ")[1]
        if not token:
            return jsonify({"error": "Token is missing!"}), 401
        try:
            data = jwt.decode(token, jwt_secret_key, algorithms=["HS256"])
        except jwt.ExpiredSignatureError:
            return jsonify({"error": "Token has expired!"}), 401
        except jwt.InvalidTokenError:
            return jsonify({"error": "Invalid token!"}), 401
        return f(data, *args, **kwargs)
    return decorated

DB_URI = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

engine = create_engine(DB_URI, echo=True)

Session = sessionmaker(bind=engine)

Base = declarative_base()
