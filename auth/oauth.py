from models.user import User
from auth.jwt import create_token

def oauth_login(email, name, provider):
    user = User.objects(email=email).first()
    if not user:
        user = User(
            email=email,
            name=name,
            provider=provider
        ).save()

    return create_token({
        "user_id": str(user.id),
        "provider": provider
    })
