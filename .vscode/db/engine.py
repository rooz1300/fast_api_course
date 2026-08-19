

# Import async session factory and engine creation function from SQLAlchemy
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
# Import base class and mixin for ORM models with dataclass support
from sqlalchemy.orm import DeclarativeBase, MappedAsDataclass

# Define the database URL for SQLite with async support (aiosqlite driver)
SQLALCHAMY_DATABASE_URL = "sqlite+aiosqlite:///./blog.db"

# Create async database engine with the specified connection URL
engine = create_async_engine(SQLALCHAMY_DATABASE_URL)

# Create an async session factory with configured settings
SessionLocal = async_sessionmaker(
    bind=engine,  # Bind the factory to the engine
    autocommit=False,  # Disable autocommit mode; transactions must be explicit
    autoflush=False,  # Disable automatic flush; we control when changes are flushed
    expire_on_commit=False,  # Keep session attributes available after commit
)


# Define the base class for all ORM models with dataclass support
class Base(DeclarativeBase, MappedAsDataclass):
    pass


# Async generator function to provide database sessions for dependency injection
async def get_db():
    # Create a new database session
    db = SessionLocal()
    try:
        # Yield the session to the caller
        yield db
    finally:
        # Close the session after the caller is done (cleanup)
        await db.close()