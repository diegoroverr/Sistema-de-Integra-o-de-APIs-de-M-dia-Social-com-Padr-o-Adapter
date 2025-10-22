
import uuid
from datetime import datetime, timedelta
from typing import Dict, Any, List

class InstagramMockAPI:
    def __init__(self):
        self.posts = {}
        self.users = {"mock_insta_user": {"followers": 500, "following": 100}}
        self.authenticated = False

    def authenticate(self, access_token: str) -> bool:
        # Simula autenticação
        if access_token == "mock_instagram_token":
            self.authenticated = True
            return True
        self.authenticated = False
        return False

    def upload_media(self, user_id: str, caption: str, media_url: str) -> Dict[str, Any]:
        if not self.authenticated:
            raise Exception("Not authenticated with Instagram API")
        media_id = str(uuid.uuid4())
        post = {
            "id": media_id,
            "user_id": user_id,
            "caption": caption,
            "media_url": media_url,
            "timestamp": datetime.now().isoformat(),
            "likes": 0,
            "comments": 0
        }
        self.posts[media_id] = post
        return post

    def get_user_media(self, user_id: str, limit: int = 10) -> List[Dict[str, Any]]:
        if not self.authenticated:
            raise Exception("Not authenticated with Instagram API")
        user_posts = [p for p in self.posts.values() if p["user_id"] == user_id]
        return sorted(user_posts, key=lambda x: x["timestamp"], reverse=True)[:limit]

    def get_media_insights(self, media_id: str) -> Dict[str, Any]:
        if not self.authenticated:
            raise Exception("Not authenticated with Instagram API")
        post = self.posts.get(media_id)
        if not post:
            raise Exception("Media not found")
        return {
            "likes_count": post["likes"],
            "comments_count": post["comments"],
            "reach": post["likes"] * 2 # Mock reach
        }

    def schedule_media_upload(self, user_id: str, caption: str, media_url: str, schedule_time: datetime) -> Dict[str, Any]:
        if not self.authenticated:
            raise Exception("Not authenticated with Instagram API")
        media_id = str(uuid.uuid4())
        post = {
            "id": media_id,
            "user_id": user_id,
            "caption": caption,
            "media_url": media_url,
            "timestamp": datetime.now().isoformat(),
            "scheduled_at": schedule_time.isoformat(),
            "likes": 0,
            "comments": 0
        }
        self.posts[media_id] = post
        return post

