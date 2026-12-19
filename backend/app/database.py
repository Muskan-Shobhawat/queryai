
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.config import READ_DATABASE_URL

#ReadOnly Engine
readonly_engine = create_engine(
    READ_DATABASE_URL,
    echo=False,
    pool_pre_ping=True,
    pool_recycle=300
)

#ReadOnly Session
# readOnly_session=sessionmaker(
#     bind=readonly_engine,
#     autoflush=False,
#     expire_on_commit=False
# )

#ReadOnly DB Session
# def get_readdb():
#     db= readOnly_session()
#     try:
#         yield db
#     finally:
#         db.close()