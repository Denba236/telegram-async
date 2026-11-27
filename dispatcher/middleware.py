from typing import Callable, List, Any, Dict

from ..middleware.base import (
    BaseMiddleware,
    MiddlewareManager as BaseMiddlewareManager,
    LoggingMiddleware,
    ThrottlingMiddleware,
    RoleMiddleware,
    FSMContextMiddleware,
    MetricsMiddleware,
    ErrorHandlingMiddleware,
    middleware,
    SkipHandler,
    CancelHandler,
)
from .context import Context


class MiddlewareManager:
    """Unified middleware manager that bridges dispatcher and middleware systems"""

    def __init__(self):
        self._manager = BaseMiddlewareManager()

    def add(self, middleware: Callable):
        if isinstance(middleware, BaseMiddleware):
            self._manager.add(middleware)
        else:
            wrapped = self._wrap_func(middleware)
            self._manager.add(wrapped)

    def _wrap_func(self, func: Callable) -> BaseMiddleware:
        class FuncMiddleware(BaseMiddleware):
            def __init__(self, f):
                super().__init__(f.__name__)
                self.func = f

            async def __call__(self, handler, event, data):
                ctx = data.get('context')
                async def next_middleware():
                    return await handler(event, data)
                return await self.func(ctx, next_middleware)

        return FuncMiddleware(func)

    async def run(self, ctx: Context, handler: Callable):
        event = ctx.update
        data = {'context': ctx, 'bot': ctx.client}

        async def final_handler(ev, dt):
            return await handler()

        return await self._manager.run(event, data, final_handler)
