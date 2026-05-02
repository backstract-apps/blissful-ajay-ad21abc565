

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-8a199a7fa57f414991973dac8371bc0f-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzc2OTI0MzQsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRlNmI5LWI5MDEtN2IyMS1iNzZmLTgxNzY1ZGNmYTkyZCJdfSwicnciOnsibnMiOlsiMDE5ZGU2YjktYjkwMS03YjIxLWI3NmYtODE3NjVkY2ZhOTJkIl19fSwicmlkIjoiMjEyZDUzNDUtMDhiYS00MjM0LTg3MGUtNzFhN2Y0MmM2N2NhIn0.Z7uVOd-PtqdThXbJkiNLiPXVWEQQYkZjYIqSkO12wYPyi8ad3TmqUP8tcx9E9PLv70iy_xec2_lpCazbXsX2CQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

