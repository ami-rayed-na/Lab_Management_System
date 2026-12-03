
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from pwdlib import PasswordHash

import models
import schemas

from database import engine, get_db


# ==========================================
# INITIALIZATION
# ==========================================

app = FastAPI(
    title="Lab Management System API",
    description="Backend API for IICT Lab Management System",
    version="1.0.0"
)

# Create database tables if they do not exist
models.Base.metadata.create_all(bind=engine)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Restrict to frontend origin in production
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Password hashing
password_hash = PasswordHash.recommended()


# ==========================================
# HOME ROUTE
# ==========================================

@app.get("/")
def home():
    return {
        "message": "Lab Management API is running",
        "status": "success"
    }


# ==========================================
# USER REGISTRATION
# ==========================================

@app.post("/signup", response_model=schemas.UserResponse)
def signup(
    user: schemas.UserCreate,
    db: Session = Depends(get_db)
):

    # Check if email already exists
    existing_user = db.query(models.User).filter(
        models.User.email == user.email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=409,
            detail="Email already registered"
        )

    # Public registration cannot create admin accounts
    if user.role == "admin":
        raise HTTPException(
            status_code=403,
            detail="Admin accounts require authorized creation"
        )

    # Determine account approval status
    if user.role == "student":
        status = "approved"
    else:
        status = "pending"

    # Hash password
    hashed_password = password_hash.hash(user.password)

    # Create user
    new_user = models.User(
        full_name=user.full_name,
        email=user.email,
        password_hash=hashed_password,
        role=user.role,
        account_status=status
    )

    db.add(new_user)

    try:
        db.commit()
        db.refresh(new_user)

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="Email already registered"
        )

    return new_user


# ==========================================
# ADMIN: CREATE ADMIN ACCOUNT
# ==========================================

@app.post("/admin/create-admin")
def create_admin(
    user: schemas.UserCreate,
    db: Session = Depends(get_db)
):

    # IMPORTANT:
    # This endpoint must be protected by admin authentication
    # before using it in production.

    existing_user = db.query(models.User).filter(
        models.User.email == user.email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=409,
            detail="Email already exists"
        )

    new_admin = models.User(
        full_name=user.full_name,
        email=user.email,
        password_hash=password_hash.hash(user.password),
        role="admin",
        account_status="approved"
    )

    db.add(new_admin)

    try:
        db.commit()
        db.refresh(new_admin)

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="Email already exists"
        )

    return {
        "message": "Admin account created successfully",
        "id": new_admin.id,
        "name": new_admin.full_name,
        "email": new_admin.email,
        "role": new_admin.role
    }


# ==========================================
# ADMIN: APPROVE USER ACCOUNT
# ==========================================

@app.put("/admin/approve-user/{user_id}")
def approve_user(
    user_id: int,
    db: Session = Depends(get_db)
):

    # IMPORTANT:
    # Protect this endpoint with admin authentication.

    user = db.query(models.User).filter(
        models.User.id == user_id
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    user.account_status = "approved"

    db.commit()

    return {
        "message": "User approved successfully",
        "user_id": user.id,
        "role": user.role,
        "status": user.account_status
    }


# ==========================================
# ADMIN: REJECT USER ACCOUNT
# ==========================================

@app.put("/admin/reject-user/{user_id}")
def reject_user(
    user_id: int,
    db: Session = Depends(get_db)
):

    # IMPORTANT:
    # Protect this endpoint with admin authentication.

    user = db.query(models.User).filter(
        models.User.id == user_id
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    user.account_status = "rejected"

    db.commit()

    return {
        "message": "User rejected successfully",
        "user_id": user.id,
        "status": user.account_status
    }


# ==========================================
# ADMIN: VIEW ALL USERS
# ==========================================

@app.get("/admin/users")
def get_all_users(
    db: Session = Depends(get_db)
):

    # IMPORTANT:
    # Protect this endpoint with admin authentication.

    users = db.query(models.User).all()

    return [
        {
            "id": user.id,
            "full_name": user.full_name,
            "email": user.email,
            "role": user.role,
            "account_status": user.account_status
        }
        for user in users
    ]


# ==========================================
# ADMIN: VIEW PENDING USERS
# ==========================================

@app.get("/admin/pending-users")
def get_pending_users(
    db: Session = Depends(get_db)
):

    # IMPORTANT:
    # Protect this endpoint with admin authentication.

    users = db.query(models.User).filter(
        models.User.account_status == "pending"
    ).all()

    return [
        {
            "id": user.id,
            "full_name": user.full_name,
            "email": user.email,
            "role": user.role,
            "account_status": user.account_status
        }
        for user in users
    ]
