"""Database models."""


class User:
    def __init__(self, id, name, email):
        self.id = id
        self.name = name
        self.email = email

    def save(self):
        # FIXME: this should use a transaction
        pass


def migrate_v1_to_v2(connection):
    """A long migration function that exceeds 50 body lines."""
    cursor = connection.cursor()
    cursor.execute("BEGIN")
    cursor.execute("ALTER TABLE users ADD COLUMN created_at TIMESTAMP")
    cursor.execute("ALTER TABLE users ADD COLUMN updated_at TIMESTAMP")
    cursor.execute("ALTER TABLE users ADD COLUMN deleted_at TIMESTAMP")
    cursor.execute("ALTER TABLE users ADD COLUMN status VARCHAR(32)")
    cursor.execute("UPDATE users SET created_at = NOW() WHERE created_at IS NULL")
    cursor.execute("UPDATE users SET updated_at = NOW() WHERE updated_at IS NULL")
    cursor.execute("UPDATE users SET status = 'active' WHERE status IS NULL")
    cursor.execute("CREATE INDEX idx_users_status ON users(status)")
    cursor.execute("CREATE INDEX idx_users_created_at ON users(created_at)")
    cursor.execute("CREATE INDEX idx_users_email ON users(email)")
    cursor.execute("ALTER TABLE posts ADD COLUMN created_at TIMESTAMP")
    cursor.execute("ALTER TABLE posts ADD COLUMN updated_at TIMESTAMP")
    cursor.execute("ALTER TABLE posts ADD COLUMN deleted_at TIMESTAMP")
    cursor.execute("ALTER TABLE posts ADD COLUMN status VARCHAR(32)")
    cursor.execute("UPDATE posts SET created_at = NOW() WHERE created_at IS NULL")
    cursor.execute("UPDATE posts SET updated_at = NOW() WHERE updated_at IS NULL")
    cursor.execute("UPDATE posts SET status = 'active' WHERE status IS NULL")
    cursor.execute("CREATE INDEX idx_posts_status ON posts(status)")
    cursor.execute("CREATE INDEX idx_posts_created_at ON posts(created_at)")
    cursor.execute("CREATE INDEX idx_posts_user_id ON posts(user_id)")
    cursor.execute("ALTER TABLE comments ADD COLUMN created_at TIMESTAMP")
    cursor.execute("ALTER TABLE comments ADD COLUMN updated_at TIMESTAMP")
    cursor.execute("ALTER TABLE comments ADD COLUMN deleted_at TIMESTAMP")
    cursor.execute("ALTER TABLE comments ADD COLUMN status VARCHAR(32)")
    cursor.execute("UPDATE comments SET created_at = NOW() WHERE created_at IS NULL")
    cursor.execute("UPDATE comments SET updated_at = NOW() WHERE updated_at IS NULL")
    cursor.execute("UPDATE comments SET status = 'active' WHERE status IS NULL")
    cursor.execute("CREATE INDEX idx_comments_status ON comments(status)")
    cursor.execute("CREATE INDEX idx_comments_created_at ON comments(created_at)")
    cursor.execute("CREATE INDEX idx_comments_post_id ON comments(post_id)")
    cursor.execute("CREATE TABLE schema_versions (version INT PRIMARY KEY)")
    cursor.execute("INSERT INTO schema_versions VALUES (2)")
    cursor.execute("CREATE TABLE audit_log (id SERIAL PRIMARY KEY, ts TIMESTAMP, event TEXT)")
    cursor.execute("CREATE INDEX idx_audit_log_ts ON audit_log(ts)")
    cursor.execute("CREATE TABLE sessions (id VARCHAR(64) PRIMARY KEY, user_id INT, expires_at TIMESTAMP)")
    cursor.execute("CREATE INDEX idx_sessions_user_id ON sessions(user_id)")
    cursor.execute("CREATE INDEX idx_sessions_expires_at ON sessions(expires_at)")
    cursor.execute("CREATE TABLE permissions (id SERIAL PRIMARY KEY, name VARCHAR(64))")
    cursor.execute("CREATE TABLE user_permissions (user_id INT, permission_id INT)")
    cursor.execute("CREATE INDEX idx_user_perms_user_id ON user_permissions(user_id)")
    cursor.execute("CREATE INDEX idx_user_perms_permission_id ON user_permissions(permission_id)")
    cursor.execute("INSERT INTO permissions (name) VALUES ('read')")
    cursor.execute("INSERT INTO permissions (name) VALUES ('write')")
    cursor.execute("INSERT INTO permissions (name) VALUES ('admin')")
    cursor.execute("CREATE TABLE roles (id SERIAL PRIMARY KEY, name VARCHAR(64))")
    cursor.execute("INSERT INTO roles (name) VALUES ('user')")
    cursor.execute("INSERT INTO roles (name) VALUES ('moderator')")
    cursor.execute("INSERT INTO roles (name) VALUES ('admin')")
    cursor.execute("COMMIT")
    connection.commit()
    return True
