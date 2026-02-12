# ORM Basics

from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# Create engine
print("=== Create Engine ===")
engine = create_engine("sqlite:///contacts.db", echo=False)
print("Engine connected to contacts.db")

# Define base class
class Base(DeclarativeBase):
  pass

# Define Contact model
class Contact(Base):
  __tablename__ = "contacts"

  id = Column(Integer, primary_key=True)
  name = Column(String, nullable=False)
  email = Column(String, nullable=False)
  phone = Column(String)

  def __repr__(self):
    return f"Contact(id={self.id}, name='{self.name}')"

# Create tables
Base.metadata.create_all(engine)
print("Created contacts table")

# Create session
Session = sessionmaker(bind=engine)
session = Session()

# Add single contact
print("\n=== Add Single Contact ===")
alice = Contact(name="Alice Smith", email="alice@acme.com", phone="555-0101")
session.add(alice)
session.commit()
print(f"Added: {alice}")

# Add multiple contacts
print("\n=== Add Multiple Contacts ===")
session.add_all([
  Contact(name="Bob Jones", email="bob@globex.com", phone="555-0102"),
  Contact(name="Charlie Brown", email="charlie@initech.com", phone="555-0103"),
  Contact(name="Diana Prince", email="diana@hooli.com"),
])
session.commit()
print(f"Total contacts: {session.query(Contact).count()}")

# Query all
print("\n=== Query All ===")
for c in session.query(Contact).all():
  print(f"  {c.id}: {c.name} | {c.email} | {c.phone}")

# Filter by name
print("\n=== Filter by Name ===")
alice = session.query(Contact).filter_by(name="Alice Smith").first()
print(f"  Found: {alice.name} ({alice.email})")

# Update a contact
print("\n=== Update Contact ===")
alice.phone = "555-9999"
session.commit()
print(f"  Updated Alice phone: {alice.phone}")

# Delete a contact
print("\n=== Delete Contact ===")
diana = session.query(Contact).filter_by(name="Diana Prince").first()
session.delete(diana)
session.commit()
print(f"  Deleted Diana. Remaining: {session.query(Contact).count()}")

session.close()
print("\nSession closed.")
