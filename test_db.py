from sqlalchemy import create_engine

DATABASE_URL = "postgresql://awisdomg:Luffy56@localhost/realestate"

engine = create_engine(DATABASE_URL)

connection = engine.connect()

print("Connected successfully!")

connection.close()