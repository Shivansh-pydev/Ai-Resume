import os
import secrets

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or secrets.token_hex(32)

    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

    # SQL Server Configuration (Windows Authentication)
    SQL_SERVER = os.environ.get('SQL_SERVER') or r'localhost\SQLEXPRESS'
    SQL_DATABASE = os.environ.get('SQL_DATABASE') or 'resume_screening'

    SQLALCHEMY_DATABASE_URI = (
        f"mssql+pyodbc://@{SQL_SERVER}/{SQL_DATABASE}"
        f"?driver=ODBC+Driver+17+for+SQL+Server"
        f"&trusted_connection=yes"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    UPLOAD_FOLDER = os.path.join(BASE_DIR, 'uploads')
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024
    ALLOWED_EXTENSIONS = {'pdf', 'docx', 'doc'}
