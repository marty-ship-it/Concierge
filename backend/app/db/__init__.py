from app.config import settings
from app.db.mock_db import get_mock_db, MockDatabase

# Database dependency
async def get_db():
    """Get database connection based on configuration."""
    if settings.use_mock_db:
        return await get_mock_db()
    else:
        # TODO: Implement real asyncpg connection pool
        raise NotImplementedError("Real database not yet implemented. Set USE_MOCK_DB=true")
