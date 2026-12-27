from fastapi import Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.entities import User

TEST_EMAIL = "test@example.com"


# TEMPORARY: everyone is the same test user.
# Replace this with real Google login before putting the app online.
def get_current_user(db: Session = Depends(get_db)) -> User:
    """Return the logged-in user.

    Use it in a router with: user: User = Depends(get_current_user)
    """
    user = db.scalar(select(User).where(User.email == TEST_EMAIL))
    if user is None:
        user = User(email=TEST_EMAIL, display_name="Test Player")
        db.add(user)
        db.commit()
    return user
