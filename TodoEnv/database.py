from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Using SQLite for simplicity
#SQLALCHEMY_DATABASE_URL = "sqlite:///./todo.db"
# Using Windows Authentication (Trusted_Connection)
SQLALCHEMY_DATABASE_URL = (
    "mssql+pyodbc://@TEJA\\SQLEXPRESS/TodoDB?driver=ODBC+Driver+17+for+SQL+Server&trusted_connection=yes"
)


engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

Base = declarative_base()
