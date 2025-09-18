from flask import Flask
from config import Base, engine
from routers.user_router import user_bp
from routers.post_router import post_bp
from flask_cors import CORS

app = Flask(__name__)

CORS(app)
Base.metadata.create_all(bind=engine)

app.register_blueprint(user_bp, url_prefix='/user')
app.register_blueprint(post_bp, url_prefix='/post')

@app.route('/')
def home():
    return "Welcome to the Blog Page"

if __name__ == '__main__':
    app.run(debug=True)