# Core Components of the System

## Regional WebSocket Server Cluster

- We use a cluster of servers to scale horizontally without downtime.
- Stateless servers maintain active, persistent TCP connections with clients. They perform fast, local JWT signature verification to authenticate users.

### Global Traffic Routing (GeoDNS)

- Resolves DNS queries based on the user's geographic location, routing them to the closest regional cluster to ensure the lowest possible initial connection latency.

### Authentication Servers

- A separate HTTP backend that handles traditional user login. It validates credentials against the MySQL database and issues stateless JSON Web Tokens (JWTs) that clients use to connect to the WebSocket servers.

### Inter-Region Messaging Layer

- The real-time bridge between different geographical regions. If a sender in Mumbai messages a receiver in Europe, the Mumbai server publishes the message to this layer, which routes it to the appropriate regional servers.

### Presence Cache

- High-speed, in-memory Redis key-value store I will call it an active user directory.
- When a user connects, this cache records which region they are currently online in.

### Database 
A MySQL database for keeping user records and chat history. Each Region have its own replica which are constantly synced.