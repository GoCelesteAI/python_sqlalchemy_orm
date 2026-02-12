# Project Tracker

from sqlalchemy import (
  create_engine, Column, Integer, String,
  Boolean, ForeignKey, func
)
from sqlalchemy.orm import DeclarativeBase, sessionmaker, relationship

# Setup
engine = create_engine("sqlite:///tracker.db", echo=False)

class Base(DeclarativeBase):
  pass

# Project model
class Project(Base):
  __tablename__ = "projects"

  id = Column(Integer, primary_key=True)
  name = Column(String, nullable=False)
  client = Column(String, nullable=False)
  tasks = relationship("Task", back_populates="project")

  def __repr__(self):
    return f"Project(id={self.id}, name='{self.name}')"

# Task model
class Task(Base):
  __tablename__ = "tasks"

  id = Column(Integer, primary_key=True)
  title = Column(String, nullable=False)
  done = Column(Boolean, default=False)
  project_id = Column(Integer, ForeignKey("projects.id"))
  project = relationship("Project", back_populates="tasks")

  def __repr__(self):
    return f"Task(id={self.id}, title='{self.title}', done={self.done})"

Session = sessionmaker(bind=engine)

def setup():
  Base.metadata.create_all(engine)
  session = Session()
  # Seed projects and tasks
  web = Project(name="Website Redesign", client="Acme Corp")
  web.tasks = [
    Task(title="Design mockups"),
    Task(title="Build frontend"),
    Task(title="Write tests"),
    Task(title="Deploy to staging"),
  ]
  api = Project(name="API Migration", client="Globex Inc")
  api.tasks = [
    Task(title="Plan endpoints"),
    Task(title="Write migrations"),
    Task(title="Update docs"),
  ]
  session.add_all([web, api])
  session.commit()
  session.close()
  print("Setup complete.")

def add_task(project_name, task_title):
  session = Session()
  project = session.query(Project).filter_by(name=project_name).first()
  if project:
    task = Task(title=task_title, project_id=project.id)
    session.add(task)
    session.commit()
    print(f"  Added task: {task_title}")
  session.close()

def complete_task(task_id):
  session = Session()
  task = session.get(Task, task_id)
  if task:
    task.done = True
    session.commit()
    print(f"  Completed: {task.title}")
  session.close()

def get_project_stats():
  session = Session()
  stats = session.query(
    Project.name,
    func.count(Task.id).label("total"),
    func.sum(Task.done.cast(Integer)).label("done"),
  ).join(Task).group_by(Project.name).all()
  session.close()
  return stats

if __name__ == "__main__":
  import os
  if os.path.exists("tracker.db"):
    os.remove("tracker.db")

  setup()

  # Show all projects and tasks
  print("\n=== All Projects ===")
  session = Session()
  for project in session.query(Project).all():
    print(f"  {project.name} ({project.client}):")
    for task in project.tasks:
      status = "done" if task.done else "todo"
      print(f"    [{status}] {task.title}")
  session.close()

  # Complete some tasks
  print("\n=== Complete Tasks ===")
  complete_task(1)
  complete_task(2)
  complete_task(5)

  # Add a new task
  print("\n=== Add New Task ===")
  add_task("Website Redesign", "Set up monitoring")

  # Show updated status
  print("\n=== Updated Projects ===")
  session = Session()
  for project in session.query(Project).all():
    print(f"  {project.name}:")
    for task in project.tasks:
      mark = "x" if task.done else " "
      print(f"    [{mark}] {task.title}")
  session.close()

  # Project stats
  print("\n=== Project Stats ===")
  for name, total, done in get_project_stats():
    pct = int((done / total) * 100) if total > 0 else 0
    print(f"  {name}: {done}/{total} tasks done ({pct}%)")

  print("\nDone.")
