

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-129ee2545f814f6d90b1bda3b337769a-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzc1NTI0NzIsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRkZTYyLTJmMDEtN2U5YS05MmYxLWY3YTg4NDA4ZWVlZCJdfSwicnciOnsibnMiOlsiMDE5ZGRlNjItMmYwMS03ZTlhLTkyZjEtZjdhODg0MDhlZWVkIl19fSwicmlkIjoiNWQ3M2U1NTYtYzZmNi00NWU3LWIxZGEtMzJkY2UyYmUxOGIyIn0.hpcmLSQADZybpJjjGw9xqdwKwBvmfanOKacy1E2jfqS4nanxSDGVCPkzUXvLt_Y5pL9BmMtfCgT5IwILvSPpBg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

