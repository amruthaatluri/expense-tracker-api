from datetime import datetime, timedelta
from jose import JWTError, jwt

# Secret key to encode and decode JWT tokens
# In production, keep this secret & use env variables
SECRET_KEY = "f4bwuqwieqonduiqe8qyeoiqeiudg2ndjkwqdiqpuwheqbe1$$"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30  # token expiry time


def create_access_token(data: dict):
    to_encode = data.copy()
    
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})  # expiration timestamp
    
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


def verify_access_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload  # contains the data you encoded (e.g., user_id, email)
    except JWTError:
        return None
