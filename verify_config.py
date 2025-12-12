import os
import smtplib
import sys
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

def verify_smtp():
    print("Verifying SMTP configuration...")
    smtp_server = os.getenv("SMTP_SERVER")
    smtp_port = os.getenv("SMTP_PORT")
    smtp_username = os.getenv("SMTP_USERNAME")
    smtp_password = os.getenv("SMTP_PASSWORD")

    if not all([smtp_server, smtp_port, smtp_username, smtp_password]):
        print("❌ Missing SMTP environment variables.")
        return False

    try:
        server = smtplib.SMTP(smtp_server, int(smtp_port))
        server.starttls()
        server.login(smtp_username, smtp_password)
        server.quit()
        print("✅ SMTP connection successful.")
        return True
    except Exception as e:
        print(f"❌ SMTP connection failed: {e}")
        return False

def verify_database():
    print("\nVerifying Database configuration...")
    database_url = os.getenv("DATABASE_URL")

    if not database_url:
        print("❌ Missing DATABASE_URL environment variable.")
        return False

    try:
        engine = create_engine(database_url)
        with engine.connect() as connection:
            result = connection.execute(text("SELECT 1"))
            print("✅ Database connection successful.")
        return True
    except Exception as e:
        print(f"❌ Database connection failed: {e}")
        return False

if __name__ == "__main__":
    load_dotenv()
    
    smtp_ok = verify_smtp()
    db_ok = verify_database()

    if smtp_ok and db_ok:
        print("\n✅ All configurations verified successfully!")
        sys.exit(0)
    else:
        print("\n❌ Configuration verification failed.")
        sys.exit(1)
