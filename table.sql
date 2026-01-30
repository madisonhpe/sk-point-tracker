CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL,
    role TEXT NOT NULL CHECK (role IN ('admin', 'member'))
);

CREATE TABLE member_points(
	id INTEGER PRIMARY KEY AUTOINCREMENT,
	username TEXT NOT NULL,
	total_points INTEGER NOT NULL DEFAULT 0,
	checked TEXT,
	FOREIGN KEY (username) REFERENCES users(username)
);

CREATE TABLE point_cat(
	id INTEGER PRIMARY KEY AUTOINCREMENT,
	username TEXT NOT NULL,
	category TEXT NOT NULL,
	FOREIGN KEY (username) REFERENCES users(username)
);

CREATE TABLE category_name(
	id INTEGER PRIMARY KEY AUTOINCREMENT,
	category TEXT NOT NULL
);
	

