"""
telegram_async.orm - SQLAlchemy integration

Example:
    from telegram_async import orm
    
    Base = orm.declarative_base()
    
    class User(Base):
        __tablename__ = "users"
        
        id = orm.Column(orm.Integer, primary_key=True)
        name = orm.Column(orm.String(128))
        email = orm.Column(orm.String(255), unique=True)
    
    engine = orm.create_async_engine("sqlite+aiosqlite://bot.db")
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
"""
try:
    from sqlalchemy.ext.asyncio import (
        create_async_engine,
        AsyncEngine,
        AsyncSession,
        async_sessionmaker,
    )
    from sqlalchemy.orm import declarative_base
    from sqlalchemy import (
        Column,
        Integer,
        String,
        Boolean,
        DateTime,
        Date,
        Time,
        Text,
        Float,
        BigInteger,
        SmallInteger,
        Enum,
        ForeignKey,
        ForeignKeyConstraint,
        UniqueConstraint,
        CheckConstraint,
        Index,
    )
    from sqlalchemy.sql import Select, Insert, Update, Delete

    Base = declarative_base()

    def create_engine(url: str, **kwargs) -> AsyncEngine:
        """Create async engine"""
        return create_async_engine(url, **kwargs)

    async def get_session(engine: AsyncEngine) -> AsyncSession:
        """Get session context manager"""
        return AsyncSession(engine)

    _ORM_AVAILABLE = True
except ImportError:
    _ORM_AVAILABLE = False
    Base = None
    create_async_engine = None
    AsyncEngine = None
    AsyncSession = None
    async_sessionmaker = None
    declarative_base = None
    Column = None
    Integer = None
    String = None
    Boolean = None
    DateTime = None
    Date = None
    Time = None
    Text = None
    Float = None
    BigInteger = None
    SmallInteger = None
    Enum = None
    ForeignKey = None
    ForeignKeyConstraint = None
    UniqueConstraint = None
    CheckConstraint = None
    Index = None
    Select = None
    Insert = None
    Update = None
    Delete = None
    create_engine = lambda url, **kwargs: None
    get_session = lambda engine: None


__all__ = [
    "Base",
    "declarative_base",
    "create_engine",
    "get_session",
    "Column",
    "Integer",
    "String",
    "Boolean",
    "DateTime",
    "Date",
    "Time",
    "Text",
    "Float",
    "BigInteger",
    "SmallInteger",
    "Enum",
    "ForeignKey",
    "ForeignKeyConstraint",
    "UniqueConstraint",
    "CheckConstraint",
    "Index",
    "Select",
    "Insert",
    "Update",
    "Delete",
    "AsyncEngine",
    "AsyncSession",
    "async_sessionmaker",
]