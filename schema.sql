
-- users table 

CREATE TABLE users(
    id INT AUTO_INCREMENT,
    username VARCHAR(50) NOT NULL UNIQUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY(id)
);

-- messages table
CREATE TABLE messages(
    id INT AUTO_INCREMENT,
    -- both sender_id and receiver_id are foreign key and can not be a null value 
    sender_id INT NOT NULL,
    receiver_id INT NOT NULL,
    -- receiver_id should not be same as sender_id
    CHECK(sender_id <> receiver_id),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY(id),
    FOREIGN KEY(sender_id) REFERENCES users(id),
    FOREIGN KEY(receiver_id) REFERENCES users(id)
);

-- Index for fast history retrieval
CREATE INDEX messages_receiver_index ON messages(receiver_id);