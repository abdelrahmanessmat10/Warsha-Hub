from datetime import datetime
from typing import List, Optional, Dict
from enum import Enum
import re
import math
from . import db_manager  # Import db_manager here


class Category(Enum):
    FASHION = "Fashion"
    SPORTS = "Sports"
    FILMS = "Films"
    TECHNOLOGY = "Technology"
    MUSIC = "Music"
    ART = "Art"
    READING = "Reading"
    TRAVEL = "Travel"
    COOKING = "Cooking"
    GAMING = "Gaming"
    PHOTOGRAPHY = "Photography"
    FITNESS = "Fitness"


class POST:
    """
    POST class for social media posts
    Manages post content, reactions, categories, and scoring
    """

    def __init__(self, user_id: int = 0, content: str = ""):
        self.timestamp = datetime.now()
        self.user_id = user_id
        self.post_id = 0
        self.score = 0
        self.content = content
        self.categories: List[Category] = []
        self.like_count = 0
        self.dislike_count = 0
        self.comment_count = 0

    @staticmethod
    def get_by_id(post_id: int) -> Optional[Dict]:
        """Fetch a post dictionary by ID via db_manager"""
        return db_manager.read_post(post_id)

    # ===== Setters =====
    def set_user_id(self, user_id: int) -> None:
        self.user_id = user_id

    def set_post_id(self, post_id: int) -> None:
        self.post_id = post_id

    def set_score(self, score: int) -> None:
        self.score = score

    def set_content(self, content: str) -> None:
        self.content = content

    def set_timestamp(self, timestamp: datetime) -> None:
        self.timestamp = timestamp

    def set_like_count(self, like_count: int) -> None:
        self.like_count = like_count

    def set_dislike_count(self, dislike_count: int) -> None:
        self.dislike_count = dislike_count

    def set_comment_count(self, comment_count: int) -> None:
        self.comment_count = comment_count

    def set_categories(self, categories: List[Category]) -> None:
        self.categories = categories

    # ===== Getters =====
    def get_user_id(self) -> int:
        return self.user_id

    def get_post_id(self) -> int:
        return self.post_id

    def get_score(self) -> int:
        return self.score

    def get_content(self) -> str:
        return self.content

    def get_categories(self) -> List[Category]:
        return self.categories

    def get_like_count(self) -> int:
        return self.like_count

    def get_dislike_count(self) -> int:
        return self.dislike_count

    def get_comment_count(self) -> int:
        return self.comment_count

    def get_timestamp(self) -> datetime:
        return self.timestamp

    # ===== Classification =====
    def classify(self) -> None:
        """
        Automatically classify the post into categories based on keywords,
        using regex to catch variations and word boundaries.
        """
        # Lowercase and remove punctuation for consistency
        text = re.sub(r'[^\w\s]', '', self.content.lower())

        # Define regex patterns for each category
        patterns = {
            Category.TECHNOLOGY: [r'\bai\b', r'\bcomputer\b', r'\bsoftware\b', r'\bapp\b', r'\btech\b'],
            Category.SPORTS: [r'\bfootball\b', r'\bexercise\b', r'\bmatch\b', r'\bgoal\b', r'\bgym\b'],
            Category.MUSIC: [r'\bmusic\b', r'\bsong\b', r'\bband\b', r'\bconcert\b', r'\balbum\b'],
            Category.ART: [r'\bart\b', r'\bpainting\b', r'\bsculpture\b', r'\bdrawing\b', r'\bexhibition\b'],
            Category.READING: [r'\bbook\b', r'\breading\b', r'\bnovel\b', r'\bliterature\b', r'\bauthor\b'],
            Category.TRAVEL: [r'\btravel\b', r'\btrip\b', r'\bvacation\b', r'\btour\b', r'\bdestination\b'],
            Category.COOKING: [r'\bcooking\b', r'\brecipe\b', r'\bkitchen\b', r'\bbaking\b', r'\bdish\b'],
            Category.GAMING: [r'\bgame\b', r'\bgamer\b', r'\bconsole\b', r'\bpc game\b', r'\besports\b'],
            Category.PHOTOGRAPHY: [r'\bphoto\b', r'\bphotography\b', r'\bcamera\b', r'\bsnapshot\b', r'\bportrait\b'],
            Category.FITNESS: [r'\bfitness\b', r'\bworkout\b', r'\btraining\b', r'\bexercise\b', r'\bhealth\b'],
            Category.FASHION: [r'\bfashion\b', r'\bstyle\b', r'\bclothes\b', r'\boutfit\b'],
            Category.FILMS: [r'\bmovie\b', r'\bmovies\b', r'\bfilm\b', r'\bcinema\b', r'\bactor\b', r'\bstar\b']
        }

        # Scoring
        THRESHOLD = 2
        scores = {category: 0 for category in Category}

        for category, regex_list in patterns.items():
            for pattern in regex_list:
                matches = re.findall(pattern, text)
                scores[category] += len(matches)  # count matches

        # Assign categories passing threshold
        self.categories = [category for category, score in scores.items() if score >= THRESHOLD]

    # ===== Reactions (In-Memory updates) =====
    def add_like(self, user_id: int) -> None:
        self.like_count += 1
        self.score += 1

    def add_dislike(self, user_id: int) -> None:
        self.dislike_count += 1
        self.score -= 1

    def add_comment(self, user_id: int, comment: str) -> None:
        self.comment_count += 1

    # ===== Scoring =====
    def update_score(self) -> int:
        popularity_score = (self.like_count * 5) + (self.comment_count * 10) - (self.dislike_count * 5)
        now = datetime.now()
        duration = (now - self.timestamp).total_seconds() / 3600
        time_score = 1000 / math.pow(duration + 1, 2)
        self.score = int(time_score + popularity_score)
        return self.score

    # ===== Utility Methods =====
    def to_dict(self) -> dict:
        return {
            'post_id': self.post_id,
            'user_id': self.user_id,
            'content': self.content,
            'timestamp': self.timestamp,
            'categories': [cat.value for cat in self.categories],
            'like_count': self.like_count,
            'dislike_count': self.dislike_count,
            'comment_count': self.comment_count,
            'score': self.score
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'POST':
        post = cls(user_id=data.get('user_id', 0), content=data.get('content', ''))
        post.set_post_id(data.get('post_id', 0))
        post.set_score(data.get('score', 0))

        if 'timestamp' in data and data['timestamp']:
            if isinstance(data['timestamp'], datetime):
                post.set_timestamp(data['timestamp'])
            elif isinstance(data['timestamp'], str):
                try:
                    post.set_timestamp(datetime.strptime(data['timestamp'], "%Y-%m-%d %H:%M:%S"))
                except ValueError:
                    pass

        if 'categories' in data:
            categories = []
            for cat_str in data['categories']:
                try:
                    if isinstance(cat_str, str):
                        categories.append(Category(cat_str))
                    elif isinstance(cat_str, Category):
                        categories.append(cat_str)
                except ValueError:
                    pass
            post.set_categories(categories)

        post.set_like_count(data.get('like_count', 0))
        post.set_dislike_count(data.get('dislike_count', 0))
        post.set_comment_count(data.get('comment_count', 0))
        return post

    def __str__(self) -> str:
        return f"POST(id={self.post_id}, user={self.user_id}, content='{self.content[:50]}...', score={self.score})"

    def __repr__(self) -> str:
        return f"POST(post_id={self.post_id}, user_id={self.user_id}, score={self.score})"