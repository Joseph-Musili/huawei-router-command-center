from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.db.models import User, RouterProfile, Metric, Alert
from app.schemas import UserCreate, LoginRequest, Token, RouterProfileCreate, RouterProfileOut, WifiToggle, SmsSend
from app.core.security import hash_password, verify_password, create_access_token, encrypt_secret
from app.dependencies import current_user, owned_profile
from app.services import client_for
router=APIRouter(prefix="/api")
@router.post("/auth/register",response_model=Token)
def register(data:UserCreate,db:Session=Depends(get_db)):
    if db.query(User).filter(User.email==data.email.lower()).first(): raise HTTPException(409,"Email already exists")
    user=User(email=data.email.lower(),password_hash=hash_password(data.password)); db.add(user); db.commit(); db.refresh(user)
    return Token(access_token=create_access_token(str(user.id)))
@router.post("/auth/login",response_model=Token)
def login(data:LoginRequest,db:Session=Depends(get_db)):
    user=db.query(User).filter(User.email==data.email.lower()).first()
    if not user or not verify_password(data.password,user.password_hash): raise HTTPException(401,"Invalid credentials")
    return Token(access_token=create_access_token(str(user.id)))
@router.get("/profiles",response_model=list[RouterProfileOut])
def profiles(user:User=Depends(current_user),db:Session=Depends(get_db)):
    return db.query(RouterProfile).filter(RouterProfile.user_id==user.id).order_by(RouterProfile.name).all()
@router.post("/profiles",response_model=RouterProfileOut)
def create_profile(data:RouterProfileCreate,user:User=Depends(current_user),db:Session=Depends(get_db)):
    if data.is_default: db.query(RouterProfile).filter(RouterProfile.user_id==user.id).update({RouterProfile.is_default:False})
    profile=RouterProfile(user_id=user.id,name=data.name,base_url=data.base_url.rstrip('/'),username=data.username,encrypted_password=encrypt_secret(data.password),model_hint=data.model_hint,verify_tls=data.verify_tls,is_default=data.is_default)
    db.add(profile); db.commit(); db.refresh(profile); return profile
@router.delete("/profiles/{profile_id}",status_code=204)
def delete_profile(profile:RouterProfile=Depends(owned_profile),db:Session=Depends(get_db)):
    db.delete(profile); db.commit()
@router.post("/profiles/{profile_id}/test")
def test_profile(profile:RouterProfile=Depends(owned_profile)):
    client=client_for(profile)
    try:return {"ok":True,"device":client.test_connection()}
    except Exception as exc: raise HTTPException(502,f"Router connection failed: {exc}")
    finally: client.close()
@router.get("/profiles/{profile_id}/snapshot")
def snapshot(profile:RouterProfile=Depends(owned_profile),db:Session=Depends(get_db)):
    client=client_for(profile)
    try:
        data=client.get_snapshot(); traffic=data.get("traffic",{}); signal=data.get("signal",{})
        metric=Metric(router_profile_id=profile.id,download_bps=int(traffic.get("CurrentDownloadRate") or 0),upload_bps=int(traffic.get("CurrentUploadRate") or 0),total_download_bytes=int(traffic.get("TotalDownload") or 0),total_upload_bytes=int(traffic.get("TotalUpload") or 0),rsrp=_number(signal.get("rsrp")),rsrq=_number(signal.get("rsrq")),sinr=_number(signal.get("sinr")),payload=data)
        db.add(metric); db.commit(); return data
    except Exception as exc: raise HTTPException(502,f"Unable to read router: {exc}")
    finally: client.close()
@router.post("/profiles/{profile_id}/reboot")
def reboot(profile:RouterProfile=Depends(owned_profile)):
    client=client_for(profile)
    try:return {"ok":True,"result":client.reboot()}
    finally: client.close()
@router.post("/profiles/{profile_id}/wifi")
def wifi(data:WifiToggle,profile:RouterProfile=Depends(owned_profile)):
    client=client_for(profile)
    try:return {"ok":True,"result":client.set_wifi_enabled(data.enabled)}
    finally: client.close()
@router.get("/profiles/{profile_id}/sms")
def sms(profile:RouterProfile=Depends(owned_profile)):
    client=client_for(profile)
    try:return client.sms_list()
    finally: client.close()
@router.post("/profiles/{profile_id}/sms")
def send_sms(data:SmsSend,profile:RouterProfile=Depends(owned_profile)):
    client=client_for(profile)
    try:return {"ok":True,"result":client.sms_send(data.phone,data.message)}
    finally: client.close()
@router.get("/profiles/{profile_id}/metrics")
def metrics(profile:RouterProfile=Depends(owned_profile),db:Session=Depends(get_db),limit:int=100):
    rows=db.query(Metric).filter(Metric.router_profile_id==profile.id).order_by(Metric.recorded_at.desc()).limit(min(limit,1000)).all()
    return [{"time":x.recorded_at,"download_bps":x.download_bps,"upload_bps":x.upload_bps,"rsrp":x.rsrp,"rsrq":x.rsrq,"sinr":x.sinr} for x in reversed(rows)]
@router.get("/profiles/{profile_id}/alerts")
def alerts(profile:RouterProfile=Depends(owned_profile),db:Session=Depends(get_db)):
    return db.query(Alert).filter(Alert.router_profile_id==profile.id).order_by(Alert.created_at.desc()).limit(200).all()
def _number(value):
    if value is None:return None
    try:return float(str(value).replace("dBm","").replace("dB","").strip())
    except:return None
