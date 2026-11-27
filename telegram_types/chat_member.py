from dataclasses import dataclass
from typing import Optional, Dict, List, Any
from datetime import datetime

from .user import User, Chat


@dataclass
class ChatMember:
    """Chat member"""
    status: str  # 'creator', 'administrator', 'member', 'restricted', 'left', 'kicked'
    user: User
    is_anonymous: Optional[bool] = None
    custom_title: Optional[str] = None
    can_be_edited: Optional[bool] = None
    can_manage_chat: Optional[bool] = None
    can_post_messages: Optional[bool] = None
    can_edit_messages: Optional[bool] = None
    can_delete_messages: Optional[bool] = None
    can_manage_video_chats: Optional[bool] = None
    can_restrict_members: Optional[bool] = None
    can_promote_members: Optional[bool] = None
    can_change_info: Optional[bool] = None
    can_invite_users: Optional[bool] = None
    can_pin_messages: Optional[bool] = None
    is_member: Optional[bool] = None
    can_send_messages: Optional[bool] = None
    can_send_media_messages: Optional[bool] = None
    can_send_polls: Optional[bool] = None
    can_send_other_messages: Optional[bool] = None
    can_add_web_page_previews: Optional[bool] = None
    can_react_to_messages: Optional[bool] = None  # API 10.0
    until_date: Optional[datetime] = None
    tag: Optional[str] = None  # API 9.5 - tag członka czatu
    can_edit_tag: Optional[bool] = None  # API 9.5 - czy może edytować własny tag

    @classmethod
    def from_dict(cls, data: Dict) -> 'ChatMember':
        return cls(
            status=data['status'],
            user=User.from_dict(data['user']),
            is_anonymous=data.get('is_anonymous'),
            custom_title=data.get('custom_title'),
            can_be_edited=data.get('can_be_edited'),
            can_manage_chat=data.get('can_manage_chat'),
            can_post_messages=data.get('can_post_messages'),
            can_edit_messages=data.get('can_edit_messages'),
            can_delete_messages=data.get('can_delete_messages'),
            can_manage_video_chats=data.get('can_manage_video_chats'),
            can_restrict_members=data.get('can_restrict_members'),
            can_promote_members=data.get('can_promote_members'),
            can_change_info=data.get('can_change_info'),
            can_invite_users=data.get('can_invite_users'),
            can_pin_messages=data.get('can_pin_messages'),
            is_member=data.get('is_member'),
            can_send_messages=data.get('can_send_messages'),
            can_send_media_messages=data.get('can_send_media_messages'),
            can_send_polls=data.get('can_send_polls'),
            can_send_other_messages=data.get('can_send_other_messages'),
            can_add_web_page_previews=data.get('can_add_web_page_previews'),
            can_react_to_messages=data.get('can_react_to_messages'),
            until_date=datetime.fromtimestamp(data['until_date']) if data.get('until_date') else None,
            tag=data.get('tag'),  # API 9.5
            can_edit_tag=data.get('can_edit_tag')  # API 9.5
        )


@dataclass
class ChatInviteLink:
    """Chat invite link"""
    invite_link: str
    creator: User
    creates_join_request: bool
    is_primary: bool
    is_revoked: bool
    name: Optional[str] = None
    expire_date: Optional[datetime] = None
    member_limit: Optional[int] = None
    pending_join_request_count: Optional[int] = None

    @classmethod
    def from_dict(cls, data: Dict) -> 'ChatInviteLink':
        return cls(
            invite_link=data['invite_link'],
            creator=User.from_dict(data['creator']),
            creates_join_request=data['creates_join_request'],
            is_primary=data['is_primary'],
            is_revoked=data['is_revoked'],
            name=data.get('name'),
            expire_date=datetime.fromtimestamp(data['expire_date']) if data.get('expire_date') else None,
            member_limit=data.get('member_limit'),
            pending_join_request_count=data.get('pending_join_request_count')
        )


@dataclass
class ChatMemberUpdated:
    """Chat member updated"""
    chat: Chat
    from_user: User
    date: datetime
    old_chat_member: ChatMember
    new_chat_member: ChatMember
    invite_link: Optional[ChatInviteLink] = None

    @classmethod
    def from_dict(cls, data: Dict) -> 'ChatMemberUpdated':
        return cls(
            chat=Chat.from_dict(data['chat']),
            from_user=User.from_dict(data['from']),
            date=datetime.fromtimestamp(data['date']),
            old_chat_member=ChatMember.from_dict(data['old_chat_member']),
            new_chat_member=ChatMember.from_dict(data['new_chat_member']),
            invite_link=ChatInviteLink.from_dict(data['invite_link']) if 'invite_link' in data else None
        )


