import jwt
from datetime import datetime, timedelta

SECRET = "dsdsaddadsdadasdsadasigdiasudgaddwd9w8265w217we783ee3ees"

def create_token(data: dict, days=7):
    payload = {
        **data,
        "exp": datetime.utcnow() + timedelta(days=days)
    }
    return jwt.encode(payload, SECRET, algorithm="HS256")
