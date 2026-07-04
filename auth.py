from datetime import datetime, timedelta
from jose import jwt
from passlib.context import CryptContext
from dotenv import load_dotenv


load_dotenv

SECRET_KEY = os.getenv("your_secret_key_here")    
ALGORITHM = os.getenv("HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES",30))

# -----------------------------
# Password Hashing Configuration
# -----------------------------
pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

# -----------------------------
# JWT Configuration
# -----------------------------
  # Change this in production
SECRET_KEY = "your_secret_key_here"    
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30


# ---------------------------------------------------
# Function: Hash Password
# ---------------------------------------------------
def hash_password(password: str):
    return pwd_context.hash(password)


# ---------------------------------------------------
# Function: Verify Password
# ---------------------------------------------------
def verify_password(plain_password: str, hashed_password: str):
    return pwd_context.verify(plain_password, hashed_password)


# ---------------------------------------------------
# Function: Create JWT Access Token
# ---------------------------------------------------
def create_access_token(data: dict):
    to_encode = data.copy()

    expire = datetime.utcnow() + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    to_encode.update({"exp": expire})

    encoded_jwt = jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return encoded_jwt