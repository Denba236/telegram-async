"""
InlineQueryResult builders for inline mode results.
"""

from typing import Optional, Dict, Any, List, Union


class InlineQueryResult:
    """Base class for inline query results."""

    def __init__(self, result_type: str, id: Optional[str] = None, **kwargs):
        self.type = result_type
        self.id = id
        self._extra = kwargs

    def to_dict(self) -> Dict[str, Any]:
        result = {'type': self.type, 'id': self.id}
        result.update(self._extra)
        return {k: v for k, v in result.items() if v is not None}


class InlineQueryResultArticle(InlineQueryResult):
    def __init__(
        self,
        title: str,
        input_message_content: Union[Dict, Any],
        id: Optional[str] = None,
        description: Optional[str] = None,
        url: Optional[str] = None,
        hide_url: Optional[bool] = None,
        thumbnail_url: Optional[str] = None,
        thumbnail_width: Optional[int] = None,
        thumbnail_height: Optional[int] = None,
        reply_markup: Optional[Dict] = None,
    ):
        super().__init__('article', id=id)
        self._extra = {
            'title': title,
            'input_message_content': input_message_content if isinstance(input_message_content, dict) else input_message_content.to_dict() if hasattr(input_message_content, 'to_dict') else input_message_content,
            'description': description,
            'url': url,
            'hide_url': hide_url,
            'thumbnail_url': thumbnail_url,
            'thumbnail_width': thumbnail_width,
            'thumbnail_height': thumbnail_height,
            'reply_markup': reply_markup,
        }


class InlineQueryResultPhoto(InlineQueryResult):
    def __init__(
        self,
        photo_url: str,
        thumbnail_url: str,
        id: Optional[str] = None,
        photo_width: Optional[int] = None,
        photo_height: Optional[int] = None,
        title: Optional[str] = None,
        description: Optional[str] = None,
        caption: Optional[str] = None,
        parse_mode: Optional[str] = None,
        reply_markup: Optional[Dict] = None,
        input_message_content: Optional[Union[Dict, Any]] = None,
    ):
        super().__init__('photo', id=id)
        content = input_message_content
        if content and hasattr(content, 'to_dict'):
            content = content.to_dict()
        self._extra = {
            'photo_url': photo_url,
            'thumbnail_url': thumbnail_url,
            'photo_width': photo_width,
            'photo_height': photo_height,
            'title': title,
            'description': description,
            'caption': caption,
            'parse_mode': parse_mode,
            'reply_markup': reply_markup,
            'input_message_content': content,
        }


class InlineQueryResultVideo(InlineQueryResult):
    def __init__(
        self,
        video_url: str,
        mime_type: str,
        thumbnail_url: str,
        title: str,
        id: Optional[str] = None,
        caption: Optional[str] = None,
        parse_mode: Optional[str] = None,
        video_width: Optional[int] = None,
        video_height: Optional[int] = None,
        video_duration: Optional[int] = None,
        description: Optional[str] = None,
        reply_markup: Optional[Dict] = None,
        input_message_content: Optional[Union[Dict, Any]] = None,
    ):
        super().__init__('video', id=id)
        content = input_message_content
        if content and hasattr(content, 'to_dict'):
            content = content.to_dict()
        self._extra = {
            'video_url': video_url,
            'mime_type': mime_type,
            'thumbnail_url': thumbnail_url,
            'title': title,
            'caption': caption,
            'parse_mode': parse_mode,
            'video_width': video_width,
            'video_height': video_height,
            'video_duration': video_duration,
            'description': description,
            'reply_markup': reply_markup,
            'input_message_content': content,
        }


class InlineQueryResultAudio(InlineQueryResult):
    def __init__(
        self,
        audio_url: str,
        title: str,
        id: Optional[str] = None,
        performer: Optional[str] = None,
        audio_duration: Optional[int] = None,
        caption: Optional[str] = None,
        parse_mode: Optional[str] = None,
        reply_markup: Optional[Dict] = None,
        input_message_content: Optional[Union[Dict, Any]] = None,
    ):
        super().__init__('audio', id=id)
        content = input_message_content
        if content and hasattr(content, 'to_dict'):
            content = content.to_dict()
        self._extra = {
            'audio_url': audio_url,
            'title': title,
            'performer': performer,
            'audio_duration': audio_duration,
            'caption': caption,
            'parse_mode': parse_mode,
            'reply_markup': reply_markup,
            'input_message_content': content,
        }


