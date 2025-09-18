from flask import Blueprint
from controllers.post_controller import create_post, get_all_posts, get_post_by_id, update_post, delete_post, update_post_image

post_bp = Blueprint('post_bp', __name__)

post_bp.route('/posts', methods=['GET'])(get_all_posts)
post_bp.route('/posts/<int:post_id>', methods=['GET'])(get_post_by_id)

post_bp.route('/posts', methods=['POST'])(create_post)

post_bp.route('/posts/<int:post_id>', methods=['PUT'])(update_post)
post_bp.route('/posts/<int:post_id>/image', methods=['PATCH'])(update_post_image)

post_bp.route('/posts/<int:post_id>', methods=['DELETE'])(delete_post)