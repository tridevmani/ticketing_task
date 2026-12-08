from app.db.session import engine
from app.db.base import Base

from app.db.models import user

Base.metadata.create_all(bind=engine)

print("All database tables created successfully!")