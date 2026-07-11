import json
import time

class ChatMessage:

    # this is the simple message format which commute across servers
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
    # pub sub  whenever a message is recieved it publishes them across servers 
    def publish_to_region(self, target_region, message_json):
        # this pushes to a  redis pub/sub
        pass
