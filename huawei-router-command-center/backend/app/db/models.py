from datetime import datetime
from sqlalchemy import String, Text, Boolean, ForeignKey, DateTime, BigInteger, Float, JSON, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import Base
class User(Base):
    __tablename__="users"
    id: Mapped[int]=mapped_column(primary_key=True)
    email: Mapped[str]=mapped_column(String(255), unique=True, index=True)
    password_hash: Mapped[str]=mapped_column(String(255))
    is_active: Mapped[bool]=mapped_column(Boolean, default=True)
    created_at: Mapped[datetime]=mapped_column(DateTime(timezone=True), server_default=func.now())
    profiles=relationship("RouterProfile", back_populates="user", cascade="all, delete-orphan")
class RouterProfile(Base):
    __tablename__="router_profiles"
    id: Mapped[int]=mapped_column(primary_key=True)
    user_id: Mapped[int]=mapped_column(ForeignKey("users.id", ondelete="CASCADE"), index=True)
    name: Mapped[str]=mapped_column(String(100))
    base_url: Mapped[str]=mapped_column(String(255))
    username: Mapped[str]=mapped_column(String(100))
    encrypted_password: Mapped[str]=mapped_column(Text)
    model_hint: Mapped[str|None]=mapped_column(String(100), nullable=True)
    verify_tls: Mapped[bool]=mapped_column(Boolean, default=False)
    is_default: Mapped[bool]=mapped_column(Boolean, default=False)
    created_at: Mapped[datetime]=mapped_column(DateTime(timezone=True), server_default=func.now())
    user=relationship("User", back_populates="profiles")
class Metric(Base):
    __tablename__="metrics"
    id: Mapped[int]=mapped_column(BigInteger, primary_key=True)
    router_profile_id: Mapped[int]=mapped_column(ForeignKey("router_profiles.id", ondelete="CASCADE"), index=True)
    recorded_at: Mapped[datetime]=mapped_column(DateTime(timezone=True), server_default=func.now(), index=True)
    download_bps: Mapped[int]=mapped_column(BigInteger, default=0)
    upload_bps: Mapped[int]=mapped_column(BigInteger, default=0)
    total_download_bytes: Mapped[int]=mapped_column(BigInteger, default=0)
    total_upload_bytes: Mapped[int]=mapped_column(BigInteger, default=0)
    rsrp: Mapped[float|None]=mapped_column(Float, nullable=True)
    rsrq: Mapped[float|None]=mapped_column(Float, nullable=True)
    sinr: Mapped[float|None]=mapped_column(Float, nullable=True)
    payload: Mapped[dict]=mapped_column(JSON, default=dict)
class Alert(Base):
    __tablename__="alerts"
    id: Mapped[int]=mapped_column(primary_key=True)
    router_profile_id: Mapped[int]=mapped_column(ForeignKey("router_profiles.id", ondelete="CASCADE"), index=True)
    kind: Mapped[str]=mapped_column(String(50))
    severity: Mapped[str]=mapped_column(String(20))
    message: Mapped[str]=mapped_column(Text)
    is_read: Mapped[bool]=mapped_column(Boolean, default=False)
    created_at: Mapped[datetime]=mapped_column(DateTime(timezone=True), server_default=func.now())
