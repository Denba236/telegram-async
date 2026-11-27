"""
Tests for new features: Conversation, InlineQueryResults, WebApp, MediaGroup, etc.
"""
import pytest
from telegram_async import (
    State, StatesGroup, FSMContext, MemoryStorage,
    InlineQueryResultArticle, InlineQueryResultPhoto,
    InlineQueryResultGif, InputTextMessageContent, answer_inline_query,
    InputMediaPhoto, InputMediaVideo, InputMediaAudio, InputMediaDocument,
    CallbackData, DeepLink,
)


class TestConversation:
    """Test Conversation/Wizard system."""

    def test_conversation_import(self):
        from telegram_async.fsm import Conversation, conversation_handler, run_conversation_step
        assert Conversation is not None
        assert conversation_handler is not None
        assert run_conversation_step is not None

    def test_conversation_states_group(self):
        from telegram_async.fsm import Conversation, State, StatesGroup

        class OrderConversation(Conversation):
            class States(StatesGroup):
                name = State("name")
                address = State("address")

        conv = OrderConversation()
        assert conv.States is not None
        assert conv.States.name is not None
        assert conv.States.address is not None


class TestInlineQueryResults:
    """Test InlineQueryResult builders."""

    def test_article_result(self):
        content = InputTextMessageContent("Hello World")
        result = InlineQueryResultArticle(
            title="Test",
            input_message_content=content,
            description="A test article",
            id="1",
        )
        d = result.to_dict()
        assert d['type'] == 'article'
        assert d['title'] == 'Test'
        assert d['input_message_content']['message_text'] == 'Hello World'

    def test_photo_result(self):
        result = InlineQueryResultPhoto(
            photo_url="https://example.com/photo.jpg",
            thumbnail_url="https://example.com/thumb.jpg",
            title="Photo",
            id="2",
        )
        d = result.to_dict()
        assert d['type'] == 'photo'
        assert d['photo_url'] == 'https://example.com/photo.jpg'

    def test_gif_result(self):
        result = InlineQueryResultGif(
            gif_url="https://example.com/animation.gif",
            thumbnail_url="https://example.com/thumb.jpg",
            id="3",
        )
        d = result.to_dict()
        assert d['type'] == 'gif'
        assert d['gif_url'] == 'https://example.com/animation.gif'

    def test_answer_inline_query(self):
        content = InputTextMessageContent("Test")
        results = [
            InlineQueryResultArticle(title="A", input_message_content=content, id="1"),
            InlineQueryResultArticle(title="B", input_message_content=content, id="2"),
        ]
        payload = answer_inline_query(results, cache_time=10, is_personal=True)
        assert len(payload['results']) == 2
        assert payload['cache_time'] == 10
        assert payload['is_personal'] is True


class TestInputMedia:
    """Test InputMedia builders for media groups."""

    def test_input_media_photo(self):
        media = InputMediaPhoto("https://example.com/photo.jpg", caption="A photo")
        d = media.to_dict()
        assert d['type'] == 'photo'
        assert d['media'] == 'https://example.com/photo.jpg'
        assert d['caption'] == 'A photo'

    def test_input_media_video(self):
        media = InputMediaVideo(
            "https://example.com/video.mp4",
            caption="A video",
            width=1920, height=1080, duration=30,
            supports_streaming=True,
        )
        d = media.to_dict()
        assert d['type'] == 'video'
        assert d['width'] == 1920
        assert d['supports_streaming'] is True

    def test_input_media_audio(self):
        media = InputMediaAudio(
            "https://example.com/audio.mp3",
            caption="An audio",
            duration=180, performer="Artist", title="Song",
        )
        d = media.to_dict()
        assert d['type'] == 'audio'
        assert d['performer'] == 'Artist'
        assert d['title'] == 'Song'

    def test_input_media_document(self):
        media = InputMediaDocument(
            "https://example.com/doc.pdf",
            caption="A document",
            disable_content_type_detection=True,
        )
        d = media.to_dict()
        assert d['type'] == 'document'
        assert d['disable_content_type_detection'] is True


class TestWebAppValidation:
    """Test WebApp data validation utilities."""

    def test_parse_webapp_data(self):
        from telegram_async.utils.webapp import parse_webapp_data, get_webapp_user, validate_webapp_data
        init_data = "query_id=test123&user=%7B%22id%22%3A123%7D&auth_date=1000000&hash=abc123"
        data = parse_webapp_data(init_data)
        assert data['query_id'] == 'test123'
        assert data['hash'] == 'abc123'

    def test_get_webapp_user(self):
        from telegram_async.utils.webapp import get_webapp_user
        init_data = "user=%7B%22id%22%3A123%2C%22first_name%22%3A%22Test%22%7D&hash=abc"
        user = get_webapp_user(init_data)
        assert user is not None
        assert user['id'] == 123
        assert user['first_name'] == 'Test'

    def test_validate_webapp_data_invalid(self):
        from telegram_async.utils.webapp import validate_webapp_data
        result = validate_webapp_data("token", "invalid_data")
        assert result is False


