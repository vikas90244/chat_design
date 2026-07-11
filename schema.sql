
-- users table 

CREATE TABLE users(
    id INT PRIMARY KEY, 
    username VARCHAR(50) NOT NULL UNIQUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
);

-- messages table
CREATE TABLE messages(
    id INT PRIMARY KEY,
    sender_id INT NOT NULL,
    receiver_id INT NOT NULL,
    -- receiver_id should not be same as sender_id
    CHECK(sender_id <> receiver_id),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(sender_id) REFERENCES users(id),
    FOREIGN KEY(reciever_id) REFERENCES users(id),

);

-- Index for fast history retrival 
CREATE INDEX messages_receiver_index ON messages(reciever_id);