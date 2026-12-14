
from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional

import models
import auth
from database import engine, get_db

# Create database tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Level 4 User Authentication App")

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")


# Registration request model
class UserCreate(BaseModel):
    username: str
    email: str
    password: str


# User data request model
class UserDataCreate(BaseModel):
    title: str
    content: Optional[str] = None


# Get current logged-in user
def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):
    from jose import JWTError, jwt

    try:
        payload = jwt.decode(
            token,
            auth.SECRET_KEY,
            algorithms=[auth.ALGORITHM]
        )
        username = payload.get("sub")

        if username is None:
            raise HTTPException(status_code=401, detail="Invalid token")

    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")

    user = db.query(models.User).filter(
        models.User.username == username
    ).first()

    if user is None:
        raise HTTPException(status_code=401, detail="User not found")

    return user


# Home route
@app.get("/")
def home():
    return {"message": "Level 4 Authentication App is running!"}


# User registration
@app.post("/register")
def register(user: UserCreate, db: Session = Depends(get_db)):

    existing_user = db.query(models.User).filter(
        (models.User.username == user.username) |
        (models.User.email == user.email)
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Username or email already registered"
        )

    new_user = models.User(
        username=user.username,
        email=user.email,
        hashed_password=auth.hash_password(user.password)
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        "message": "User registered successfully",
        "username": new_user.username
    }


# User login
@app.post("/login")
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):

    user = db.query(models.User).filter(
        models.User.username == form_data.username
    ).first()

    if not user or not auth.verify_password(
        form_data.password,
        user.hashed_password
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    token = auth.create_access_token(
        {"sub": user.username}
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }


# Get logged-in user's data
@app.get("/my-data")
def get_my_data(
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    data = db.query(models.UserData).filter(
        models.UserData.user_id == current_user.id
    ).all()

    return data


# Add data for logged-in user
@app.post("/my-data")
def add_my_data(
    item: UserDataCreate,
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    new_data = models.UserData(
        title=item.title,
        content=item.content,
        user_id=current_user.id
    )

    db.add(new_data)
    db.commit()
    db.refresh(new_data)

    return {
        "message": "Data added successfully",
        "data": new_data
    }
