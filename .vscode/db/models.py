# Import UUID type and uuid4 function for generating unique identifiers
from uuid import UUID, uuid4

# Import SQLAlchemy ORM type hints and column definition helpers
from sqlalchemy.orm import Mapped, mapped_column

# Import the Base class from the database engine module
from .engine import Base


# Define the User model class that inherits from Base (ORM model)
class User(Base):
    # Specify the name of the database table for this model
    __tablename__ = "users"

    # Define password field as a string column (required field)
    password: Mapped[str] = mapped_column()
    # Define username field as a string column with unique constraint
    username: Mapped[str] = mapped_column(unique=True)

    # Define id field as UUID primary key with auto-generation on creation
    id: Mapped[UUID] = mapped_column(primary_key=True, default_factory=uuid4)