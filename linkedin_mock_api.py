
import uuid
from datetime import datetime, timedelta
from typing import Dict, Any, List

class LinkedInMockAPI:
    def __init__(self):
        self.posts = {}
        self.users = {"mock_linkedin_user": {"connections": 1000, "followers": 800}}
        self.authenticated = False

    def authenticate(self, client_id: str, client_secret: str) -> bool:
        # Simula autenticação
        if client_id == "mock_linkedin_client" and client_secret == "mock_linkedin_secret":
            self.authenticated = True
            return True
        self.authenticated = False
        return False

    def share_post(self, user_id: str, text: str, content_url: str = None) -> Dict[str, Any]:
        if not self.authenticated:
            raise Exception("Not authenticated with LinkedIn API")
        post_id = str(uuid.uuid4())
        post = {
            "id": post_id,
            "author": user_id,
            "text": text,
            "content_url": content_url,
            "created_at": datetime.now().isoformat(),
            "likes": 0,
            "comments": 0,
            "shares": 0
        }
        self.posts[post_id] = post
        return post

    def get_user_posts(self, user_id: str, count: int = 10) -> List[Dict[str, Any]]:
        if not self.authenticated:
            raise Exception("Not authenticated with LinkedIn API")
        user_posts = [p for p in self.posts.values() if p["author"] == user_id]
        return sorted(user_posts, key=lambda x: x["created_at"], reverse=True)[:count]

    def get_post_analytics(self, post_id: str) -> Dict[str, Any]:
        if not self.authenticated:
            raise Exception("Not authenticated with LinkedIn API")
        post = self.posts.get(post_id)
        if not post:
            raise Exception("Post not found")
        return {
            "likes_count": post["likes"],
            "comments_count": post["comments"],
            "shares_count": post["shares"],
            "views": post["likes"] * 5 # Mock views
        }

    def schedule_share(self, user_id: str, text: str, schedule_time: datetime, content_url: str = None) -> Dict[str, Any]:
        if not self.authenticated:
            raise Exception("Not authenticated with LinkedIn API")
        post_id = str(uuid.uuid4())
        post = {
            "id": post_id,
            "author": user_id,
            "text": text,
            "content_url": content_url,
            "created_at": datetime.now().isoformat(),
            "scheduled_at": schedule_time.isoformat(),
            "likes": 0,
            "comments": 0,
            "shares": 0
        }
        self.posts[post_id] = post
        return post

