from sqlalchemy import text
from modules.scraper import scrape_example
from modules.db import get_connection

property_data = scrape_example()

connection = get_connection()

query = text("""
INSERT INTO properties (title, price, location, link)
VALUES (:title, :price, :location, :link)
ON CONFLICT (link) DO NOTHING
""")

connection.execute(
    query,
    {
        "title": property_data["title"],
        "price": property_data["price"],
        "location": property_data["location"],
        "link": property_data["link"]
    }
)

connection.commit()

print("Property inserted successfully!")

connection.close()