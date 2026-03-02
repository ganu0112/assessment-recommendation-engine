import json
from datetime import datetime
from sqlalchemy import (
    create_engine, Table, Column,
    Integer, String, Text, MetaData, DateTime
)

# Create SQLite DB (file will be auto-created)
engine = create_engine("sqlite:///recommendations.db", echo=False)

metadata = MetaData()

recommendation_logs = Table(
    "recommendation_logs",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("job_description", Text),
    Column("skills", Text),
    Column("experience", String),
    Column("recommendations", Text),
    Column("created_at", DateTime, default=datetime.utcnow)
)

# Create table if not exists
metadata.create_all(engine)


def log_to_db(job_description, skills, experience, recommendations):
    """
    Store recommendation request & response
    """
    with engine.begin() as connection:
        connection.execute(
            recommendation_logs.insert().values(
                job_description=job_description,
                skills=", ".join(skills),
                experience=experience,
                recommendations=json.dumps(recommendations),
                created_at=datetime.utcnow()
            )
        )