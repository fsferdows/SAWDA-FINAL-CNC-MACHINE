from backend.database import engine, Base
import backend.models

Base.metadata.create_all(bind=engine)
print("Database initialized successfully.")