class InlineQueryResultDocument(InlineQueryResult):
    def __init__(
        self,
        document_url: str,
        mime_type: str,
        title: str,
        id: Optional[str] = None,
        caption: Optional[str] = None,
        parse_mode: Optional[str] = None,
        description: Optional[str] = None,
        thumbnail_url: Optional[str] = None,
        reply_markup: Optional[Dict] = None,
        input_message_content: Optional[Union[Dict, Any]] = None,
    ):
        super().__init__('document', id=id)
        content = input_message_content
        if content and hasattr(content, 'to_dict'):
            content = content.to_dict()
        self._extra = {
            'document_url': document_url,
            'mime_type': mime_type,
            'title': title,
            'caption': caption,
            'parse_mode': parse_mode,
            'description': description,
            'thumbnail_url': thumbnail_url,
            'reply_markup': reply_markup,
            'input_message_content': content,
        }


class InlineQueryResultGif(InlineQueryResult):
    def __init__(
        self,
        gif_url: str,
        thumbnail_url: str,
        id: Optional[str] = None,
        gif_width: Optional[int] = None,
        gif_height: Optional[int] = None,
        gif_duration: Optional[int] = None,
        title: Optional[str] = None,
        caption: Optional[str] = None,
        parse_mode: Optional[str] = None,
        reply_markup: Optional[Dict] = None,
        input_message_content: Optional[Union[Dict, Any]] = None,
    ):
        super().__init__('gif', id=id)
        content = input_message_content
        if content and hasattr(content, 'to_dict'):
            content = content.to_dict()
        self._extra = {
            'gif_url': gif_url,
            'thumbnail_url': thumbnail_url,
            'gif_width': gif_width,
            'gif_height': gif_height,
            'gif_duration': gif_duration,
            'title': title,
            'caption': caption,
            'parse_mode': parse_mode,
            'reply_markup': reply_markup,
            'input_message_content': content,
        }


class InlineQueryResultLocation(InlineQueryResult):
    def __init__(
        self,
        latitude: float,
        longitude: float,
        title: str,
        id: Optional[str] = None,
        horizontal_accuracy: Optional[float] = None,
        live_period: Optional[int] = None,
        heading: Optional[int] = None,
        proximity_alert_radius: Optional[int] = None,
        reply_markup: Optional[Dict] = None,
        input_message_content: Optional[Union[Dict, Any]] = None,
    ):
        super().__init__('location', id=id)
        content = input_message_content
        if content and hasattr(content, 'to_dict'):
            content = content.to_dict()
        self._extra = {
            'latitude': latitude,
            'longitude': longitude,
            'title': title,
            'horizontal_accuracy': horizontal_accuracy,
            'live_period': live_period,
            'heading': heading,
            'proximity_alert_radius': proximity_alert_radius,
            'reply_markup': reply_markup,
            'input_message_content': content,
        }


class InputTextMessageContent:
    def __init__(self, message_text: str, parse_mode: Optional[str] = None, disable_web_page_preview: Optional[bool] = None):
        self.message_text = message_text
        self.parse_mode = parse_mode
        self.disable_web_page_preview = disable_web_page_preview

    def to_dict(self) -> Dict[str, Any]:
        return {
            'message_text': self.message_text,
            'parse_mode': self.parse_mode,
            'disable_web_page_preview': self.disable_web_page_preview,
        }


class InlineQueryResultCachedPhoto(InlineQueryResult):
    """Represents a link to a photo stored on Telegram servers."""
    def __init__(
        self,
        photo_file_id: str,
        id: Optional[str] = None,
        title: Optional[str] = None,
        description: Optional[str] = None,
        caption: Optional[str] = None,
        parse_mode: Optional[str] = None,
        reply_markup: Optional[Dict] = None,
        input_message_content: Optional[Union[Dict, Any]] = None,
    ):
        super().__init__('photo', id=id)
        content = input_message_content
        if content and hasattr(content, 'to_dict'):
            content = content.to_dict()
        self._extra = {
            'photo_file_id': photo_file_id,
            'title': title,
            'description': description,
            'caption': caption,
            'parse_mode': parse_mode,
            'reply_markup': reply_markup,
            'input_message_content': content,
        }


class InlineQueryResultCachedGif(InlineQueryResult):
    """Represents a link to an animated GIF stored on Telegram servers."""
    def __init__(
        self,
        gif_file_id: str,
        id: Optional[str] = None,
        title: Optional[str] = None,
        caption: Optional[str] = None,
        parse_mode: Optional[str] = None,
        reply_markup: Optional[Dict] = None,
        input_message_content: Optional[Union[Dict, Any]] = None,
    ):
        super().__init__('gif', id=id)
        content = input_message_content
        if content and hasattr(content, 'to_dict'):
            content = content.to_dict()
        self._extra = {
            'gif_file_id': gif_file_id,
            'title': title,
            'caption': caption,
            'parse_mode': parse_mode,
            'reply_markup': reply_markup,
            'input_message_content': content,
        }


