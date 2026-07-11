import json
import time
import bcrypt

class ChatMessage:

    # this is the simple message format which is transmitted across servers
    def __init__(self, message_id, sender_id, receiver_id, content):
        self.message_id = message_id
        self.sender_id = sender_id
        self.receiver_id = receiver_id
        self.content = content
        self.timestamp = time.time()

    def to_json(self):
        return json.dumps(self.__dict__)

# presence manager 
class PresenceManager:
    # We are mocking a Redis presence store as a simple python dictionary  
    def __init__(self):
        self.presence={}

    def mark_online(self, user_id, region_name):

        self.presence[user_id]=region_name
        return region_name
    def get_user_region(self, user_id):

        user_region=self.presence.get(user_id)
        return user_region

    def mark_offline(self, user_id):
        if self.presence.get(user_id):
            del self.presence[user_id]


# inter-region messaging layer
class MessagingLayer:
    # pub/sub: whenever a message is received it publishes them across servers 
    def publish_to_region(self, target_region, message_json):
        # this pushes to a  redis pub/sub
        pass

# regionalwebsocket 
class RegionalWebSocketServer:
    def __init__(self, region_name, presence_manager, messaging_layer):
        self.region_name = region_name
        self.presence_manager = presence_manager
        self.messaging_layer = messaging_layer
        self.active_connections = {} 

    def handle_connect(self, user_id, websocket):
        # keeps track of active connection using the dictionary 
        # saving active connections here 
        self.active_connections[user_id] = websocket
        self.presence_manager.mark_online(user_id, self.region_name)

    def handle_disconnect(self, user_id):
        if user_id in self.active_connections:
            # if active delete from the active_connections and remove presence
            del self.active_connections[user_id]
            self.presence_manager.mark_offline(user_id)

    def handle_incoming_message(self, message):
        # if region is same, our server itself can handle else it handsover message to 
        # the inter regional messaging layer 
        if message.receiver_id in self.active_connections:
            ws = self.active_connections[message.receiver_id]
            ws.send(message.to_json())
            return
        
        #before publishing we will save it in db 
        target_region = self.presence_manager.get_user_region(message.receiver_id)

        if target_region:
            self.messaging_layer.publish_to_region(target_region, message.to_json())


def encrypt(password):
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
def decrypt(hashed_password):
    return hashed_password
users={}
class User:
    def __init__(self):
        pass
    def register(self, user_id, user_name, email, password):
        users[user_id]=[user_id, user_name, email, encrypt(password) ]
        return users[user_id]
    def login(self, user_name, password):
        if user_name not in users:
            return "user not found"
        hashed_password= users[user_name][3]
        if bcrypt.checkpw(password.encode('utf-8'), hashed_password.encode('utf-8')):
            return "token: ewcxtyjkdjkgfjgkgjgkdgjkgdfg.gjfkgdfjgkdfgjdfgkfdgjfdg.fggkfjgkdfgjdf"