"""
Media group helper for sending groups of media simultaneously.
"""

from typing import List, Optional, Dict, Any, Union
from ..client.base import TelegramClient


class InputMedia:
    """Base class for input media types."""

    def __init__(self, media_type: str, media: str, caption: Optional[str] = None, parse_mode: Optional[str] = None):
        self.type = media_type
        self.media = media
        self.caption = caption
        self.parse_mode = parse_mode

    def to_dict(self) -> Dict[str, Any]:
        result = {'type': self.type, 'media': self.media}
        if self.caption:
            result['caption'] = self.caption
        if self.parse_mode:
            result['parse_mode'] = self.parse_mode
        return result


class InputMediaPhoto(InputMedia):
    def __init__(self, media: str, caption: Optional[str] = None, parse_mode: Optional[str] = None, has_spoiler: Optional[bool] = None):
        super().__init__('photo', media, caption, parse_mode)
        self.has_spoiler = has_spoiler

    def to_dict(self) -> Dict[str, Any]:
        result = super().to_dict()
        if self.has_spoiler is not None:
            result['has_spoiler'] = self.has_spoiler
        return result


class InputMediaVideo(InputMedia):
    def __init__(
        self,
        media: str,
        caption: Optional[str] = None,
        parse_mode: Optional[str] = None,
        width: Optional[int] = None,
        height: Optional[int] = None,
        duration: Optional[int] = None,
        supports_streaming: Optional[bool] = None,
        thumbnail: Optional[str] = None,
        has_spoiler: Optional[bool] = None,
    ):
        super().__init__('video', media, caption, parse_mode)
        self.width = width
        self.height = height
        self.duration = duration
        self.supports_streaming = supports_streaming
        self.thumbnail = thumbnail
        self.has_spoiler = has_spoiler

    def to_dict(self) -> Dict[str, Any]:
        result = super().to_dict()
        if self.width is not None:
            result['width'] = self.width
        if self.height is not None:
            result['height'] = self.height
        if self.duration is not None:
            result['duration'] = self.duration
        if self.supports_streaming is not None:
            result['supports_streaming'] = self.supports_streaming
        if self.thumbnail:
            result['thumbnail'] = self.thumbnail
        if self.has_spoiler is not None:
            result['has_spoiler'] = self.has_spoiler
        return result


class InputMediaAudio(InputMedia):
    def __init__(
        self,
        media: str,
        caption: Optional[str] = None,
        parse_mode: Optional[str] = None,
        duration: Optional[int] = None,
        performer: Optional[str] = None,
        title: Optional[str] = None,
        thumbnail: Optional[str] = None,
    ):
        super().__init__('audio', media, caption, parse_mode)
        self.duration = duration
        self.performer = performer
        self.title = title
        self.thumbnail = thumbnail

    def to_dict(self) -> Dict[str, Any]:
        result = super().to_dict()
        if self.duration is not None:
            result['duration'] = self.duration
        if self.performer:
            result['performer'] = self.performer
        if self.title:
            result['title'] = self.title
        if self.thumbnail:
            result['thumbnail'] = self.thumbnail
        return result


class InputMediaDocument(InputMedia):
    def __init__(
        self,
        media: str,
        caption: Optional[str] = None,
        parse_mode: Optional[str] = None,
        thumbnail: Optional[str] = None,
        disable_content_type_detection: Optional[bool] = None,
    ):
        super().__init__('document', media, caption, parse_mode)
        self.thumbnail = thumbnail
        self.disable_content_type_detection = disable_content_type_detection

    def to_dict(self) -> Dict[str, Any]:
        result = super().to_dict()
        if self.thumbnail:
            result['thumbnail'] = self.thumbnail
        if self.disable_content_type_detection is not None:
            result['disable_content_type_detection'] = self.disable_content_type_detection
        return result


async def send_media_group(
    client: TelegramClient,
    chat_id: Union[int, str],
    media: List[InputMedia],
    disable_notification: Optional[bool] = None,
    reply_to_message_id: Optional[int] = None,
    allow_sending_without_reply: Optional[bool] = None,
    protect_content: Optional[bool] = None,
    message_thread_id: Optional[int] = None,
) -> List[Dict]:
    """
    Send a group of photos, videos, documents or audios as an album.

    Usage:
        media_group = [
            InputMediaPhoto("https://example.com/photo1.jpg", caption="Photo 1"),
            InputMediaVideo("https://example.com/video1.mp4", caption="Video 1"),
        ]
        messages = await send_media_group(bot, chat_id, media_group)

    Args:
        client: TelegramClient instance
        chat_id: Target chat
        media: List of InputMedia objects
        **kwargs: Additional sendMediaGroup parameters

    Returns:
        List of sent message dicts
    """
    from ..client.methods import TelegramMethods
    if isinstance(client, TelegramMethods):
        return await client.send_media_group(
            chat_id=chat_id,
            media=[m.to_dict() for m in media],
            disable_notification=disable_notification,
            reply_to_message_id=reply_to_message_id,
            allow_sending_without_reply=allow_sending_without_reply,
            protect_content=protect_content,
            message_thread_id=message_thread_id,
        )
    return await client._request('sendMediaGroup', {
        'chat_id': chat_id,
        'media': [m.to_dict() for m in media],
        'disable_notification': disable_notification,
        'reply_to_message_id': reply_to_message_id,
        'allow_sending_without_reply': allow_sending_without_reply,
        'protect_content': protect_content,
        'message_thread_id': message_thread_id,
    })
