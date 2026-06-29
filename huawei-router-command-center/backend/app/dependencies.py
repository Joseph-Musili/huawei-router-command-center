from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import JWTError, jwt
from sqlalchemy.orm import Session
from app.core.config import settings
from app.db.models import User, RouterProfile
from app.db.session import get_db
bearer=HTTPBearer()
def current_user(credentials:HTTPAuthorizationCredentials=Depends(bearer), db:Session=Depends(get_db)):
    try: sub=jwt.decode(credentials.credentials, settings.secret_key, algorithms=["HS256"])["sub"]
    except (JWTError, KeyError): raise HTTPException(401,"Invalid or expired token")
    user=db.get(User,int(sub))
    if not user or not user.is_active: raise HTTPException(401,"Inactive user")
    return user
def owned_profile(profile_id:int, user:User=Depends(current_user), db:Session=Depends(get_db)):
    profile=db.query(RouterProfile).filter(RouterProfile.id==profile_id, RouterProfile.user_id==user.id).first()
    if not profile: raise HTTPException(404,"Router profile not found")
    return profile
