
from sqlalchemy import text

from app.db.session import engine

try:
    with engine.connect() as session:

        result = session.execute(
            text("SELECT 1")
        )

        print("Database connection successful!")
        print("Test result:", result.scalar())

except Exception as e:

    print("Database connection failed!")
    print("Error:", e)

finally:
    engine.dispose()
