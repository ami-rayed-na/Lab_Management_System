from getpass import getpass

from database import SessionLocal
from models import User
from pwdlib import PasswordHash

password_hash = PasswordHash.recommended()

db = SessionLocal()

try:
    print("\n===== LAB MANAGEMENT SYSTEM =====")
    print("1. Teacher")
    print("2. Lab Assistant")
    print("3. Admin")

    choice = input("\nSelect account type: ").strip()

    roles = {
        "1": "teacher",
        "2": "assistant",
        "3": "admin"
    }

    if choice not in roles:
        print("Invalid account type!")
        raise SystemExit(1)

    full_name = input("Enter full name: ").strip()
    email = input("Enter email: ").strip().lower()
    password = getpass("Enter password: ")

    if len(full_name) < 2 or len(password) < 8:
        print("Invalid name or password. Password needs at least 8 characters.")
        raise SystemExit(1)

    existing = db.query(User).filter(
        User.email == email
    ).first()

    if existing:
        print("This email is already registered!")
    else:
        new_user = User(
            full_name=full_name,
            email=email,
            password_hash=password_hash.hash(password),
            role=roles[choice]
        )

        db.add(new_user)
        db.commit()

        print("\nAccount created successfully!")
        print("Name:", full_name)
        print("Email:", email)
        print("Role:", roles[choice])

except Exception as e:
    db.rollback()
    print("Error:", e)

finally:
    db.close()