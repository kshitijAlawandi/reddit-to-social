from app.services.reddit_service import reddit_service
from app.services.ai_service import ai_service
from app.services.linkedin_service import linkedin_service
from app.services.email_service import email_service
from app.database import SessionLocal
from app.models import Subreddit, ScannedPost, GeneratedContent, Publication, Subscriber
from datetime import datetime

def run_workflow():
    db = SessionLocal()
    try:
        # 1. Get active subreddits
        subreddits = db.query(Subreddit).filter(Subreddit.is_active == True).all()
        if not subreddits:
            print("No active subreddits found.")
            return

        import time
        for sub in subreddits:
            time.sleep(10) # Avoid rate limits
            print(f"Scanning r/{sub.name}...")
            # 2. Fetch posts
            posts = reddit_service.get_top_posts(sub.name, limit=5)
            
            new_posts = []
            for post_data in posts:
                # Check if already scanned
                exists = db.query(ScannedPost).filter(ScannedPost.reddit_id == post_data['reddit_id']).first()
                if not exists:
                    new_post = ScannedPost(
                        reddit_id=post_data['reddit_id'],
                        title=post_data['title'],
                        url=post_data['url'],
                        content=post_data['content'],
                        subreddit_id=sub.id
                    )
                    db.add(new_post)
                    db.commit() # Commit to get ID
                    db.refresh(new_post)
                    new_posts.append(post_data)
                else:
                    print(f"Skipping {post_data['reddit_id']} (already scanned)")

            if not new_posts:
                print("No new posts to process.")
                continue

            # 3. Generate Content
            print(f"Generating content for {len(new_posts)} new posts...")
            linkedin_text, newsletter_text = ai_service.generate_content(new_posts)

            if linkedin_text and newsletter_text:
                # Save generated content (associating with the first post for simplicity, or create a batch object)
                # For this MVP, we'll just link it to the first post of the batch to track it
                first_post_db = db.query(ScannedPost).filter(ScannedPost.reddit_id == new_posts[0]['reddit_id']).first()
                
                gen_content = GeneratedContent(
                    post_id=first_post_db.id,
                    linkedin_summary=linkedin_text,
                    newsletter_content=newsletter_text
                )
                db.add(gen_content)
                db.commit()
                db.refresh(gen_content)

                # 4. Publish to LinkedIn
                print("Posting to LinkedIn...")
                success_li = linkedin_service.post_content(linkedin_text)
                pub_li = Publication(
                    content_id=gen_content.id,
                    platform="linkedin",
                    status="sent" if success_li else "failed",
                    sent_at=datetime.utcnow() if success_li else None
                )
                db.add(pub_li)

                # 5. Send Newsletter
                print("Sending Newsletter...")
                subscribers = db.query(Subscriber).filter(Subscriber.is_active == True).all()
                subscriber_emails = [s.email for s in subscribers]
                
                if subscriber_emails:
                    count = email_service.send_newsletter(
                        subscriber_emails, 
                        f"Reddit Trends: r/{sub.name}", 
                        newsletter_text
                    )
                    pub_email = Publication(
                        content_id=gen_content.id,
                        platform="email",
                        status="sent" if count > 0 else "failed",
                        sent_at=datetime.utcnow() if count > 0 else None,
                        recipient_count=count
                    )
                    db.add(pub_email)
                else:
                    print("No subscribers found.")

                db.commit()
            else:
                print("Failed to generate content.")

    except Exception as e:
        print(f"Workflow error: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    # For testing manually
    run_workflow()
