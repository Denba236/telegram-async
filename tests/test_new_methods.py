"""
Tests for newly added API methods and features.
"""
import pytest
from unittest.mock import AsyncMock, patch, MagicMock


class TestNewAPIMethods:
    """Test newly added Telegram API methods."""

    @pytest.mark.asyncio
    async def test_send_animation(self):
        """Test sendAnimation method."""
        from telegram_async.client.methods import TelegramMethods

        methods = TelegramMethods()
        methods._request = AsyncMock(return_value={"message_id": 1})

        result = await methods.send_animation(
            chat_id=123,
            animation="file_id_123",
            caption="test animation",
            duration=10,
            width=320,
            height=240
        )
        assert result["message_id"] == 1
        methods._request.assert_called_once()

    @pytest.mark.asyncio
    async def test_forward_message(self):
        """Test forwardMessage method."""
        from telegram_async.client.methods import TelegramMethods

        methods = TelegramMethods()
        methods._request = AsyncMock(return_value={"message_id": 1})

        result = await methods.forward_message(
            chat_id=456,
            from_chat_id=123,
            message_id=100
        )
        assert result["message_id"] == 1
        methods._request.assert_called_once_with(
            'forwardMessage',
            {
                'chat_id': 456,
                'from_chat_id': 123,
                'message_id': 100,
                'disable_notification': False,
                'protect_content': False
            }
        )

    @pytest.mark.asyncio
    async def test_restrict_chat_member(self):
        """Test restrictChatMember method."""
        from telegram_async.client.methods import TelegramMethods

        methods = TelegramMethods()
        methods._request = AsyncMock(return_value=True)

        permissions = {
            "can_send_messages": False,
            "can_send_media_messages": False
        }
        result = await methods.restrict_chat_member(
            chat_id=-100123,
            user_id=789,
            permissions=permissions
        )
        assert result is True

    @pytest.mark.asyncio
    async def test_set_chat_administrator_custom_title(self):
        """Test setChatAdministratorCustomTitle method."""
        from telegram_async.client.methods import TelegramMethods

        methods = TelegramMethods()
        methods._request = AsyncMock(return_value=True)

        result = await methods.set_chat_administrator_custom_title(
            chat_id=-100123,
            user_id=789,
            custom_title="Admin"
        )
        assert result is True

    @pytest.mark.asyncio
    async def test_set_chat_description(self):
        """Test setChatDescription method."""
        from telegram_async.client.methods import TelegramMethods

        methods = TelegramMethods()
        methods._request = AsyncMock(return_value=True)

        result = await methods.set_chat_description(
            chat_id=-100123,
            description="Test chat description"
        )
        assert result is True

    @pytest.mark.asyncio
    async def test_delete_chat_photo(self):
        """Test deleteChatPhoto method."""
        from telegram_async.client.methods import TelegramMethods

        methods = TelegramMethods()
        methods._request = AsyncMock(return_value=True)

        result = await methods.delete_chat_photo(chat_id=-100123)
        assert result is True

    @pytest.mark.asyncio
    async def test_export_chat_invite_link(self):
        """Test exportChatInviteLink method."""
        from telegram_async.client.methods import TelegramMethods

        methods = TelegramMethods()
        methods._request = AsyncMock(return_value="https://t.me/+abc123")

        result = await methods.export_chat_invite_link(chat_id=-100123)
        assert "https://t.me/" in result

    @pytest.mark.asyncio
    async def test_business_intro(self):
        """Test editBusinessIntro method."""
        from telegram_async.client.methods import TelegramMethods

        methods = TelegramMethods()
        methods._request = AsyncMock(return_value=True)

        result = await methods.edit_business_intro(
            business_connection_id="conn_123",
            title="My Shop",
            message="Welcome to our shop!"
        )
        assert result is True


