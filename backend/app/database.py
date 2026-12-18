
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.config import DATABASE_URL, READ_DATABASE_URL

# Create database engine
engine = create_engine(
    DATABASE_URL,
    echo=True
)

# Create a reusable session factory
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    expire_on_commit=False
)

# Provide a database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

#ReadOnly Engine
readonly_engine = create_engine(
    READ_DATABASE_URL,
    echo=True,
    pool_pre_ping=True
)

#ReadOnly Session
readOnly_session=sessionmaker(
    bind=readonly_engine,
    autoflush=False,
    expire_on_commit=False
)

#ReadOnly DB Session
def get_readdb():
    db= readOnly_session()
    try:
        yield db
    finally:
        db.close()