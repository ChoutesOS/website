ALTER TABLE users ADD COLUMN bio TEXT;
ALTER TABLE users ADD COLUMN gender TEXT;
CREATE TABLE IF NOT EXISTS reports (id INTEGER PRIMARY KEY, comment_id INTEGER NOT NULL, reporter_id INTEGER, reason TEXT NOT NULL, note TEXT, at INTEGER NOT NULL, status TEXT NOT NULL DEFAULT 'open', UNIQUE (comment_id, reporter_id));
CREATE INDEX IF NOT EXISTS reports_status ON reports (status, at);
