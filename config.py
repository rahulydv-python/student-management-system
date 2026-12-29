class Config:
    SECRET_KEY = 'student-management-secret-key'

    SQLALCHEMY_DATABASE_URI = 'sqlite:///students.db'

    SQLALCHEMY_TRACK_MODIFICATIONS = False