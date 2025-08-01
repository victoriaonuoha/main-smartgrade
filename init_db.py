from database.db import Base, engine
from users import models

# Create the tables in the database
print("Creating database tables...")
Base.metadata.create_all(bind=engine)
print("Tables created successfully.")
