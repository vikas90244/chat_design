# Chat system Design 
A Regionally Distributed WebSocket communication System
### Problem Statement: 
Design a system with two regionally distributed WebSocket servers that allows clients to connect to the nearest region and communicate seamlessly with clients connected to another region.
## Functional requirements
- Clients should be able to connect to the closest region
- Clients should be able to send messages to other connected client.
- Clients should be able to receive message from other clients.
- should maintain information about which region a user is connected to 

## Non-Functional Requirements
- low latency (< 100 ms)
- Horizontal scaling of socket servers within each region.
- Basic Rate limiting to protect against abuse 
- Authentication during Web socket connection establishment.
- handle sudden traffic spikes.

## High Level Design
system consist of two geographically distributed WebSocket clusters each deployed in separate region.

Clients connects to the nearest region using the geo-based routing , which minimizes connection latency. 

Each server can scale horizontally by add more WebSocket servers behind a load balancer.System is loosely coupled as a WebSocket server is stateless. our storage space is separate. Pub/Sub mechanism is separated. 

if clients are connected on same region message is delivered directly. Otherwise, the message is forwarded through inter-region messaging layer. 

The following diagram illustrates the major components and the flow of client connections and messages.




![Design Image](hld.png)

link - https://app.eraser.io/workspace/3SvOt5cSQI2zYwGfc1SP?origin=share