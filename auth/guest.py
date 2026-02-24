from models.user import User
from auth.jwt import create_token
from utils.geoip import get_country

def guest_login(name, gender, ip):
    user = User(
        name=name,
        gender=gender,
        country=get_country(ip)
    ).save()

    return create_token({
        "user_id": str(user.id),
        "provider": "guest"
    })
