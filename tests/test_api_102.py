"""
Tests for Telegram Bot API 10.2 features:
Rich Messages (media + blocks), Ephemeral Messages, Communities, subscriptions.
"""
import pytest
from telegram_async.telegram_types import (
    InputRichMessage, InputRichMessageMedia, InputMediaVoiceNote,
    InputRichBlockParagraph, InputRichBlockSectionHeading, InputRichBlockPreformatted,
    InputRichBlockFooter, InputRichBlockDivider, InputRichBlockMathematicalExpression,
    InputRichBlockAnchor, InputRichBlockList, InputRichBlockListItem,
    InputRichBlockBlockQuotation, InputRichBlockPullQuotation, InputRichBlockCollage,
    InputRichBlockSlideshow, InputRichBlockTable, InputRichBlockTableCell,
    InputRichBlockDetails, InputRichBlockMap, InputRichBlockAnimation,
    InputRichBlockAudio, InputRichBlockPhoto, InputRichBlockVideo,
    InputRichBlockVoiceNote, InputRichBlockThinking,
    InputRichText,
    Message, ReplyParameters, BotCommand, Community,
    CommunityChatAdded, CommunityChatRemoved, BotSubscriptionUpdated,
    Update, ChatFullInfo,
)
from telegram_async.client.bot import Bot


class TestRichBlocks:
    """Test rich message block serialization (API 10.2)."""

    def test_paragraph_block(self):
        block = InputRichBlockParagraph(text=InputRichText(type='text', text="Hello"))
        d = block.to_dict()
        assert d['type'] == 'paragraph'
        assert d['text']['text'] == 'Hello'

    def test_section_heading_size(self):
        block = InputRichBlockSectionHeading(
            text=InputRichText(type='text', text="Title"), size=2
        )
        d = block.to_dict()
        assert d['type'] == 'heading'
        assert d['size'] == 2

    def test_preformatted_language(self):
        block = InputRichBlockPreformatted(
            text=InputRichText(type='text', text="print('hi')"), language="python"
        )
        d = block.to_dict()
        assert d['type'] == 'pre'
        assert d['language'] == 'python'

    def test_divider(self):
        d = InputRichBlockDivider().to_dict()
        assert d['type'] == 'divider'

    def test_mathematical_expression(self):
        block = InputRichBlockMathematicalExpression(expression="E=mc^2")
        d = block.to_dict()
        assert d['type'] == 'mathematical_expression'
        assert d['expression'] == 'E=mc^2'

    def test_anchor(self):
        block = InputRichBlockAnchor(name="section-1")
        d = block.to_dict()
        assert d['type'] == 'anchor'
        assert d['name'] == 'section-1'

    def test_list_item_blocks_and_checkbox(self):
        item = InputRichBlockListItem(
            blocks=[InputRichBlockParagraph(text=InputRichText(type='text', text="item"))],
            has_checkbox=True,
            is_checked=True,
            value="opt",
        )
        d = item.to_dict()
        assert d['blocks'][0]['type'] == 'paragraph'
        assert d['has_checkbox'] is True
        assert d['is_checked'] is True
        assert d['value'] == 'opt'

    def test_legacy_list_item_text(self):
        item = InputRichBlockListItem(text="legacy")
        d = item.to_dict()
        assert d['text'] == 'legacy'

    def test_list_item_num(self):
        item = InputRichBlockListItem(text="first", num=1)
        d = item.to_dict()
        assert d['num'] == 1

    def test_block_quotation(self):
        block = InputRichBlockBlockQuotation(
            blocks=[InputRichBlockParagraph(text=InputRichText(type='text', text="quote"))]
        )
        d = block.to_dict()
        assert d['type'] == 'blockquote'
        assert d['blocks'][0]['type'] == 'paragraph'

    def test_pull_quotation_credit(self):
        block = InputRichBlockPullQuotation(
            text=InputRichText(type='text', text="pull"),
            credit=InputRichText(type='text', text="author"),
        )
        d = block.to_dict()
        assert d['type'] == 'pullquote'
        assert d['credit']['text'] == 'author'

    def test_collage(self):
        block = InputRichBlockCollage(
            blocks=[InputRichBlockPhoto(photo={"type": "photo", "media": "attach://1"})]
        )
        d = block.to_dict()
        assert d['type'] == 'collage'
        assert d['blocks'][0]['type'] == 'photo'

    def test_slideshow(self):
        block = InputRichBlockSlideshow(
            blocks=[InputRichBlockVideo(video={"type": "video", "media": "attach://2"})]
        )
        d = block.to_dict()
        assert d['type'] == 'slideshow'

    def test_table(self):
        block = InputRichBlockTable(
            cells=[[InputRichBlockTableCell(
                text=InputRichText(type='text', text="a"), header=True, colspan=2, rowspan=1,
            )]],
            is_bordered=True,
            is_striped=False,
        )
        d = block.to_dict()
        assert d['type'] == 'table'
        cell = d['cells'][0][0]
        assert cell['header'] is True
        assert cell['colspan'] == 2
        assert cell['rowspan'] == 1
        assert d['is_bordered'] is True
        assert d['is_striped'] is False

    def test_details(self):
        block = InputRichBlockDetails(
            summary="more",
            blocks=[InputRichBlockParagraph(text=InputRichText(type='text', text="hidden"))],
        )
        d = block.to_dict()
        assert d['type'] == 'details'
        assert d['summary'] == 'more'
        assert d['blocks'][0]['type'] == 'paragraph'

    def test_map(self):
        block = InputRichBlockMap(
            location={"latitude": 1.0, "longitude": 2.0},
            zoom=4,
        )
        d = block.to_dict()
        assert d['type'] == 'map'
        assert d['location']['latitude'] == 1.0
        assert d['zoom'] == 4

    def test_audio(self):
        block = InputRichBlockAudio(audio={"type": "audio", "media": "attach://3"})
        d = block.to_dict()
        assert d['type'] == 'audio'
        assert d['audio']['type'] == 'audio'

    def test_voice_note(self):
        block = InputRichBlockVoiceNote(
            voice_note={"type": "voice_note", "media": "attach://4"}
        )
        d = block.to_dict()
        assert d['type'] == 'voice_note'
        assert d['voice_note']['type'] == 'voice_note'

    def test_thinking(self):
        block = InputRichBlockThinking(text=InputRichText(type='text', text="hmm"))
        d = block.to_dict()
        assert d['type'] == 'thinking'
        assert d['text']['text'] == 'hmm'