class TestCallbackFactory:
    """Test CallbackData factory."""

    def test_callback_data_new_and_parse(self):
        class VoteCallback(CallbackData):
            prefix = "vote"
            post_id: int
            action: str

        cb = VoteCallback.new(post_id=123, action="up")
        assert cb.startswith("vote:")
        parsed = VoteCallback.parse(cb)
        assert parsed['post_id'] == '123' or parsed['post_id'] == 123
        assert parsed['action'] == 'up'

    def test_callback_data_validate(self):
        class VoteCallback(CallbackData):
            prefix = "vote"

        assert VoteCallback.validate("vote:123:up") is True
        assert VoteCallback.validate("other:123") is False
        assert VoteCallback.validate("") is False


class TestDeepLinking:
    """Test deep linking utilities."""

    def test_create_start_link(self):
        link = DeepLink.create_start_link("my_bot", "ref_123")
        assert "https://t.me/my_bot" in link
        assert "start=ref_123" in link

    def test_create_share_link(self):
        link = DeepLink.create_share_link("https://example.com", "Check this out")
        assert "t.me/share/url" in link
        assert "example.com" in link

    def test_parse_start_param(self):
        result = DeepLink.parse_start_param("ref_abc")
        assert result == "ref_abc"


class TestFSMStorage:
    """Test FSM storage backends."""

    @pytest.mark.asyncio
    async def test_memory_storage(self):
        storage = MemoryStorage()
        await storage.set_state(1, "test_state")
        state = await storage.get_state(1)
        assert state == "test_state"

        await storage.set_data(1, {"key": "value"})
        data = await storage.get_data(1)
        assert data["key"] == "value"

        await storage.update_data(1, new_key="new_value")
        data = await storage.get_data(1)
        assert data["new_key"] == "new_value"

        await storage.clear(1)
        state = await storage.get_state(1)
        assert state is None


class TestMiddleware:
    """Test middleware system."""

    def test_middleware_imports(self):
        from telegram_async.middleware.base import (
            BaseMiddleware, MiddlewareManager,
            LoggingMiddleware, ThrottlingMiddleware,
            ErrorHandlingMiddleware, MetricsMiddleware,
            middleware,
        )
        assert BaseMiddleware is not None
        assert MiddlewareManager is not None
        assert LoggingMiddleware is not None

    def test_dispatcher_middleware_imports(self):
        from telegram_async.dispatcher.middleware import MiddlewareManager as DispatcherMM
        assert DispatcherMM is not None


class TestUtils:
    """Test various utilities."""

    def test_parse_command(self):
        from telegram_async.utils import parse_command
        cmd, args = parse_command("/start")
        assert cmd == "/start"
        assert args is None

        cmd, args = parse_command("/start arg1 arg2")
        assert cmd == "/start"
        assert args == "arg1 arg2"

        cmd, args = parse_command("not a command")
        assert cmd is None

    def test_split_text(self):
        from telegram_async.utils import split_text
        text = "Hello World"
        parts = split_text(text, max_length=5)
        assert len(parts) > 1

    def test_escape_markdown(self):
        from telegram_async.utils import escape_markdown
        result = escape_markdown("Hello *World*")
        assert result == r"Hello \*World\*"


class TestDispatcherRouter:
    """Test Dispatcher and Router."""

    def test_router_creation(self):
        from telegram_async import Router
        router = Router(name="test")
        assert router.name == "test"

    def test_router_sub_router(self):
        from telegram_async import Router
        parent = Router(name="parent")
        child = Router(name="child")
        parent.include_router(child)
        assert len(parent.sub_routers) == 1

    def test_router_self_include_raises(self):
        from telegram_async import Router
        router = Router(name="test")
        with pytest.raises(ValueError):
            router.include_router(router)


class TestDispatcher:
    """Test Dispatcher."""

    def test_dispatcher_creation(self):
        from telegram_async import Dispatcher, MemoryStorage
        dp = Dispatcher()
        assert dp is not None
        assert dp.storage is not None

    def test_dispatcher_with_storage(self):
        from telegram_async import Dispatcher, MemoryStorage
        storage = MemoryStorage()
        dp = Dispatcher(storage=storage)
        assert dp is not None


class TestKeyboardsAdvanced:
    """Test advanced keyboard features."""

    def test_inline_keyboard_with_style(self):
        from telegram_async.keyboards.inline import InlineKeyboardButton, InlineKeyboardMarkup
        btn = InlineKeyboardButton(text="Click", callback_data="data", style="primary")
        assert btn is not None

    def test_reply_keyboard_with_emoji(self):
        from telegram_async.keyboards.reply import ReplyKeyboardButton
        btn = ReplyKeyboardButton(text="Button", icon_custom_emoji_id="12345")
        assert btn is not None
