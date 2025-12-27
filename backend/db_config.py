from urllib.parse import quote_plus

DB_USER = "root"
DB_PASSWORD = quote_plus("Naveen@1234")
DB_HOST = "localhost"
DB_PORT = 3306
DB_NAME = "task_db"

DATABASE_URL = (
    f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

# db_config.py


# JWT authentication settings
SECRET_KEY = "Nav123"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30
