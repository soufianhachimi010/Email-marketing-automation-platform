import json
from pathlib import Path
import uuid
from datetime import datetime

# Define the path to the database file relative to this script
DB_FILE = Path(__file__).parent / "database.json"

class CustomJSONEncoder(json.JSONEncoder):
    """
    Custom JSON encoder to handle UUID and datetime objects, which are not
    natively supported by the standard json library.
    """
    def default(self, obj):
        if isinstance(obj, uuid.UUID):
            return str(obj)
        if isinstance(obj, datetime):
            return obj.isoformat()
        return super().default(obj)

def load_database() -> dict:
    """
    Reads the JSON database file and returns its contents.
    If the file doesn't exist, it initializes it with an empty structure.
    """
    if not DB_FILE.exists():
        # Initialize with empty structure if file is missing
        initial_data = {"users": [], "email_lists": [], "campaigns": []}
        save_database(initial_data)
        return initial_data

    with open(DB_FILE, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            # If file is empty or corrupted, return the initial structure
            return {"users": [], "email_lists": [], "campaigns": []}

def save_database(data: dict):
    """
    Saves the given data dictionary to the JSON database file, using the
    custom encoder to handle special types.
    """
    with open(DB_FILE, "w") as f:
        json.dump(data, f, indent=2, cls=CustomJSONEncoder)

# Example of how you might add more specific helpers in the future
# def get_all_items(model_name: str) -> list:
#     """Retrieves all items for a given model type (e.g., 'campaigns')."""
#     db = load_database()
#     return db.get(model_name, [])

# def add_item(model_name: str, item: dict):
#     """Adds a new item to the database."""
#     db = load_database()
#     if model_name not in db:
#         db[model_name] = []
#     db[model_name].append(item)
#     save_database(db)
