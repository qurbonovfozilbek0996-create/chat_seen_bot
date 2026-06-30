from database.database import Base, engine

# Barcha modellar import qilinadi
from database.models.user import User


async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
