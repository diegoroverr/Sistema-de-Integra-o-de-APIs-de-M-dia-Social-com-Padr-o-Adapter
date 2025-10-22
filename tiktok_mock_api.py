
import uuid
from datetime import datetime, timedelta
from typing import Dict, Any, List

class TikTokMockAPI:
    def __init__(self):
        self.videos = {}
        self.users = {"mock_tiktok_user": {"followers": 10000, "likes": 50000}}
        self.authenticated = False

    def authenticate(self, api_key: str, secret_key: str) -> bool:
        # Simula autenticação
        if api_key == "mock_tiktok_key" and secret_key == "mock_tiktok_secret":
            self.authenticated = True
            return True
        self.authenticated = False
        return False

    def upload_video(self, user_id: str, title: str, video_url: str, description: str = None) -> Dict[str, Any]:
        if not self.authenticated:
            raise Exception("Not authenticated with TikTok API")
        video_id = str(uuid.uuid4())
        video = {
            "id": video_id,
            "author_id": user_id,
            "title": title,
            "description": description,
            "video_url": video_url,
            "created_time": datetime.now().isoformat(),
            "likes_count": 0,
            "comments_count": 0,
            "shares_count": 0,
            "views_count": 0
        }
        self.videos[video_id] = video
        return video

    def get_user_videos(self, user_id: str, count: int = 10) -> List[Dict[str, Any]]:
        if not self.authenticated:
            raise Exception("Not authenticated with TikTok API")
        user_videos = [v for v in self.videos.values() if v["author_id"] == user_id]
        return sorted(user_videos, key=lambda x: x["created_time"], reverse=True)[:count]

    def get_video_insights(self, video_id: str) -> Dict[str, Any]:
        if not self.authenticated:
            raise Exception("Not authenticated with TikTok API")
        video = self.videos.get(video_id)
        if not video:
            raise Exception("Video not found")
        return {
            "likes": video["likes_count"],
            "comments": video["comments_count"],
            "shares": video["shares_count"],
            "views": video["views_count"]
        }

    def schedule_video_upload(self, user_id: str, title: str, video_url: str, schedule_time: datetime, description: str = None) -> Dict[str, Any]:
        if not self.authenticated:
            raise Exception("Not authenticated with TikTok API")
        video_id = str(uuid.uuid4())
        video = {
            "id": video_id,
            "author_id": user_id,
            "title": title,
            "description": description,
            "video_url": video_url,
            "created_time": datetime.now().isoformat(),
            "scheduled_time": schedule_time.isoformat(),
            "likes_count": 0,
            "comments_count": 0,
            "shares_count": 0,
            "views_count": 0
        }
        self.videos[video_id] = video
        return video

