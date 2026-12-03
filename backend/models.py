
from sqlalchemy import Column, Integer, String, Enum, DateTime
from sqlalchemy.sql import func

from database import Base


class User(Base):
    __tablename__ = "users"

    # Primary key
    id = Column(Integer, primary_key=True, index=True)

    # User information
    full_name = Column(String(100), nullable=False)

    email = Column(
        String(150),
        unique=True,
        nullable=False,
        index=True
    )

    # Securely hashed password
    password_hash = Column(String(255), nullable=False)

    # User role
    role = Column(
        Enum("student", "teacher", "assistant", "admin"),
        nullable=False,
        default="student",
        server_default="student"
    )

    # Account approval status
    account_status = Column(
        Enum("pending", "approved", "rejected"),
        nullable=False,
        default="pending",
        server_default="pending"
    )

    # Account creation time
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )
