from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv

load_dotenv()
# URL for your local MongoDB
MONGO_URL = os.getenv('MONGO_URL')
client = AsyncIOMotorClient(MONGO_URL)
db = client.expense_db

# Collections
expense_collection = db.get_collection("expenses")
logs_collection = db.get_collection("logs")