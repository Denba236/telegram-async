from dataclasses import dataclass
from typing import Optional, Dict, List, Any

from .user import User
from .message import Message
from .inline import InlineQuery, ChosenInlineResult, CallbackQuery
from .misc import Poll
from .payments import ShippingQuery, PreCheckoutQuery
from .chat_member import ChatMemberUpdated, ChatJoinRequest
from .poll_answer import PollAnswer
from .new_types import (
    MessageReactionUpdated, MessageReactionCountUpdated,
    BusinessConnection, BusinessMessagesDeleted,
    ManagedBotUpdated, PaidMediaInfo,
    BotSubscriptionUpdated
)


@dataclass
class Update:
    """Update from Telegram API"""
    update_id: int
    message: Optional[Message] = None
    edited_message: Optional[Message] = None
    channel_post: Optional[Message] = None
    edited_channel_post: Optional[Message] = None
    inline_query: Optional[InlineQuery] = None
    chosen_inline_result: Optional[ChosenInlineResult] = None
    callback_query: Optional[CallbackQuery] = None
    shipping_query: Optional[ShippingQuery] = None
    pre_checkout_query: Optional[PreCheckoutQuery] = None
    poll: Optional[Poll] = None
    poll_answer: Optional[PollAnswer] = None
    my_chat_member: Optional[ChatMemberUpdated] = None
    chat_member: Optional[ChatMemberUpdated] = None
    chat_join_request: Optional[ChatJoinRequest] = None
    # API 9.6
    managed_bot: Optional[ManagedBotUpdated] = None
    message_reaction: Optional[MessageReactionUpdated] = None
    message_reaction_count: Optional[MessageReactionCountUpdated] = None
    chat_boost: Optional[Any] = None
    removed_chat_boost: Optional[Any] = None
    purchased_paid_media: Optional[PaidMediaInfo] = None
    # API 10.0
    guest_message: Optional[Message] = None
    business_connection: Optional[BusinessConnection] = None
    business_messages_deleted: Optional[BusinessMessagesDeleted] = None
    # API 10.2
    subscription: Optional[BotSubscriptionUpdated] = None

    @classmethod
    def from_dict(cls, data: Dict) -> 'Update':
        return cls(
            update_id=data['update_id'],
            message=Message.from_dict(data['message']) if 'message' in data else None,
            edited_message=Message.from_dict(data['edited_message']) if 'edited_message' in data else None,
            channel_post=Message.from_dict(data['channel_post']) if 'channel_post' in data else None,
            edited_channel_post=Message.from_dict(
                data['edited_channel_post']) if 'edited_channel_post' in data else None,
            inline_query=InlineQuery.from_dict(data['inline_query']) if 'inline_query' in data else None,
            chosen_inline_result=ChosenInlineResult.from_dict(
                data['chosen_inline_result']) if 'chosen_inline_result' in data else None,
            callback_query=CallbackQuery.from_dict(data['callback_query']) if 'callback_query' in data else None,
            shipping_query=ShippingQuery.from_dict(data['shipping_query']) if 'shipping_query' in data else None,
            pre_checkout_query=PreCheckoutQuery.from_dict(
                data['pre_checkout_query']) if 'pre_checkout_query' in data else None,
            poll=Poll.from_dict(data['poll']) if 'poll' in data else None,
            poll_answer=PollAnswer.from_dict(data['poll_answer']) if 'poll_answer' in data else None,
            my_chat_member=ChatMemberUpdated.from_dict(data['my_chat_member']) if 'my_chat_member' in data else None,
            chat_member=ChatMemberUpdated.from_dict(data['chat_member']) if 'chat_member' in data else None,
            chat_join_request=ChatJoinRequest.from_dict(
                data['chat_join_request']) if 'chat_join_request' in data else None,
            # API 9.6
            managed_bot=ManagedBotUpdated.from_dict(data['managed_bot']) if 'managed_bot' in data else None,
            message_reaction=MessageReactionUpdated.from_dict(data['message_reaction']) if 'message_reaction' in data else None,
            message_reaction_count=MessageReactionCountUpdated.from_dict(data['message_reaction_count']) if 'message_reaction_count' in data else None,
            chat_boost=data.get('chat_boost'),
            removed_chat_boost=data.get('removed_chat_boost'),
            purchased_paid_media=PaidMediaInfo.from_dict(data['purchased_paid_media']) if 'purchased_paid_media' in data else None,
            # API 10.0
            guest_message=Message.from_dict(data['guest_message']) if 'guest_message' in data else None,
            business_connection=BusinessConnection.from_dict(data['business_connection']) if 'business_connection' in data else None,
            business_messages_deleted=BusinessMessagesDeleted.from_dict(data['business_messages_deleted']) if 'business_messages_deleted' in data else None,
            subscription=BotSubscriptionUpdated.from_dict(data['subscription']) if 'subscription' in data else None
        )
