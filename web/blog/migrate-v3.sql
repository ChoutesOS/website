CREATE TABLE IF NOT EXISTS anon_reactions (kind TEXT NOT NULL, target_id INTEGER NOT NULL, anon TEXT NOT NULL, value INTEGER NOT NULL, at INTEGER NOT NULL, PRIMARY KEY (kind, target_id, anon));
CREATE INDEX IF NOT EXISTS anon_reactions_target ON anon_reactions (kind, target_id);
