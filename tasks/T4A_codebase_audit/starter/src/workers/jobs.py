import time


def send_email(to, subject, body):
    # TODO: switch from SMTP to the new transactional email provider
    time.sleep(0.01)
    return True


def process_image(path):
    """Process an image file."""
    # FIXME: this leaks memory when called in a loop
    return True


def run_nightly_aggregation(connection):
    cursor = connection.cursor()
    # FIXME: this whole function should be a stored procedure
    cursor.execute("SELECT COUNT(*) FROM users")
    user_count = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM posts")
    post_count = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM comments")
    comment_count = cursor.fetchone()[0]
    cursor.execute("INSERT INTO daily_stats (date, users, posts, comments) VALUES (CURRENT_DATE, %s, %s, %s)",
                   (user_count, post_count, comment_count))
    connection.commit()
    return {"users": user_count, "posts": post_count, "comments": comment_count}
