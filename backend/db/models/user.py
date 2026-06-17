from db.base_class import Base

from sqlalchemy import Column, Boolean, String
from sqlalchemy.orm import relationship

class User(Base):
    email = Column(String(255), nullable=False, unique=True, index=True)
    password = Column(String, nullable=False)

    is_superuser = Column(Boolean(), default=False)
    is_active = Column(Boolean(), default=True)
    
    username = Column(String(255))

    image_url = Column(String, nullable=True)


    blogs = relationship("Blog",back_populates="lekhok")