from mongoengine import *
from datetime import datetime

class User(Document):
    name = StringField(required=True)
    gender = StringField(required=True)
    provider = StringField(default="guest")
    country = StringField()
    created_at = DateTimeField(default=datetime.utcnow)

    meta = {"collection": "users"}
