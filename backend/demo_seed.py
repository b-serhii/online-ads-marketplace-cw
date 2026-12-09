"""Seed a dedicated local module2_demo database. Run from backend/."""
import asyncio
from sqlalchemy import select
from app.db import AsyncSessionLocal, engine
from app.models import Ad, Base, User
from app.core.security import hash_password


async def main():
    if engine.url.database != "module2_demo" or engine.url.host not in ("localhost", "127.0.0.1"):
        raise SystemExit("Use a separate local database named module2_demo")
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)
    async with AsyncSessionLocal.begin() as session:
        for name, admin in [("seller", False), ("admin", True)]:
            email = f"{name}@example.org"
            user = await session.scalar(select(User).where(User.email == email))
            if user is None:
                user = User(name=name, email=email, password_hash=hash_password("DemoMarket2026"),
                            is_admin=admin, is_email_verified=True)
                session.add(user)
                await session.flush()
            if name == "seller":
                for title, price, category in [("Ноутбук Оріон", 9000, "Електроніка"),
                                               ("Настільна лампа", 450, "Дім і сад")]:
                    exists = await session.scalar(select(Ad.id).where(Ad.user_id == user.id, Ad.title == title))
                    if exists is None:
                        session.add(Ad(title=title, price=price, category=category, user_id=user.id,
                                       description="Демонстраційна пропозиція"))
    await engine.dispose()


if __name__ == "__main__":
    asyncio.run(main())
