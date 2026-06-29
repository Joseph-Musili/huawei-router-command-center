from datetime import datetime
from pydantic import BaseModel, EmailStr, HttpUrl, Field
class UserCreate(BaseModel): email: EmailStr; password: str = Field(min_length=10, max_length=128)
class Token(BaseModel): access_token: str; token_type: str = "bearer"
class RouterProfileCreate(BaseModel):
    name: str = Field(min_length=1,max_length=100)
    base_url: str
    username: str
    password: str = Field(min_length=1)
    model_hint: str|None=None
    verify_tls: bool=False
    is_default: bool=False
class RouterProfileOut(BaseModel):
    id:int; name:str; base_url:str; username:str; model_hint:str|None; verify_tls:bool; is_default:bool; created_at:datetime
    model_config={"from_attributes":True}
class LoginRequest(BaseModel): email:EmailStr; password:str
class WifiToggle(BaseModel): enabled: bool
class SmsSend(BaseModel): phone: str; message: str = Field(min_length=1,max_length=1600)