class TestInputRichMessage:
    """Test InputRichMessage with media (API 10.2)."""

    def test_rich_message_blocks(self):
        message = InputRichMessage(
            blocks=[InputRichBlockParagraph(text=InputRichText(type='text', text="Hi"))]
        )
        d = message.to_dict()
        assert d['blocks'][0]['type'] == 'paragraph'

    def test_rich_message_html(self):
        message = InputRichMessage(html="<b>Bold</b>")
        d = message.to_dict()
        assert d['html'] == '<b>Bold</b>'

    def test_rich_message_markdown(self):
        message = InputRichMessage(markdown="*bold*")
        d = message.to_dict()
        assert d['markdown'] == '*bold*'

    def test_rich_message_media(self):
        message = InputRichMessage(
            media=[
                InputRichMessageMedia(
                    id="photo1", media={"type": "photo", "media": "attach://1"}
                ),
                InputRichMessageMedia(
                    id="note1",
                    media=InputMediaVoiceNote(media="attach://2", duration=7),
                ),
            ]
        )
        d = message.to_dict()
        assert len(d['media']) == 2
        assert d['media'][0]['id'] == 'photo1'
        assert d['media'][0]['media']['type'] == 'photo'
        assert d['media'][1]['media']['type'] == 'voice_note'
        assert d['media'][1]['media']['duration'] == 7

    def test_input_media_voice_note(self):
        media = InputMediaVoiceNote(media="file:///voice.ogg", duration=5)
        d = media.to_dict()
        assert d['type'] == 'voice_note'
        assert d['media'] == 'file:///voice.ogg'
        assert d['duration'] == 5


