

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-30a9a242c1ea4137988e178cddd2a7ce-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzYzNDE1NTAsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ5NjM0LWUzMDEtNzllNi1iYzUyLTRmNGU4YjQ4ZGI5MCJdfSwicnciOnsibnMiOlsiMDE5ZDk2MzQtZTMwMS03OWU2LWJjNTItNGY0ZThiNDhkYjkwIl19fSwicmlkIjoiNmRlNWQ0ODYtNjczOS00NGExLWFkOGYtOTQzY2JjMzIzNjAzIn0.7wkVUTuC-XQ-5_5t-ZGlaH3yub6eNCHyA002EzL2Sg22PrPbYpFmdJEO8Qo8QPcjv_SvWiXeId89xbVbR3w7Dw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