class TestInlineQueryResults:
    """Test new InlineQueryResult types."""

    def test_cached_photo(self):
        """Test InlineQueryResultCachedPhoto creation."""
        from telegram_async.telegram_types.inline_query_results import (
            InlineQueryResultCachedPhoto
        )
        result = InlineQueryResultCachedPhoto(
            photo_file_id="abc123",
            title="Test Photo"
        )
        d = result.to_dict()
        assert d['type'] == 'photo'
        assert d['photo_file_id'] == 'abc123'

    def test_cached_gif(self):
        """Test InlineQueryResultCachedGif creation."""
        from telegram_async.telegram_types.inline_query_results import (
            InlineQueryResultCachedGif
        )
        result = InlineQueryResultCachedGif(
            gif_file_id="abc123",
            title="Test GIF"
        )
        d = result.to_dict()
        assert d['type'] == 'gif'
        assert d['gif_file_id'] == 'abc123'

    def test_contact_result(self):
        """Test InlineQueryResultContact creation."""
        from telegram_async.telegram_types.inline_query_results import (
            InlineQueryResultContact
        )
        result = InlineQueryResultContact(
            phone_number="+1234567890",
            first_name="John"
        )
        d = result.to_dict()
        assert d['type'] == 'contact'
        assert d['phone_number'] == '+1234567890'

    def test_venue_result(self):
        """Test InlineQueryResultVenue creation."""
        from telegram_async.telegram_types.inline_query_results import (
            InlineQueryResultVenue
        )
        result = InlineQueryResultVenue(
            latitude=40.7128,
            longitude=-74.0060,
            title="Test Venue",
            address="123 Test St"
        )
        d = result.to_dict()
        assert d['type'] == 'venue'
        assert d['latitude'] == 40.7128

    def test_game_result(self):
        """Test InlineQueryResultGame creation."""
        from telegram_async.telegram_types.inline_query_results import (
            InlineQueryResultGame
        )
        result = InlineQueryResultGame(game_short_name="test_game")
        d = result.to_dict()
        assert d['type'] == 'game'
        assert d['game_short_name'] == 'test_game'

    def test_cached_document(self):
        """Test InlineQueryResultCachedDocument creation."""
        from telegram_async.telegram_types.inline_query_results import (
            InlineQueryResultCachedDocument
        )
        result = InlineQueryResultCachedDocument(
            document_file_id="abc123",
            title="Test Document"
        )
        d = result.to_dict()
        assert d['type'] == 'document'
        assert d['document_file_id'] == 'abc123'

    def test_voice_result(self):
        """Test InlineQueryResultVoice creation."""
        from telegram_async.telegram_types.inline_query_results import (
            InlineQueryResultVoice
        )
        result = InlineQueryResultVoice(
            voice_url="https://example.com/voice.ogg",
            title="Test Voice"
        )
        d = result.to_dict()
        assert d['type'] == 'voice'
        assert d['voice_url'] == 'https://example.com/voice.ogg'


class TestRouterHandlers:
    """Test new router handler decorators."""

    def test_message_reaction_handler(self):
        """Test message_reaction handler decorator."""
        from telegram_async.dispatcher.router import Router

        router = Router()
        assert 'message_reaction' in router.handlers

        @router.message_reaction()
        async def handler(ctx):
            pass

        assert len(router.handlers['message_reaction']) == 1

    def test_chat_boost_handler(self):
        """Test chat_boost handler decorator."""
        from telegram_async.dispatcher.router import Router

        router = Router()
        assert 'chat_boost' in router.handlers

        @router.chat_boost()
        async def handler(ctx):
            pass

        assert len(router.handlers['chat_boost']) == 1

    def test_business_connection_handler(self):
        """Test business_connection handler decorator."""
        from telegram_async.dispatcher.router import Router

        router = Router()
        assert 'business_connection' in router.handlers

        @router.business_connection()
        async def handler(ctx):
            pass

        assert len(router.handlers['business_connection']) == 1

    def test_business_messages_deleted_handler(self):
        """Test business_messages_deleted handler decorator."""
        from telegram_async.dispatcher.router import Router

        router = Router()
        assert 'business_messages_deleted' in router.handlers

        @router.business_messages_deleted()
        async def handler(ctx):
            pass

        assert len(router.handlers['business_messages_deleted']) == 1


class TestMiddlewareInit:
    """Test middleware/__init__.py exports."""

    def test_middleware_exports(self):
        """Test that middleware module exports all classes."""
        from telegram_async.middleware import (
            BaseMiddleware, MiddlewareManager,
            LoggingMiddleware, ThrottlingMiddleware,
            RoleMiddleware, FSMContextMiddleware,
            MetricsMiddleware, ErrorHandlingMiddleware,
            MiddlewareHandler, middleware
        )
        assert BaseMiddleware is not None
        assert MiddlewareManager is not None
        assert LoggingMiddleware is not None
        assert middleware is not None


class TestPassportUtils:
    """Test passport decryption utilities."""

    def test_passport_import(self):
        """Test passport utilities import."""
        from telegram_async.utils.passport import (
            decrypt_passport_data,
            decrypt_credentials_secret,
            decrypt_passport
        )
        assert decrypt_passport_data is not None
        assert decrypt_credentials_secret is not None
        assert decrypt_passport is not None


class TestUpdateTypes:
    """Test Update type improvements."""

    def test_update_new_fields(self):
        """Test that Update has new typed fields."""
        from telegram_async.telegram_types.update import Update

        import inspect
        sig = inspect.signature(Update.__init__)
        params = sig.parameters

        assert 'message_reaction' in params
        assert 'message_reaction_count' in params
        assert 'chat_boost' in params
        assert 'removed_chat_boost' in params
        assert 'business_connection' in params
        assert 'business_messages_deleted' in params
