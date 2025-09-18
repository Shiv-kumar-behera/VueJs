from sqlalchemy import Column, Integer, String, Text, DateTime, Sequence, ForeignKey, func
from config import Base
from sqlalchemy.orm import relationship
from models.user_model import UserModel

class Post(Base):
    __tablename__ = 'posts'
    id = Column(Integer, Sequence('post_id_seq'), primary_key=True, autoincrement=True)
    image = Column(String(255), nullable=True)
    title = Column(String(100), nullable=False)
    content = Column(Text, nullable=False)
    author = Column(String(50), nullable=False)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=True)
    user = relationship("UserModel", back_populates="posts")
    created_at = Column(DateTime(timezone=True), server_default=func.now())   
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
 
    def __repr__(self):
        return f"<Post(title={self.title}, author={self.author}, created_at={self.created_at}, updated_at={self.updated_at})>"

UserModel.posts = relationship("Post", order_by=Post.id, back_populates="user")