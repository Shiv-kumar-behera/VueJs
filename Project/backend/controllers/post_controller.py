from flask import request, jsonify
from config import Session, verify_token
from models.post_model import Post
from models.user_model import UserModel
import cloudinary.uploader

# Create a new post
@verify_token
def create_post(current_user):
    session = Session()
    data = request.form
    image_url = None
    if not data or not all(k in data for k in ('title', 'content', 'author')):
        return jsonify({'message': 'Invalid data'}), 400
    file = request.files.get('image')
    if file:
        try:
            upload_result = cloudinary.uploader.upload(file)
            image_url = upload_result.get('secure_url') 
        except Exception as e:
            return jsonify({'message': 'Image upload failed', 'error': str(e)}), 500
    else:
        image_url = None 
    new_post = Post(
        title=data.get('title'),
        image=image_url,
        content=data.get('content'),
        author=data.get('author'),
        user_id=session.query(UserModel).filter(UserModel.id == current_user["id"]).first().id
    )
    session.add(new_post)
    session.commit()
    post_dict = {
        "id": new_post.id,
        "title": new_post.title,
        "image": new_post.image,
        "content": new_post.content,
        "author": new_post.author,
        "created_at": new_post.created_at,
        "updated_at": new_post.updated_at
    }
    session.close()
    return jsonify(post_dict), 201

# Get all posts
def get_all_posts():
    session = Session()
    posts = session.query(Post).all()
    session.close()
    if posts:
        posts_list = [{
            "id": post.id,
            "title": post.title,
            "image": post.image,
            "content": post.content,
            "author": post.author,
            "created_at": post.created_at,
            "updated_at": post.updated_at
        } for post in posts]
        return jsonify(posts_list), 200
    return jsonify({'message': 'No posts found'}), 404

# Get a single post by ID
def get_post_by_id(post_id):
    session = Session()
    post = session.query(Post).filter(Post.id == post_id).first()
    session.close()
    if post:
        post_dict = {
            "id": post.id,
            "title": post.title,
            "image": post.image,
            "content": post.content,
            "author": post.author,
            "created_at": post.created_at,
            "updated_at": post.updated_at
        }
        return jsonify(post_dict), 200
    return jsonify({'message': 'Post not found'}), 404

# Update a post by ID
@verify_token
def update_post(current_user, post_id):
    session = Session()
    try:
        post = session.query(Post).filter(Post.id == post_id and Post.user_id == current_user["id"]).first()
        if not post:
            session.close()
            return jsonify({'message': 'Post not found'}), 404
        if post.user_id != current_user["id"]:
            session.close()
            return jsonify({'message': 'Unauthorized'}), 403
        data = request.json
        post.title = data.get('title', post.title)
        post.content = data.get('content', post.content)
        post.author = data.get('author', post.author)
        post_dict = {
            "id": post.id,
            "title": post.title,
            "image": post.image,
            "content": post.content,
            "author": post.author,
            "created_at": post.created_at,
            "updated_at": post.updated_at
        }
        session.commit()
        session.close()
        return jsonify(post_dict), 200
    except Exception as e:
        session.rollback()
        session.close()
        return jsonify({'message': 'An error occurred', 'error': str(e)}), 500

# Update a post's image by ID
@verify_token
def update_post_image(current_user, post_id):
    session = Session()
    try:
        post = session.query(Post).filter(Post.id == post_id and Post.user_id == current_user["id"]).first()
        if not post:
            session.close()
            return jsonify({'message': 'Post not found'}), 404
        if post.user_id != current_user["id"]:
            session.close()
            return jsonify({'message': 'Unauthorized'}), 403
        file = request.files.get('image')
        if not file:
            session.close()
            return jsonify({'message': 'No image provided'}), 400
        try:
            upload_result = cloudinary.uploader.upload(file)
            image_url = upload_result.get('secure_url') 
            post.image = image_url
        except Exception as e:
            session.close()
            return jsonify({'message': 'Image upload failed', 'error': str(e)}), 500
        post_dict = {
            "id": post.id,
            "title": post.title,
            "image": post.image,
            "content": post.content,
            "author": post.author,
            "created_at": post.created_at,
            "updated_at": post.updated_at
        }
        session.commit()
        session.close()
        return jsonify(post_dict), 200
    except Exception as e:
        session.rollback()
        session.close()
        return jsonify({'message': 'An error occurred', 'error': str(e)}), 500

# Delete a post by ID
@verify_token
def delete_post(current_user, post_id):
    session = Session()
    try:
        post = session.query(Post).filter(Post.id == post_id and Post.user_id == current_user["id"]).first()
        if not post:
            session.close()
            return jsonify({'message': 'Post not found'}), 404
        if post.user_id != current_user["id"]:
            session.close()
            return jsonify({'message': 'Unauthorized'}), 403
        
        session.delete(post)
        session.commit()
        session.close()
        return jsonify({'message': 'Post deleted successfully'}), 200
    except Exception as e:
        session.rollback()
        session.close()
        return jsonify({'message': 'An error occurred', 'error': str(e)}), 500