class InlineQueryResultCachedMpeg4Gif(InlineQueryResult):
    """Represents a link to a video animation (H.264/MPEG-4 AVC video without sound) stored on Telegram servers."""
    def __init__(
        self,
        mpeg4_file_id: str,
        id: Optional[str] = None,
        title: Optional[str] = None,
        caption: Optional[str] = None,
        parse_mode: Optional[str] = None,
        reply_markup: Optional[Dict] = None,
        input_message_content: Optional[Union[Dict, Any]] = None,
    ):
        super().__init__('mpeg4_gif', id=id)
        content = input_message_content
        if content and hasattr(content, 'to_dict'):
            content = content.to_dict()
        self._extra = {
            'mpeg4_file_id': mpeg4_file_id,
            'title': title,
            'caption': caption,
            'parse_mode': parse_mode,
            'reply_markup': reply_markup,
            'input_message_content': content,
        }


class InlineQueryResultCachedSticker(InlineQueryResult):
    """Represents a link to a sticker stored on Telegram servers."""
    def __init__(
        self,
        sticker_file_id: str,
        id: Optional[str] = None,
        reply_markup: Optional[Dict] = None,
        input_message_content: Optional[Union[Dict, Any]] = None,
    ):
        super().__init__('sticker', id=id)
        content = input_message_content
        if content and hasattr(content, 'to_dict'):
            content = content.to_dict()
        self._extra = {
            'sticker_file_id': sticker_file_id,
            'reply_markup': reply_markup,
            'input_message_content': content,
        }


class InlineQueryResultCachedDocument(InlineQueryResult):
    """Represents a link to a file stored on Telegram servers."""
    def __init__(
        self,
        document_file_id: str,
        title: str,
        id: Optional[str] = None,
        description: Optional[str] = None,
        caption: Optional[str] = None,
        parse_mode: Optional[str] = None,
        reply_markup: Optional[Dict] = None,
        input_message_content: Optional[Union[Dict, Any]] = None,
    ):
        super().__init__('document', id=id)
        content = input_message_content
        if content and hasattr(content, 'to_dict'):
            content = content.to_dict()
        self._extra = {
            'document_file_id': document_file_id,
            'title': title,
            'description': description,
            'caption': caption,
            'parse_mode': parse_mode,
            'reply_markup': reply_markup,
            'input_message_content': content,
        }


class InlineQueryResultCachedVideo(InlineQueryResult):
    """Represents a link to a video file stored on Telegram servers."""
    def __init__(
        self,
        video_file_id: str,
        title: str,
        id: Optional[str] = None,
        description: Optional[str] = None,
        caption: Optional[str] = None,
        parse_mode: Optional[str] = None,
        reply_markup: Optional[Dict] = None,
        input_message_content: Optional[Union[Dict, Any]] = None,
    ):
        super().__init__('video', id=id)
        content = input_message_content
        if content and hasattr(content, 'to_dict'):
            content = content.to_dict()
        self._extra = {
            'video_file_id': video_file_id,
            'title': title,
            'description': description,
            'caption': caption,
            'parse_mode': parse_mode,
            'reply_markup': reply_markup,
            'input_message_content': content,
        }


class InlineQueryResultCachedAudio(InlineQueryResult):
    """Represents a link to an audio file stored on Telegram servers."""
    def __init__(
        self,
        audio_file_id: str,
        id: Optional[str] = None,
        caption: Optional[str] = None,
        parse_mode: Optional[str] = None,
        reply_markup: Optional[Dict] = None,
        input_message_content: Optional[Union[Dict, Any]] = None,
    ):
        super().__init__('audio', id=id)
        content = input_message_content
        if content and hasattr(content, 'to_dict'):
            content = content.to_dict()
        self._extra = {
            'audio_file_id': audio_file_id,
            'caption': caption,
            'parse_mode': parse_mode,
            'reply_markup': reply_markup,
            'input_message_content': content,
        }


class InlineQueryResultCachedVoice(InlineQueryResult):
    """Represents a link to a voice message stored on Telegram servers."""
    def __init__(
        self,
        voice_file_id: str,
        title: str,
        id: Optional[str] = None,
        caption: Optional[str] = None,
        parse_mode: Optional[str] = None,
        reply_markup: Optional[Dict] = None,
        input_message_content: Optional[Union[Dict, Any]] = None,
    ):
        super().__init__('voice', id=id)
        content = input_message_content
        if content and hasattr(content, 'to_dict'):
            content = content.to_dict()
        self._extra = {
            'voice_file_id': voice_file_id,
            'title': title,
            'caption': caption,
            'parse_mode': parse_mode,
            'reply_markup': reply_markup,
            'input_message_content': content,
        }


