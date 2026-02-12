# ORM Relationships

from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.orm import DeclarativeBase, sessionmaker, relationship

# Setup
engine = create_engine("sqlite:///library.db", echo=False)

class Base(DeclarativeBase):
  pass

# Author model
class Author(Base):
  __tablename__ = "authors"

  id = Column(Integer, primary_key=True)
  name = Column(String, nullable=False)
  books = relationship("Book", back_populates="author")

  def __repr__(self):
    return f"Author(id={self.id}, name='{self.name}')"

# Book model
class Book(Base):
  __tablename__ = "books"

  id = Column(Integer, primary_key=True)
  title = Column(String, nullable=False)
  year = Column(Integer)
  author_id = Column(Integer, ForeignKey("authors.id"))
  author = relationship("Author", back_populates="books")

  def __repr__(self):
    return f"Book(id={self.id}, title='{self.title}')"

# Create tables
Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()

# Seed authors with books
print("=== Seed Authors and Books ===")
tolkien = Author(name="J.R.R. Tolkien")
tolkien.books = [
  Book(title="The Hobbit", year=1937),
  Book(title="The Fellowship of the Ring", year=1954),
  Book(title="The Two Towers", year=1954),
  Book(title="The Return of the King", year=1955),
]

rowling = Author(name="J.K. Rowling")
rowling.books = [
  Book(title="Harry Potter and the Sorcerers Stone", year=1997),
  Book(title="Harry Potter and the Chamber of Secrets", year=1998),
]

session.add_all([tolkien, rowling])
session.commit()
print(f"Added {session.query(Author).count()} authors")
print(f"Added {session.query(Book).count()} books")

# Navigate relationship: author -> books
print("\n=== Author to Books ===")
for author in session.query(Author).all():
  print(f"  {author.name}:")
  for book in author.books:
    print(f"    - {book.title} ({book.year})")

# Navigate relationship: book -> author
print("\n=== Book to Author ===")
hobbit = session.query(Book).filter_by(title="The Hobbit").first()
print(f"  {hobbit.title} by {hobbit.author.name}")

# Filter books by year
print("\n=== Books After 1950 ===")
recent = session.query(Book).filter(
  Book.year > 1950
).order_by(Book.year).all()
for book in recent:
  print(f"  {book.title} ({book.year}) - {book.author.name}")

# Add a book via relationship
print("\n=== Add Book via Relationship ===")
tolkien.books.append(Book(title="The Silmarillion", year=1977))
session.commit()
print(f"  Tolkien now has {len(tolkien.books)} books")

# Count books per author
print("\n=== Books Per Author ===")
for author in session.query(Author).all():
  print(f"  {author.name}: {len(author.books)} books")

session.close()
print("\nSession closed.")
