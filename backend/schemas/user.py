from email_validator import validate_email, EmailNotValidError
from pydantic import BaseModel, Field, EmailStr
from fastapi import HTTPException, status

class UserCreate(BaseModel):
   email : str
   password : str = Field(..., min_length=4)

   def __init__(self, **data):
        super().__init__(**data)

        if self.email:
            try:
                self.email = self.email.strip().lower()
                emailinfo = validate_email(
                    self.email,
                    check_deliverability=False
                )
                self.email = emailinfo.normalized
            except EmailNotValidError as e:
                print(e)
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Not a valid email!"
                )
        

class UserView(BaseModel):
   id: int
   email: EmailStr # -> str
   is_active : bool

   class Config():  #tells pydantic to convert even non dict obj to json
       orm_mode = True


class Token(BaseModel):
   access_token: str
   refresh_token: str
   token_type: str = "bearer"