class TestEphemeralMessages:
    """Test ephemeral message support (API 10.2)."""

    def test_message_ephemeral_fields(self):
        message = Message.from_dict({
            'message_id': 1,
            'date': 1700000000,
            'chat': {'id': -100, 'type': 'supergroup', 'first_name': 'x'},
            'receiver_user': {'id': 555, 'is_bot': False, 'first_name': 'Bob'},
            'ephemeral_message_id': 42,
        })
        assert message.receiver_user.id == 555
        assert message.ephemeral_message_id == 42

    def test_reply_parameters_ephemeral(self):
        rp = ReplyParameters(ephemeral_message_id=7)
        assert rp.to_dict() == {'ephemeral_message_id': 7}

    def test_reply_parameters_message_id_optional(self):
        rp = ReplyParameters.from_dict({'message_id': 3, 'ephemeral_message_id': 9})
        assert rp.message_id == 3
        assert rp.ephemeral_message_id == 9

    def test_bot_command_is_ephemeral(self):
        bc = BotCommand(command="/start", description="Start", is_ephemeral=True)
        assert bc.to_dict() == {
            'command': '/start', 'description': 'Start', 'is_ephemeral': True,
        }

    @pytest.mark.asyncio
    async def test_send_message_ephemeral_params(self, monkeypatch):
        bot = Bot(token="123:ABC")
        captured = {}
        async def fake(method, data):
            captured['method'] = method
            captured['data'] = data
        monkeypatch.setattr(bot, "_request", fake)
        await bot.send_message(
            chat_id=100, text="hi",
            receiver_user_id=555, callback_query_id="cq",
        )
        assert captured['method'] == 'sendMessage'
        assert captured['data']['receiver_user_id'] == 555
        assert captured['data']['callback_query_id'] == 'cq'

    @pytest.mark.asyncio
    async def test_edit_ephemeral_message_text(self, monkeypatch):
        bot = Bot(token="123:ABC")
        captured = {}
        async def fake(method, data):
            captured['method'] = method
            captured['data'] = data
        monkeypatch.setattr(bot, "_request", fake)
        await bot.edit_ephemeral_message_text(
            chat_id=100, receiver_user_id=555, ephemeral_message_id=42, text="new",
        )
        assert captured['method'] == 'editEphemeralMessageText'
        assert captured['data'] == {
            'chat_id': 100, 'receiver_user_id': 555,
            'ephemeral_message_id': 42, 'text': 'new',
        }

    @pytest.mark.asyncio
    async def test_edit_ephemeral_message_media(self, monkeypatch):
        bot = Bot(token="123:ABC")
        captured = {}
        async def fake(method, data):
            captured['method'] = method
            captured['data'] = data
        monkeypatch.setattr(bot, "_request", fake)
        await bot.edit_ephemeral_message_media(
            chat_id=100, receiver_user_id=555, ephemeral_message_id=42,
            media={"type": "photo", "media": "x"},
        )
        assert captured['method'] == 'editEphemeralMessageMedia'
        assert captured['data']['media'] == {'type': 'photo', 'media': 'x'}

    @pytest.mark.asyncio
    async def test_edit_ephemeral_message_caption(self, monkeypatch):
        bot = Bot(token="123:ABC")
        captured = {}
        async def fake(method, data):
            captured['method'] = method
            captured['data'] = data
        monkeypatch.setattr(bot, "_request", fake)
        await bot.edit_ephemeral_message_caption(
            chat_id=100, receiver_user_id=555, ephemeral_message_id=42, caption="cap",
        )
        assert captured['method'] == 'editEphemeralMessageCaption'
        assert captured['data']['caption'] == 'cap'

    @pytest.mark.asyncio
    async def test_edit_ephemeral_message_reply_markup(self, monkeypatch):
        bot = Bot(token="123:ABC")
        captured = {}
        async def fake(method, data):
            captured['method'] = method
            captured['data'] = data
        monkeypatch.setattr(bot, "_request", fake)
        await bot.edit_ephemeral_message_reply_markup(
            chat_id=100, receiver_user_id=555, ephemeral_message_id=42,
            reply_markup={"inline_keyboard": []},
        )
        assert captured['method'] == 'editEphemeralMessageReplyMarkup'
        assert captured['data']['reply_markup'] == {'inline_keyboard': []}

    @pytest.mark.asyncio
    async def test_delete_ephemeral_message(self, monkeypatch):
        bot = Bot(token="123:ABC")
        captured = {}
        async def fake(method, data):
            captured['method'] = method
            captured['data'] = data
        monkeypatch.setattr(bot, "_request", fake)
        await bot.delete_ephemeral_message(
            chat_id=100, receiver_user_id=555, ephemeral_message_id=42,
        )
        assert captured['method'] == 'deleteEphemeralMessage'
        assert captured['data'] == {
            'chat_id': 100, 'receiver_user_id': 555, 'ephemeral_message_id': 42,
        }


