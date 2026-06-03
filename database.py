

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-9cc9423279704875b013c42f2a02f3ab-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3ODA0OTMyODYsInAiOnsicm9hIjp7Im5zIjpbIjAxOWU4ZGFiLTcyMDEtNzlkNC05MjQ1LWVkYjMzMTc4ZGFkNCJdfSwicnciOnsibnMiOlsiMDE5ZThkYWItNzIwMS03OWQ0LTkyNDUtZWRiMzMxNzhkYWQ0Il19fSwicmlkIjoiNWQwOTRhMzAtM2M5Mi00MjA0LTg5YmUtYjFkMDc2YmU3MWQ3In0.4WKuRYPSW13OMN-IjUn-hAOK1Whd9BbfXCwOoSh4HsnRjbhVEz3vpLPB8sMR-vnLV4CSH71MA0gc-UJnDz4kBQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

