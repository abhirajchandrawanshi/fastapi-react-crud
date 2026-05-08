from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

 # DATABASE_URL = "postgresql://postgres:Abhiraj%40302006@localhost:5432/testdb"
DATABASE_URL = "sqlite:///./test.db"
# for deployement on render we using SQLite database as render does not support PostgreSQL in free plan

# engine = create_engine(DATABASE_URL)
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()