class TestCommunities:
    """Test community support (API 10.2)."""

    def test_community(self):
        community = Community.from_dict({'id': 1, 'name': 'My Community'})
        assert community.id == 1
        assert community.name == 'My Community'

    def test_community_chat_added(self):
        event = CommunityChatAdded.from_dict({
            'community': {'id': 1, 'name': 'My Community'},
        })
        assert event.community.id == 1
        assert event.community.name == 'My Community'

    def test_community_chat_removed(self):
        event = CommunityChatRemoved.from_dict({
            'community': {'id': 1, 'name': 'My Community'},
        })
        assert event.community.name == 'My Community'

    def test_chat_full_info_community(self):
        info = ChatFullInfo.from_dict({
            'id': -100123, 'type': 'supergroup',
            'community': {'id': 9, 'name': 'Com'},
        })
        assert info.community.id == 9
        assert info.community.name == 'Com'

    def test_message_community_chat_added(self):
        message = Message.from_dict({
            'message_id': 1,
            'date': 1700000000,
            'chat': {'id': -100, 'type': 'supergroup', 'first_name': 'x'},
            'community_chat_added': {'community': {'id': 1, 'name': 'Com'}},
            'community_chat_removed': {'community': {'id': 1, 'name': 'Com'}},
        })
        assert message.community_chat_added.community.name == 'Com'
        assert message.community_chat_removed.community.id == 1


class TestSubscription:
    """Test BotSubscriptionUpdated support (API 10.2)."""

    def test_bot_subscription_updated(self):
        sub = BotSubscriptionUpdated.from_dict({
            'user': {'id': 5, 'is_bot': False, 'first_name': 'A'},
            'invoice_payload': 'pay-1',
            'state': 'active',
        })
        assert sub.user.id == 5
        assert sub.invoice_payload == 'pay-1'
        assert sub.state == 'active'

    def test_update_subscription(self):
        update = Update.from_dict({
            'update_id': 1,
            'subscription': {
                'user': {'id': 5, 'is_bot': False, 'first_name': 'A'},
                'invoice_payload': 'pay-1',
                'state': 'canceled',
            },
        })
        assert update.subscription.state == 'canceled'

    def test_router_subscription_handler(self):
        from telegram_async.dispatcher.router import Router
        router = Router()
        assert 'subscription' in router.handlers
        got = []

        @router.subscription()
        def handler(ctx):
            got.append(ctx.update.subscription.state)

        assert len(router.handlers['subscription']) == 1

        class Ctx:
            pass

        ctx = Ctx()
        ctx.update = Update.from_dict({
            'update_id': 1,
            'subscription': {
                'user': {'id': 5, 'is_bot': False, 'first_name': 'A'},
                'invoice_payload': 'pay-1',
                'state': 'active',
            },
        })
        assert 'subscription' in router.handlers
