import os


def get_config():
    # Use SQLite for local development (easier setup)
    db_path = os.path.join(os.path.dirname(__file__), '..', 'alumni_local.db')
    
    return {
        "SQLALCHEMY_DATABASE_URI": f"sqlite:///{db_path}",
        "SQLALCHEMY_TRACK_MODIFICATIONS": False,
        "SECRET_KEY": os.getenv("SECRET_KEY", "dev-secret"),
        "JWT_SECRET_KEY": os.getenv("JWT_SECRET_KEY", "jwt-secret"),
        # Bootstrap admin credential (single admin account)
        "ADMIN_EMAIL": os.getenv("ADMIN_EMAIL", "admin@alumni.local"),
        "ADMIN_PASSWORD": os.getenv("ADMIN_PASSWORD", "ChangeMe123!"),
    }