@dataclass
class ChatMemberRestricted:
    """Restricted chat member (API 10.0)"""
    status: str = 'restricted'
    user: Optional[User] = None
    is_member: Optional[bool] = None
    can_send_messages: Optional[bool] = None
    can_send_media_messages: Optional[bool] = None
    can_send_polls: Optional[bool] = None
    can_send_other_messages: Optional[bool] = None
    can_add_web_page_previews: Optional[bool] = None
    can_change_info: Optional[bool] = None
    can_invite_users: Optional[bool] = None
    can_pin_messages: Optional[bool] = None
    can_react_to_messages: Optional[bool] = None  # API 10.0
    until_date: Optional[datetime] = None

    @classmethod
    def from_dict(cls, data: Dict) -> 'ChatMemberRestricted':
        return cls(
            status='restricted',
            user=User.from_dict(data['user']) if 'user' in data else None,
            is_member=data.get('is_member'),
            can_send_messages=data.get('can_send_messages'),
            can_send_media_messages=data.get('can_send_media_messages'),
            can_send_polls=data.get('can_send_polls'),
            can_send_other_messages=data.get('can_send_other_messages'),
            can_add_web_page_previews=data.get('can_add_web_page_previews'),
            can_change_info=data.get('can_change_info'),
            can_invite_users=data.get('can_invite_users'),
            can_pin_messages=data.get('can_pin_messages'),
            can_react_to_messages=data.get('can_react_to_messages'),
            until_date=datetime.fromtimestamp(data['until_date']) if data.get('until_date') else None
        )


@dataclass
class ChatJoinRequest:
    """Chat join request"""
    chat: Chat
    from_user: User
    date: datetime
    bio: Optional[str] = None
    invite_link: Optional[ChatInviteLink] = None
    # API 10.1
    query_id: Optional[str] = None

    @classmethod
    def from_dict(cls, data: Dict) -> 'ChatJoinRequest':
        return cls(
            chat=Chat.from_dict(data['chat']),
            from_user=User.from_dict(data['from']),
            date=datetime.fromtimestamp(data['date']),
            bio=data.get('bio'),
            invite_link=ChatInviteLink.from_dict(data['invite_link']) if 'invite_link' in data else None,
            query_id=data.get('query_id')
        )


@dataclass
class ChatFullInfo:
    """Full information about a chat (API 10.1)."""
    id: int
    type: str
    title: Optional[str] = None
    username: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    photo: Optional['ChatPhoto'] = None
    bio: Optional[str] = None
    description: Optional[str] = None
    invite_link: Optional[str] = None
    pinned_message: Optional[Any] = None
    permissions: Optional['ChatPermissions'] = None
    slow_mode_delay: Optional[int] = None
    message_auto_delete_time: Optional[int] = None
    has_protected_content: Optional[bool] = None
    sticker_set_name: Optional[str] = None
    can_set_sticker_set: Optional[bool] = None
    linked_chat_id: Optional[int] = None
    location: Optional[Any] = None
    # API 10.1
    guard_bot: Optional[User] = None
    # API 10.2
    community: Optional['Community'] = None

    @classmethod
    def from_dict(cls, data: Dict) -> 'ChatFullInfo':
        from .user import ChatPhoto, ChatPermissions, ChatLocation
        from .new_types import Community
        return cls(
            id=data['id'],
            type=data['type'],
            title=data.get('title'),
            username=data.get('username'),
            first_name=data.get('first_name'),
            last_name=data.get('last_name'),
            photo=ChatPhoto.from_dict(data['photo']) if 'photo' in data else None,
            bio=data.get('bio'),
            description=data.get('description'),
            invite_link=data.get('invite_link'),
            pinned_message=data.get('pinned_message'),
            permissions=ChatPermissions.from_dict(data['permissions']) if 'permissions' in data else None,
            slow_mode_delay=data.get('slow_mode_delay'),
            message_auto_delete_time=data.get('message_auto_delete_time'),
            has_protected_content=data.get('has_protected_content'),
            sticker_set_name=data.get('sticker_set_name'),
            can_set_sticker_set=data.get('can_set_sticker_set'),
            linked_chat_id=data.get('linked_chat_id'),
            location=data.get('location'),
            guard_bot=User.from_dict(data['guard_bot']) if 'guard_bot' in data else None,
            community=Community.from_dict(data['community']) if 'community' in data else None
        )
