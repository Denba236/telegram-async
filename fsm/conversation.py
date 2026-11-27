from typing import Optional, Dict, Any, Union, Callable, Awaitable, Type
from .state import State, StatesGroup
from .context import FSMContext


class Conversation:
    """
    High-level conversation (wizard) handler for multi-step dialogues.

    Usage:
        class OrderConversation(Conversation):
            class States(StatesGroup):
                name = State("name")
                address = State("address")
                confirm = State("confirm")

            async def start(self, ctx):
                await ctx.reply("What is your name?")
                await ctx.fsm.set_state(self.States.name)

            async def process_name(self, ctx):
                await ctx.fsm.update_data(name=ctx.text)
                await ctx.reply("What is your address?")
                await ctx.fsm.set_state(self.States.address)

            async def process_address(self, ctx):
                await ctx.fsm.update_data(address=ctx.text)
                data = await ctx.fsm.get_data()
                await ctx.reply(
                    f"Confirm:\\nName: {data['name']}\\nAddress: {data['address']}\\n\\nType /yes to confirm"
                )
                await ctx.fsm.set_state(self.States.confirm)

            async def confirm(self, ctx):
                data = await ctx.fsm.get_data()
                await ctx.reply(f"Order placed! Name: {data['name']}, Address: {data['address']}")
                await ctx.fsm.finish()
    """

    States: StatesGroup = None

    def __init__(self):
        self._handlers: Dict[str, Callable] = {}
        self._entry_state: Optional[str] = None
        self._collect_handlers()

    def _collect_handlers(self):
        for attr_name in dir(self):
            if attr_name.startswith('_'):
                continue
            attr = getattr(self, attr_name)
            if not callable(attr):
                continue
            if attr_name == 'start':
                continue
            state_name = self._resolve_state_name(attr_name)
            if state_name:
                self._handlers[state_name] = attr

    def _resolve_state_name(self, method_name: str) -> Optional[str]:
        if not self.States:
            return None
        for state in self.States.all_states():
            if state.name == method_name:
                return str(state)
        return None

    def get_entry_state(self) -> Optional[str]:
        return self._entry_state

    def get_handler(self, state: str) -> Optional[Callable]:
        return self._handlers.get(state)

    async def start(self, ctx):
        """Override this to define the first step"""
        pass


def conversation_handler(conv_class: Type[Conversation]):
    """
    Decorator that wires a Conversation class into a router.

    Usage:
        @conversation_handler(OrderConversation)
        async def order_start(ctx):
            await ctx.reply("Starting order...")
    """
    def decorator(func):
        func.__conversation__ = conv_class
        return func
    return decorator


async def run_conversation_step(ctx, conversation: Conversation):
    current_state = await ctx.fsm.get_state()
    if not current_state:
        await conversation.start(ctx)
        return True
    handler = conversation.get_handler(current_state)
    if handler:
        await handler(ctx)
        return True
    return False
