-- Database of blog.choutes.com (Cloudflare D1, choutes-blog).
-- The posts.
CREATE TABLE IF NOT EXISTS posts (id INTEGER PRIMARY KEY, slug TEXT UNIQUE NOT NULL, title_en TEXT NOT NULL, title_ms TEXT,
  summary_en TEXT, summary_ms TEXT, body_en TEXT NOT NULL, body_ms TEXT, format TEXT NOT NULL DEFAULT 'md', cover TEXT,
  published INTEGER NOT NULL DEFAULT 1, created_at INTEGER NOT NULL, updated_at INTEGER NOT NULL);
CREATE INDEX IF NOT EXISTS posts_date ON posts (published, created_at);
-- Likes (1) and dislikes (-1): kind is 'post'; anon and ip_hash are keyed hashes, never the cookie or the address itself.
CREATE TABLE IF NOT EXISTS anon_reactions (kind TEXT NOT NULL, target_id INTEGER NOT NULL, anon TEXT NOT NULL, value INTEGER NOT NULL,
  at INTEGER NOT NULL, ip_hash TEXT, PRIMARY KEY (kind, target_id, anon));
CREATE INDEX IF NOT EXISTS anon_reactions_target ON anon_reactions (kind, target_id);
CREATE INDEX IF NOT EXISTS anon_reactions_ip ON anon_reactions (kind, target_id, ip_hash);
