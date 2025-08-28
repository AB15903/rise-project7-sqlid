-- database.sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL,
    password TEXT NOT NULL
);

-- Insert sample users
INSERT INTO users (username, password) VALUES ('admin', 'admin123');
INSERT INTO users (username, password) VALUES ('user', 'user123');

-- Stronger demo user (still plaintext here, but more realistic format)
INSERT INTO users (username, password) VALUES ('demo', 'welcome!123');