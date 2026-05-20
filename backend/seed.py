from database import engine, SessionLocal
from models import Base, Customer

Base.metadata.create_all(bind=engine)

db = SessionLocal()

customers = [
    Customer(name="Ankita", gender="Female", location="Mumbai"),
    Customer(name="Rahul", gender="Male", location="Delhi"),
    Customer(name="Priya", gender="Female", location="Mumbai"),
    Customer(name="Amit", gender="Male", location="Kolkata"),
    Customer(name="Sneha", gender="Female", location="Bangalore")
]

db.add_all(customers)
db.commit()

print("Database seeded successfully!")