from sqlalchemy import create_engine
from sqlalchamey.orm import sessionmaker
from sqlalchamey.orm import Session
from app.core.config imp

# 1️ Create engine
engine=create_engine(
    DATABASE_URL, 
    pool_pre_ping=True,  # checks connection before using
)

# 2️ Create session factory

SessionLocal=sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine

)

# 3️ Dependency for FastAPI

def get_db()->Session:
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

