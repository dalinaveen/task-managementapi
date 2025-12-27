from sqlalchemy import create_engine,text

from db_config import DB_USER,DB_PASSWORD,DB_HOST,DB_PORT,DB_NAME

engine = create_engine(
    f'mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}'
)

with engine.connect() as conn:

    conn.execute(text(f'CREATE DATABASE IF NOT EXISTS {DB_NAME}'))
    conn.commit()