from pydantic import BaseModel,Emailstr

class UserRegister(BaseModel):
    full_name: str 
    email: Emailstr
    password: str


    
    
    
    