"""Sample data for the app."""

USERS = [
    {"id": 1, "name": "Alice"},
    {"id": 2, "name": "Bob"},
    {"id": 7, "name": "Cara"},
    {"id": 99, "name": "Dee"},
]

# Generate posts: user 7 has 42 posts, others have small counts
POSTS = []
_post_id = 0


def _add_posts(user_id, count):
    global _post_id
    for i in range(count):
        _post_id += 1
        POSTS.append({
            "id": _post_id,
            "user_id": user_id,
            "title": f"Post {i + 1} by user {user_id}",
            "body": f"Body of post {i + 1}",
        })


_add_posts(1, 3)
_add_posts(2, 5)
_add_posts(7, 42)
_add_posts(99, 0)
