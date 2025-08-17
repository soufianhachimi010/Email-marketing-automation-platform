import os
import uuid
from fastapi import FastAPI, HTTPException, status
from typing import List
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Import our own modules
from . import models
from . import database

# --- FastAPI App Initialization ---
app = FastAPI(
    title="Email Marketing Automation API",
    description="API for managing email lists, campaigns, and analytics.",
    version="0.1.0",
)

# --- Authentication Outline ---
# In a production application, JWT (JSON Web Token) based authentication would be implemented.
# Here is a high-level outline of the required steps:
#
# 1. Add Dependencies:
#    - `python-jose[cryptography]` for creating and decoding JWTs.
#    - `passlib[bcrypt]` for securely hashing and verifying passwords.
#    - These would be added to `requirements.txt`.
#
# 2. User Registration & Login:
#    - A `/api/users` endpoint would be created to register new users, hashing their password with passlib.
#    - An `/api/token` endpoint would accept a username/password. On successful validation, it would
#      create and return a JWT containing the user's ID (`sub` claim) and an expiration time (`exp`).
#
# 3. Token Verification Dependency:
#    - A FastAPI dependency, e.g., `get_current_user(token: str = Depends(oauth2_scheme))`, would be created.
#    - This function would:
#      a. Decode the JWT from the 'Authorization: Bearer <token>' header.
#      b. Handle errors for invalid, expired, or missing tokens (raising HTTPException).
#      c. Extract the user ID from the token's payload.
#      d. Fetch the user from the database and return the user object.
#
# 4. Protecting Endpoints:
#    - Endpoints requiring authentication would include this dependency in their signature:
#      `def create_email_list(list_data: models.EmailListCreate, current_user: models.User = Depends(get_current_user)):`
#    - The `DUMMY_USER_ID` would be replaced with `current_user.id`.
#
# For now, we'll continue using a hardcoded placeholder UUID for development purposes.
DUMMY_USER_ID = uuid.UUID("a1b2c3d4-e5f6-7890-1234-567890abcdef")

# --- Helper Functions ---
def find_item_by_id(item_id: uuid.UUID, item_list: List[dict]):
    """Finds an item in a list by its 'id' field."""
    return next((item for item in item_list if item["id"] == str(item_id)), None)

# --- API Endpoints ---

@app.get("/")
def read_root():
    return {"message": "Welcome to the Email Marketing Automation API"}

# =================================
# Email List Endpoints
# =================================

@app.post("/api/lists", response_model=models.EmailList, status_code=status.HTTP_201_CREATED)
def create_email_list(list_data: models.EmailListCreate):
    """Create a new email list."""
    db = database.load_database()

    new_list = models.EmailList(
        user_id=DUMMY_USER_ID,
        **list_data.dict()
    )

    db["email_lists"].append(new_list.dict())
    database.save_database(db)
    return new_list

@app.get("/api/lists", response_model=List[models.EmailList])
def get_all_email_lists():
    """Retrieve all email lists."""
    db = database.load_database()
    return db["email_lists"]

@app.get("/api/lists/{list_id}", response_model=models.EmailList)
def get_email_list(list_id: uuid.UUID):
    """Retrieve a specific email list by its ID."""
    db = database.load_database()
    email_list = find_item_by_id(list_id, db["email_lists"])
    if not email_list:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Email list not found")
    return email_list

@app.put("/api/lists/{list_id}", response_model=models.EmailList)
def update_email_list(list_id: uuid.UUID, list_data: models.EmailListCreate):
    """Update an email list's details."""
    db = database.load_database()
    email_list = find_item_by_id(list_id, db["email_lists"])
    if not email_list:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Email list not found")

    email_list['name'] = list_data.name
    database.save_database(db)
    return email_list

