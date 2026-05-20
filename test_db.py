from sqlalchemy import create_engine
from config import DATABASE_URL

engine = create_engine(DATABASE_URL)

connection = engine.connect()

print("Connected successfully!")

connection.close()