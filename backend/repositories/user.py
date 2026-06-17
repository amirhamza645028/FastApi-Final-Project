import os
from fastapi import HTTPException, status, Depends
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from sqlalchemy import func
from sqlalchemy.exc import IntegrityError

from utils.consts import UPLOAD_FOLDER
from db.models.user import User
from db.session import get_db
from utils.password_manager import PasswordManager
from utils.jwt_manager import verify_token
from utils.password_manager import PasswordManager

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="v1/users/token")



class UserRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def get_user_by_email(self, email: str) -> User | None:
    #    query = f"select * from users where lower(email) = lower({email})"
        return self.db.query(User).filter(
            func.lower(User.email) == func.lower(email)
        ).first()
  
    def create_user(self, email: str, password: str, is_active: bool = True, is_superuser: bool = False) -> User:
    #    Check if this email already exist
        existed_user = self.get_user_by_email(email=email)
        if existed_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )
        _hashed_password = PasswordManager.get_password_hash(password=password)
        """
        insert into users (email , password)
        values (:email, :_hashed_password)
        """
        db_user = User(
            email=email,
            password=_hashed_password,
            is_active=is_active,
            is_superuser=is_superuser,
            username=email.split('@')[0]
        )
        self.db.add(db_user)

        try:
            self.db.commit()
            self.db.refresh(db_user)
        except IntegrityError:
            self.db.rollback()
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )
        return db_user

    def get_user_by_id(self, id: int) -> User | None:
        return self.db.query(User).filter(
            User.id == id,
            User.is_active.is_(True)
        ).first()

    def get_user_for_token(self, email: str, password: str) -> User | None:
        user = self.get_user_by_email(email=email)
        if not user:
            raise HTTPException(status_code=401, detail="Invalid credentials")
        is_password_matched = PasswordManager.verify_password(password, user.password)
        if not is_password_matched:
            raise HTTPException(status_code=401, detail="Invalid credentials")
        return user
    
    @staticmethod
    def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
        payload = verify_token(token)
        if payload is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token"
            )
        
        user = db.query(User).filter(
            User.id == payload.get("sub"), 
            User.is_active.is_(True)
        ).first()

        if user is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        
        return user


    def remove_previous_image(self, old_image_path):
       # Remove the old image from the file system if it exists
       try:
           # Convert the image_url to the actual file path
           old_image_file_path = os.path.join(UPLOAD_FOLDER, old_image_path)
           if os.path.exists(old_image_file_path):
               os.remove(old_image_file_path)
       except Exception as e:
           print(e)
           return False
       return True
  
    def save_image_path_to_db(self, user: User, new_image_path:str):
        user.image_url = new_image_path
        
        try:
            self.db.add(user)
            self.db.commit()
        except IntegrityError:
            self.db.rollback()
