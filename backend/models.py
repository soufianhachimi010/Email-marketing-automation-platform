from pydantic import BaseModel, EmailStr, Field
from typing import List, Optional, Literal
from uuid import UUID, uuid4
from datetime import datetime

# ==================
# Base & Common Models
# ==================

class Subscriber(BaseModel):
    email: EmailStr
    subscribed_at: datetime = Field(default_factory=datetime.utcnow)

class Analytics(BaseModel):
    total_recipients: int = 0
    opens: int = 0
    clicks: int = 0

# ==================
# User Models
# ==================

class UserBase(BaseModel):
    email: EmailStr

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: UUID = Field(default_factory=uuid4)
    created_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        orm_mode = True

# ==================
# EmailList Models
# ==================

class EmailListBase(BaseModel):
    name: str

class EmailListCreate(EmailListBase):
    pass

class EmailList(EmailListBase):
    id: UUID = Field(default_factory=uuid4)
    user_id: UUID
    subscribers: List[Subscriber] = []
    created_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        orm_mode = True

# ==================
# Campaign Models
# ==================

CampaignStatus = Literal["draft", "scheduled", "sending", "sent", "failed"]

class CampaignBase(BaseModel):
    subject: str
    body_content: str

class CampaignCreate(CampaignBase):
    list_id: UUID

class CampaignUpdate(BaseModel):
    subject: Optional[str] = None
    body_content: Optional[str] = None
    list_id: Optional[UUID] = None
    status: Optional[CampaignStatus] = None

class Campaign(CampaignBase):
    id: UUID = Field(default_factory=uuid4)
    user_id: UUID
    list_id: UUID
    status: CampaignStatus = "draft"
    created_at: datetime = Field(default_factory=datetime.utcnow)
    scheduled_at: Optional[datetime] = None
    sent_at: Optional[datetime] = None
    analytics: Analytics = Field(default_factory=Analytics)

    class Config:
        orm_mode = True
