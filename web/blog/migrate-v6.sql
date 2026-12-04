-- 2026-12: e-mail (optional), IP address and country of accounts, unique avatar colours, replies, country and
-- language of comments, admin replies, the limits of sign-ups per connection, translations.
ALTER TABLE users ADD COLUMN email TEXT;
CREATE UNIQUE INDEX IF NOT EXISTS users_email ON users (email) WHERE email IS NOT NULL;
ALTER TABLE users ADD COLUMN ip TEXT;
ALTER TABLE users ADD COLUMN country TEXT;
ALTER TABLE users ADD COLUMN reg_ip TEXT;
ALTER TABLE users ADD COLUMN reg_country TEXT;
ALTER TABLE users ADD COLUMN hue INTEGER;
ALTER TABLE comments ADD COLUMN parent_id INTEGER NOT NULL DEFAULT 0;
ALTER TABLE comments ADD COLUMN country TEXT;
ALTER TABLE comments ADD COLUMN lang TEXT;
ALTER TABLE comments ADD COLUMN is_admin INTEGER NOT NULL DEFAULT 0;
CREATE INDEX IF NOT EXISTS comments_parent ON comments (parent_id);
ALTER TABLE anon_reactions ADD COLUMN ip_hash TEXT;
CREATE INDEX IF NOT EXISTS anon_reactions_ip ON anon_reactions (kind, target_id, ip_hash);
CREATE TABLE IF NOT EXISTS signups (ip_hash TEXT NOT NULL, kind TEXT NOT NULL, at INTEGER NOT NULL);
CREATE INDEX IF NOT EXISTS signups_ip ON signups (ip_hash, at);
CREATE TABLE IF NOT EXISTS translations (comment_id INTEGER NOT NULL, lang TEXT NOT NULL, body TEXT NOT NULL, at INTEGER NOT NULL, PRIMARY KEY (comment_id, lang));
