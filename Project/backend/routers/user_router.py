from controllers.user_controller import signup, login, get_users, get_user, get_user_by_username, update_user, update_password, delete_user
from flask import Blueprint

user_bp = Blueprint('user_bp', __name__)

user_bp.route('/users/<int:user_id>', methods=['GET'])(get_user)
user_bp.route('/users', methods=['GET'])(get_users)
user_bp.route('/user/<string:username>', methods=['POST'])(get_user_by_username)

user_bp.route('/signup', methods=['POST'])(signup)
user_bp.route('/login', methods=['POST'])(login)

user_bp.route('/users/<int:user_id>', methods=['PUT'])(update_user)
user_bp.route('/users/<int:user_id>/password', methods=['PUT'])(update_password)

user_bp.route('/users/<int:user_id>', methods=['DELETE'])(delete_user)