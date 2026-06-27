
print("AUTH FILE VERSION 999 LOADED")
from fastapi import APIRouter
from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.database.database import SessionLocal
from app.models.user import User

from app.core.jwt_handler import (
    create_access_token
)

from app.core.security import (
    hash_password,
    verify_password
)

from app.schemas.auth import (
    UserRegister,
    UserLogin
)

router = APIRouter()


@router.post("/register")
def register(user: UserRegister):
    print("LOGIN ROUTE VERSION 999")       
    db: Session = SessionLocal()

    existing_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if existing_user:

        db.close()

        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )

    new_user = User(
        name=user.name,
        email=user.email,
        password=hash_password(
            user.password
        )
    )

    db.add(new_user)
    db.commit()

    db.close()

    return {
        "message": "User registered successfully"
    }


@router.post("/login")
def login(user: UserLogin):

    db: Session = SessionLocal()

    db_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if not db_user:

        db.close()

        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )

    valid = verify_password(
        user.password,
        db_user.password
    )

    if not valid:

        db.close()

        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )

    token = create_access_token(
        {
            "user_id": db_user.id,
            "email": db_user.email
        }
    )

    print("JWT TOKEN:", token)

    db.close()

    return {
        "TEST": "AVANTHIKA",
        "token": token
    }