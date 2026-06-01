import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

products = [
    ("Shoes", "Fashion", 1200, "Comfortable shoes"),
    ("Watch", "Fashion", 1500, "Stylish watch"),
    ("Phone", "Electronics", 15000, "Smartphone")
]

cursor.executemany(
    "INSERT INTO products(name, category, price, description) VALUES(?,?,?,?)",
    products
)

conn.commit()
conn.close()

print("Products inserted")