@app.delete("/api/lists/{list_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_email_list(list_id: uuid.UUID):
    """Delete an email list."""
    db = database.load_database()
    email_list = find_item_by_id(list_id, db["email_lists"])
    if not email_list:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Email list not found")

    db["email_lists"] = [lst for lst in db["email_lists"] if lst["id"] != str(list_id)]
    database.save_database(db)
    return

# =================================
# Campaign Endpoints
# =================================

@app.post("/api/campaigns", response_model=models.Campaign, status_code=status.HTTP_201_CREATED)
def create_campaign(campaign_data: models.CampaignCreate):
    """Create a new campaign."""
    db = database.load_database()

    # Ensure the associated email list exists
    if not find_item_by_id(campaign_data.list_id, db["email_lists"]):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Email list not found")

    new_campaign = models.Campaign(
        user_id=DUMMY_USER_ID,
        **campaign_data.dict()
    )

    db["campaigns"].append(new_campaign.dict())
    database.save_database(db)
    return new_campaign

@app.get("/api/campaigns", response_model=List[models.Campaign])
def get_all_campaigns():
    """Retrieve all campaigns."""
    db = database.load_database()
    return db["campaigns"]

@app.get("/api/campaigns/{campaign_id}", response_model=models.Campaign)
def get_campaign(campaign_id: uuid.UUID):
    """Retrieve a specific campaign by its ID."""
    db = database.load_database()
    campaign = find_item_by_id(campaign_id, db["campaigns"])
    if not campaign:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Campaign not found")
    return campaign

@app.put("/api/campaigns/{campaign_id}", response_model=models.Campaign)
def update_campaign(campaign_id: uuid.UUID, campaign_data: models.CampaignUpdate):
    """Update a campaign's details."""
    db = database.load_database()
    campaign = find_item_by_id(campaign_id, db["campaigns"])
    if not campaign:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Campaign not found")

    update_data = campaign_data.dict(exclude_unset=True)
    for key, value in update_data.items():
        campaign[key] = value

    database.save_database(db)
    return campaign

@app.delete("/api/campaigns/{campaign_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_campaign(campaign_id: uuid.UUID):
    """Delete a campaign."""
    db = database.load_database()
    campaign = find_item_by_id(campaign_id, db["campaigns"])
    if not campaign:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Campaign not found")

    db["campaigns"] = [cmp for cmp in db["campaigns"] if cmp["id"] != str(campaign_id)]
    database.save_database(db)
    return

# =================================
# Analytics Endpoint
# =================================

@app.get("/api/analytics/{campaign_id}", response_model=models.Analytics)
def get_campaign_analytics(campaign_id: uuid.UUID):
    """Retrieve performance metrics for a specific campaign."""
    db = database.load_database()
    campaign = find_item_by_id(campaign_id, db["campaigns"])
    if not campaign:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Campaign not found")
    return campaign.get("analytics", {})

# --- Placeholder for Email Sending Service ---
# This section outlines where the email sending logic would go.

EMAIL_SERVICE_API_KEY = os.getenv("EMAIL_SERVICE_API_KEY", "your_default_api_key_here")

def send_campaign_email(email: str, subject: str, content: str):
    """
    A placeholder function to simulate sending an email.
    In a real application, this would integrate with a service like Mailgun or SendGrid.
    """
    print(f"--- SIMULATING EMAIL SEND ---")
    print(f"TO: {email}")
    print(f"SUBJECT: {subject}")
    print(f"API KEY USED: {EMAIL_SERVICE_API_KEY[:4]}... (truncated)")
    print(f"--- END SIMULATION ---")
    # Here you would make the actual API call to the email service.
    return True

# Example of an endpoint that could trigger sending a campaign
@app.post("/api/campaigns/{campaign_id}/send", status_code=status.HTTP_202_ACCEPTED)
def send_campaign(campaign_id: uuid.UUID):
    db = database.load_database()
    campaign = find_item_by_id(campaign_id, db["campaigns"])
    if not campaign:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Campaign not found")

    email_list = find_item_by_id(uuid.UUID(campaign['list_id']), db["email_lists"])
    if not email_list:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Associated email list not found")

    # This is a simulation. In a real app, this would be a background task.
    for subscriber in email_list.get("subscribers", []):
        send_campaign_email(
            email=subscriber["email"],
            subject=campaign["subject"],
            content=campaign["body_content"]
        )

    # Update campaign status
    campaign['status'] = 'sent'
    campaign['sent_at'] = models.datetime.utcnow().isoformat()
    database.save_database(db)

    return {"message": "Campaign sending process initiated."}
