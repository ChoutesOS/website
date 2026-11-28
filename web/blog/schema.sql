CREATE TABLE IF NOT EXISTS posts (id INTEGER PRIMARY KEY, slug TEXT UNIQUE NOT NULL, title_en TEXT NOT NULL, title_ms TEXT, summary_en TEXT, summary_ms TEXT,
  body_en TEXT NOT NULL, body_ms TEXT, format TEXT NOT NULL DEFAULT 'md', cover TEXT, published INTEGER NOT NULL DEFAULT 1, created_at INTEGER NOT NULL, updated_at INTEGER NOT NULL);
CREATE INDEX IF NOT EXISTS posts_date ON posts (published, created_at);
CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT UNIQUE NOT NULL, token_hash TEXT NOT NULL, display_name TEXT, avatar TEXT NOT NULL DEFAULT 'stand-violet',
  created_at INTEGER NOT NULL, blocked_until INTEGER NOT NULL DEFAULT 0, strikes INTEGER NOT NULL DEFAULT 0, last_strike INTEGER NOT NULL DEFAULT 0,
  last_comment INTEGER NOT NULL DEFAULT 0, fails INTEGER NOT NULL DEFAULT 0, last_fail INTEGER NOT NULL DEFAULT 0);
CREATE TABLE IF NOT EXISTS sessions (hash TEXT PRIMARY KEY, user_id INTEGER NOT NULL, expires INTEGER NOT NULL);
CREATE INDEX IF NOT EXISTS sessions_user ON sessions (user_id);
CREATE TABLE IF NOT EXISTS comments (id INTEGER PRIMARY KEY, post_id INTEGER NOT NULL, user_id INTEGER NOT NULL, body TEXT NOT NULL, created_at INTEGER NOT NULL, deleted INTEGER NOT NULL DEFAULT 0);
CREATE INDEX IF NOT EXISTS comments_post ON comments (post_id, deleted, created_at);
CREATE TABLE IF NOT EXISTS reactions (kind TEXT NOT NULL, target_id INTEGER NOT NULL, user_id INTEGER NOT NULL, value INTEGER NOT NULL, PRIMARY KEY (kind, target_id, user_id));
