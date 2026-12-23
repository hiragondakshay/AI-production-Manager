from sqlalchemy import inspect
from database import engine

columns = inspect(engine).get_columns("users")

print("\nCurrent users table columns:")
for column in columns:
    print(column["name"], column["type"])