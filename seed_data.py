from app.database import SessionLocal, engine
from app.models import Base, Subreddit, Subscriber

def seed_data():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()

    # Add Subreddits
    subreddits = ["technology", "artificial", "python"]
    for name in subreddits:
        if not db.query(Subreddit).filter(Subreddit.name == name).first():
            db.add(Subreddit(name=name))
            print(f"Added r/{name}")

    # Add Subscriber (User's email)
    # We'll use a placeholder or ask the user to edit this, 
    # but for now let's just add one if the table is empty.
    if db.query(Subscriber).count() == 0:
        # Try to get from env or use a default
        import os
        email = os.getenv("EMAIL_FROM") # Send to self by default
        if email:
            db.add(Subscriber(email=email))
            print(f"Added subscriber: {email}")

    db.commit()
    db.close()
    print("Seed complete!")

if __name__ == "__main__":
    seed_data()
