
import uuid
from datetime import datetime, timedelta
from typing import Dict, Any, List

class TwitterMockAPI:
    def __init__(self):
        self.posts = {}
        self.users = {"mock_user": {"followers": 100, "following": 50}}
        self.authenticated = False

    def authenticate(self, api_key: str, api_secret: str) -> bool:
        # Simula autenticação
        if api_key == "mock_twitter_key" and api_secret == "mock_twitter_secret":
            self.authenticated = True
            return True
        self.authenticated = False
        return False

    def post_tweet(self, user_id: str, text: str, media_url: str = None) -> Dict[str, Any]:
        if not self.authenticated:
            raise Exception("Not authenticated with Twitter API")
        tweet_id = str(uuid.uuid4())
        tweet = {
            "id": tweet_id,
            "user_id": user_id,
            "text": text,
            "media_url": media_url,
            "created_at": datetime.now().isoformat(),
            "likes": 0,
            "retweets": 0,
            "comments": 0
        }
        self.posts[tweet_id] = tweet
        return tweet

    def get_user_timeline(self, user_id: str, count: int = 10) -> List[Dict[str, Any]]:
        if not self.authenticated:
            raise Exception("Not authenticated with Twitter API")
        user_posts = [p for p in self.posts.values() if p["user_id"] == user_id]
        return sorted(user_posts, key=lambda x: x["created_at"], reverse=True)[:count]

    def get_tweet_metrics(self, tweet_id: str) -> Dict[str, Any]:
        if not self.authenticated:
            raise Exception("Not authenticated with Twitter API")
        tweet = self.posts.get(tweet_id)
        if not tweet:
            raise Exception("Tweet not found")
        return {
            "likes": tweet["likes"],
            "retweets": tweet["retweets"],
            "comments": tweet["comments"]
        }

    def schedule_tweet(self, user_id: str, text: str, schedule_time: datetime, media_url: str = None) -> Dict[str, Any]:
        if not self.authenticated:
            raise Exception("Not authenticated with Twitter API")
        # In a real scenario, this would involve a scheduling service.
        # For mock, we just create it with a future scheduled_at field.
        tweet_id = str(uuid.uuid4())
        tweet = {
            "id": tweet_id,
            "user_id": user_id,
            "text": text,
            "media_url": media_url,
            "created_at": datetime.now().isoformat(),
            "scheduled_at": schedule_time.isoformat(),
            "likes": 0,
            "retweets": 0,
            "comments": 0
        }
        self.posts[tweet_id] = tweet
        return tweet


