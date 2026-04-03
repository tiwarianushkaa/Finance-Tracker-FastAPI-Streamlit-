from jose import JWTError, jwt
from datetime import datetime, timedelta

SECRET_KEY = "mysecretkey"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60


def create_access_token(data: dict):
    to_encode = data.copy()

    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

    to_encode.update({
        "exp": expire,
        "iat": datetime.utcnow()
    })

    token = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

    print("CREATED TOKEN:", token)  # debug

    return token


def verify_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        print("DECODED PAYLOAD:", payload)  # debug
        return payload

    except JWTError as e:
        print("JWT ERROR:", str(e))  # 🔥 THIS WILL SHOW REAL ISSUE
        return None