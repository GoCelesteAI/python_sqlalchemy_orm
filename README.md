# Python SQLAlchemy ORM

Source code for **Python Tutorial for Beginners #36 - SQLAlchemy ORM**.

## Files

| File | Description |
|------|-------------|
| `orm_basics.py` | Engine, models, sessions, and full CRUD operations |
| `orm_relationships.py` | ForeignKey and one-to-many relationships between Author and Book |
| `project_tracker.py` | Project tracker with functions, aggregates, and reports |

## Setup

```bash
pip install sqlalchemy
```

## Running

```bash
python3 orm_basics.py
python3 orm_relationships.py
python3 project_tracker.py
```

Each script creates its own SQLite database file and prints results to the console.

## Topics Covered

- `create_engine` and `DeclarativeBase`
- `Column`, `Integer`, `String`, `Boolean`
- `sessionmaker`, `session.add()`, `session.commit()`
- `session.query()`, `filter_by()`, `filter()`, `first()`, `all()`
- `ForeignKey` and `relationship` with `back_populates`
- `session.get()` for primary key lookups
- `func.count()`, `func.sum()`, `.join()`, `.group_by()`
