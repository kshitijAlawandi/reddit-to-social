from app.database import SessionLocal
from app.models import ScannedPost, GeneratedContent, Publication
from sqlalchemy import text

def clear_scanned_posts():
    db = SessionLocal()
    try:
        # Delete dependent records first
        db.query(Publication).delete()
        db.query(GeneratedContent).delete()
        db.query(ScannedPost).delete()
        db.commit()
        print("Cleared scanned posts and related content.")
    except Exception as e:
        print(f"Error clearing data: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    clear_scanned_posts()