class InlineQueryResultContact(InlineQueryResult):
    """Represents a contact with a phone number."""
    def __init__(
        self,
        phone_number: str,
        first_name: str,
        id: Optional[str] = None,
        last_name: Optional[str] = None,
        vcard: Optional[str] = None,
        reply_markup: Optional[Dict] = None,
        input_message_content: Optional[Union[Dict, Any]] = None,
        thumbnail_url: Optional[str] = None,
        thumbnail_width: Optional[int] = None,
        thumbnail_height: Optional[int] = None,
    ):
        super().__init__('contact', id=id)
        content = input_message_content
        if content and hasattr(content, 'to_dict'):
            content = content.to_dict()
        self._extra = {
            'phone_number': phone_number,
            'first_name': first_name,
            'last_name': last_name,
            'vcard': vcard,
            'reply_markup': reply_markup,
            'input_message_content': content,
            'thumbnail_url': thumbnail_url,
            'thumbnail_width': thumbnail_width,
            'thumbnail_height': thumbnail_height,
        }


class InlineQueryResultVenue(InlineQueryResult):
    """Represents a venue."""
    def __init__(
        self,
        latitude: float,
        longitude: float,
        title: str,
        address: str,
        id: Optional[str] = None,
        foursquare_id: Optional[str] = None,
        foursquare_type: Optional[str] = None,
        google_place_id: Optional[str] = None,
        google_place_type: Optional[str] = None,
        reply_markup: Optional[Dict] = None,
        input_message_content: Optional[Union[Dict, Any]] = None,
        thumbnail_url: Optional[str] = None,
        thumbnail_width: Optional[int] = None,
        thumbnail_height: Optional[int] = None,
    ):
        super().__init__('venue', id=id)
        content = input_message_content
        if content and hasattr(content, 'to_dict'):
            content = content.to_dict()
        self._extra = {
            'latitude': latitude,
            'longitude': longitude,
            'title': title,
            'address': address,
            'foursquare_id': foursquare_id,
            'foursquare_type': foursquare_type,
            'google_place_id': google_place_id,
            'google_place_type': google_place_type,
            'reply_markup': reply_markup,
            'input_message_content': content,
            'thumbnail_url': thumbnail_url,
            'thumbnail_width': thumbnail_width,
            'thumbnail_height': thumbnail_height,
        }


class InlineQueryResultVoice(InlineQueryResult):
    """Represents a link to a voice recording."""
    def __init__(
        self,
        voice_url: str,
        title: str,
        id: Optional[str] = None,
        caption: Optional[str] = None,
        parse_mode: Optional[str] = None,
        voice_duration: Optional[int] = None,
        reply_markup: Optional[Dict] = None,
        input_message_content: Optional[Union[Dict, Any]] = None,
    ):
        super().__init__('voice', id=id)
        content = input_message_content
        if content and hasattr(content, 'to_dict'):
            content = content.to_dict()
        self._extra = {
            'voice_url': voice_url,
            'title': title,
            'caption': caption,
            'parse_mode': parse_mode,
            'voice_duration': voice_duration,
            'reply_markup': reply_markup,
            'input_message_content': content,
        }


class InlineQueryResultGame(InlineQueryResult):
    """Represents a Game."""
    def __init__(
        self,
        game_short_name: str,
        id: Optional[str] = None,
        reply_markup: Optional[Dict] = None,
    ):
        super().__init__('game', id=id)
        self._extra = {
            'game_short_name': game_short_name,
            'reply_markup': reply_markup,
        }


class InlineQueryResultMpeg4Gif(InlineQueryResult):
    """Represents a link to a video animation (H.264/MPEG-4 AVC video without sound)."""
    def __init__(
        self,
        mpeg4_url: str,
        thumbnail_url: str,
        id: Optional[str] = None,
        mpeg4_width: Optional[int] = None,
        mpeg4_height: Optional[int] = None,
        mpeg4_duration: Optional[int] = None,
        title: Optional[str] = None,
        caption: Optional[str] = None,
        parse_mode: Optional[str] = None,
        reply_markup: Optional[Dict] = None,
        input_message_content: Optional[Union[Dict, Any]] = None,
    ):
        super().__init__('mpeg4_gif', id=id)
        content = input_message_content
        if content and hasattr(content, 'to_dict'):
            content = content.to_dict()
        self._extra = {
            'mpeg4_url': mpeg4_url,
            'thumbnail_url': thumbnail_url,
            'mpeg4_width': mpeg4_width,
            'mpeg4_height': mpeg4_height,
            'mpeg4_duration': mpeg4_duration,
            'title': title,
            'caption': caption,
            'parse_mode': parse_mode,
            'reply_markup': reply_markup,
            'input_message_content': content,
        }


def answer_inline_query(results: List[InlineQueryResult], cache_time: Optional[int] = None, is_personal: Optional[bool] = None, next_offset: Optional[str] = None) -> Dict[str, Any]:
    """Build the payload for answerInlineQuery."""
    return {
        'results': [r.to_dict() for r in results],
        'cache_time': cache_time,
        'is_personal': is_personal,
        'next_offset': next_offset,
    }
