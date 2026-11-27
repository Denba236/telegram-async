"""
Bot API 10.1: Rich Messages types.
"""
from dataclasses import dataclass, field
from typing import Optional, Dict, Any, List, Union
from datetime import datetime


# ==================== RichText base ====================

@dataclass
class RichText:
    type: str
    text: str = ''
    entities: Optional[List['RichText']] = None
    # Type-specific fields
    url: Optional[str] = None
    email: Optional[str] = None
    phone_number: Optional[str] = None
    bank_card_number: Optional[str] = None
    username: Optional[str] = None
    hashtag: Optional[str] = None
    cashtag: Optional[str] = None
    command: Optional[str] = None
    name: Optional[str] = None
    language: Optional[str] = None
    custom_emoji_id: Optional[str] = None
    timestamp: Optional[int] = None
    fallback_text: Optional[str] = None
    user: Optional[Any] = None
    mathematical_expression: Optional[str] = None

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'RichText':
        from .user import User
        entities = None
        if 'entities' in data:
            entities = [RichText.from_dict(e) for e in data['entities']]
        user = None
        if 'user' in data:
            user = User.from_dict(data['user'])
        return cls(
            type=data.get('type', ''),
            text=data.get('text', ''),
            entities=entities,
            url=data.get('url'),
            email=data.get('email'),
            phone_number=data.get('phone_number'),
            bank_card_number=data.get('bank_card_number'),
            username=data.get('username'),
            hashtag=data.get('hashtag'),
            cashtag=data.get('cashtag'),
            command=data.get('command'),
            name=data.get('name'),
            language=data.get('language'),
            custom_emoji_id=data.get('custom_emoji_id'),
            timestamp=data.get('timestamp'),
            fallback_text=data.get('fallback_text'),
            user=user,
            mathematical_expression=data.get('mathematical_expression')
        )

    def to_dict(self) -> Dict[str, Any]:
        data = {'type': self.type}
        if self.text:
            data['text'] = self.text
        if self.entities:
            data['entities'] = [e.to_dict() for e in self.entities]
        if self.url is not None:
            data['url'] = self.url
        if self.email is not None:
            data['email'] = self.email
        if self.phone_number is not None:
            data['phone_number'] = self.phone_number
        if self.bank_card_number is not None:
            data['bank_card_number'] = self.bank_card_number
        if self.username is not None:
            data['username'] = self.username
        if self.hashtag is not None:
            data['hashtag'] = self.hashtag
        if self.cashtag is not None:
            data['cashtag'] = self.cashtag
        if self.command is not None:
            data['command'] = self.command
        if self.name is not None:
            data['name'] = self.name
        if self.language is not None:
            data['language'] = self.language
        if self.custom_emoji_id is not None:
            data['custom_emoji_id'] = self.custom_emoji_id
        if self.timestamp is not None:
            data['timestamp'] = self.timestamp
        if self.fallback_text is not None:
            data['fallback_text'] = self.fallback_text
        if self.user is not None:
            data['user'] = self.user.to_dict() if hasattr(self.user, 'to_dict') else self.user
        if self.mathematical_expression is not None:
            data['mathematical_expression'] = self.mathematical_expression
        return data


# ==================== RichBlock base ====================

@dataclass
class RichBlock:
    type: str
    text: Optional['RichText'] = None
    children: Optional[List['RichBlock']] = None
    # Caption
    caption: Optional['RichBlockCaption'] = None
    # Table cells
    cells: Optional[List[List['RichBlockTableCell']]] = None
    # List items
    items: Optional[List['RichBlockListItem']] = None
    # Media fields
    file_id: Optional[str] = None
    file_unique_id: Optional[str] = None
    width: Optional[int] = None
    height: Optional[int] = None
    duration: Optional[int] = None
    thumbnail: Optional[Any] = None
    # Map
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    horizontal_accuracy: Optional[float] = None
    live_period: Optional[int] = None
    heading: Optional[int] = None
    proximity_alert_radius: Optional[int] = None
    # Details
    title: Optional[str] = None
    is_open: Optional[bool] = None
    # Audio/Voice note
    performer: Optional[str] = None
    # Slide show / Collage
    blocks: Optional[List['RichBlock']] = None
    # Thinking
    thinking_duration: Optional[int] = None
    # Mathematical expression
    mathematical_expression: Optional[str] = None
    mathematical_expression_language: Optional[str] = None
    # Anchor
    name: Optional[str] = None
    # Preformatted
    preformatted_content: Optional[str] = None
    preformatted_language: Optional[str] = None

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'RichBlock':
        text = None
        if 'text' in data:
            text = RichText.from_dict(data['text'])
        children = None
        if 'children' in data:
            children = [RichBlock.from_dict(c) for c in data['children']]
        caption = None
        if 'caption' in data:
            caption = RichBlockCaption.from_dict(data['caption'])
        cells = None
        if 'cells' in data:
            cells = [[RichBlockTableCell.from_dict(c) for c in row] for row in data['cells']]
        items = None
        if 'items' in data:
            items = [RichBlockListItem.from_dict(i) for i in data['items']]
        blocks = None
        if 'blocks' in data:
            blocks = [RichBlock.from_dict(b) for b in data['blocks']]

        return cls(
            type=data.get('type', ''),
            text=text,
            children=children,
            caption=caption,
            cells=cells,
            items=items,
            file_id=data.get('file_id'),
            file_unique_id=data.get('file_unique_id'),
            width=data.get('width'),
            height=data.get('height'),
            duration=data.get('duration'),
            thumbnail=data.get('thumbnail'),
            latitude=data.get('latitude'),
            longitude=data.get('longitude'),
            horizontal_accuracy=data.get('horizontal_accuracy'),
            live_period=data.get('live_period'),
            heading=data.get('heading'),
            proximity_alert_radius=data.get('proximity_alert_radius'),
            title=data.get('title'),
            is_open=data.get('is_open'),
            performer=data.get('performer'),
            blocks=blocks,
            thinking_duration=data.get('thinking_duration'),
            mathematical_expression=data.get('mathematical_expression'),
            mathematical_expression_language=data.get('mathematical_expression_language'),
            name=data.get('name'),
            preformatted_content=data.get('preformatted_content'),
            preformatted_language=data.get('preformatted_language')
        )

    def to_dict(self) -> Dict[str, Any]:
        data = {'type': self.type}
        if self.text is not None:
            data['text'] = self.text.to_dict() if hasattr(self.text, 'to_dict') else self.text
        if self.children:
            data['children'] = [c.to_dict() if hasattr(c, 'to_dict') else c for c in self.children]
        if self.caption is not None:
            data['caption'] = self.caption.to_dict() if hasattr(self.caption, 'to_dict') else self.caption
        if self.cells:
            data['cells'] = [[c.to_dict() if hasattr(c, 'to_dict') else c for c in row] for row in self.cells]
        if self.items:
            data['items'] = [i.to_dict() if hasattr(i, 'to_dict') else i for i in self.items]
        if self.file_id is not None:
            data['file_id'] = self.file_id
        if self.file_unique_id is not None:
            data['file_unique_id'] = self.file_unique_id
        if self.width is not None:
            data['width'] = self.width
        if self.height is not None:
            data['height'] = self.height
        if self.duration is not None:
            data['duration'] = self.duration
        if self.thumbnail is not None:
            data['thumbnail'] = self.thumbnail
        if self.latitude is not None:
            data['latitude'] = self.latitude
        if self.longitude is not None:
            data['longitude'] = self.longitude
        if self.horizontal_accuracy is not None:
            data['horizontal_accuracy'] = self.horizontal_accuracy
        if self.live_period is not None:
            data['live_period'] = self.live_period
        if self.heading is not None:
            data['heading'] = self.heading
        if self.proximity_alert_radius is not None:
            data['proximity_alert_radius'] = self.proximity_alert_radius
        if self.title is not None:
            data['title'] = self.title
        if self.is_open is not None:
            data['is_open'] = self.is_open
        if self.performer is not None:
            data['performer'] = self.performer
        if self.blocks:
            data['blocks'] = [b.to_dict() if hasattr(b, 'to_dict') else b for b in self.blocks]
        if self.thinking_duration is not None:
            data['thinking_duration'] = self.thinking_duration
        if self.mathematical_expression is not None:
            data['mathematical_expression'] = self.mathematical_expression
        if self.mathematical_expression_language is not None:
            data['mathematical_expression_language'] = self.mathematical_expression_language
        if self.name is not None:
            data['name'] = self.name
        if self.preformatted_content is not None:
            data['preformatted_content'] = self.preformatted_content
        if self.preformatted_language is not None:
            data['preformatted_language'] = self.preformatted_language
        return data


@dataclass
class RichBlockCaption:
    text: 'RichText'
    entities: Optional[List['RichText']] = None
    position: Optional[str] = None  # 'above' or 'below'

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'RichBlockCaption':
        return cls(
            text=RichText.from_dict(data['text']) if 'text' in data else RichText(type='', text=''),
            entities=[RichText.from_dict(e) for e in data['entities']] if 'entities' in data else None,
            position=data.get('position')
        )

    def to_dict(self) -> Dict[str, Any]:
        data = {'text': self.text.to_dict() if hasattr(self.text, 'to_dict') else self.text}
        if self.entities:
            data['entities'] = [e.to_dict() if hasattr(e, 'to_dict') else e for e in self.entities]
        if self.position is not None:
            data['position'] = self.position
        return data


@dataclass
class RichBlockTableCell:
    text: Optional['RichText'] = None
    header: Optional[bool] = None
    colspan: Optional[int] = None
    rowspan: Optional[int] = None
    align: Optional[str] = None  # 'left', 'center', 'right'

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'RichBlockTableCell':
        return cls(
            text=RichText.from_dict(data['text']) if 'text' in data else None,
            header=data.get('header'),
            colspan=data.get('colspan'),
            rowspan=data.get('rowspan'),
            align=data.get('align')
        )

    def to_dict(self) -> Dict[str, Any]:
        data = {}
        if self.text is not None:
            data['text'] = self.text.to_dict() if hasattr(self.text, 'to_dict') else self.text
        if self.header is not None:
            data['header'] = self.header
        if self.colspan is not None:
            data['colspan'] = self.colspan
        if self.rowspan is not None:
            data['rowspan'] = self.rowspan
        if self.align is not None:
            data['align'] = self.align
        return data


@dataclass
class RichBlockListItem:
    text: Optional['RichText'] = None
    children: Optional[List['RichBlock']] = None
    num: Optional[int] = None

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'RichBlockListItem':
        children = None
        if 'children' in data:
            children = [RichBlock.from_dict(c) for c in data['children']]
        return cls(
            text=RichText.from_dict(data['text']) if 'text' in data else None,
            children=children,
            num=data.get('num')
        )

    def to_dict(self) -> Dict[str, Any]:
        data = {}
        if self.text is not None:
            data['text'] = self.text.to_dict() if hasattr(self.text, 'to_dict') else self.text
        if self.children:
            data['children'] = [c.to_dict() if hasattr(c, 'to_dict') else c for c in self.children]
        if self.num is not None:
            data['num'] = self.num
        return data


# ==================== RichMessage ====================

@dataclass
class RichMessage:
    blocks: List['RichBlock']
    id: Optional[str] = None
    caption: Optional['RichBlockCaption'] = None

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'RichMessage':
        return cls(
            blocks=[RichBlock.from_dict(b) for b in data.get('blocks', [])],
            id=data.get('id'),
            caption=RichBlockCaption.from_dict(data['caption']) if 'caption' in data else None
        )


# ==================== Input types ====================

class InputRichText:
    def __init__(
        self,
        type: str,
        text: str = '',
        entities: Optional[List['InputRichText']] = None,
        url: Optional[str] = None,
        email: Optional[str] = None,
        phone_number: Optional[str] = None,
        bank_card_number: Optional[str] = None,
        username: Optional[str] = None,
        hashtag: Optional[str] = None,
        cashtag: Optional[str] = None,
        command: Optional[str] = None,
        name: Optional[str] = None,
        language: Optional[str] = None,
        custom_emoji_id: Optional[str] = None,
        timestamp: Optional[int] = None,
        fallback_text: Optional[str] = None,
        user: Optional[Any] = None,
        mathematical_expression: Optional[str] = None,
    ):
        self.type = type
        self.text = text
        self.entities = entities
        self.url = url
        self.email = email
        self.phone_number = phone_number
        self.bank_card_number = bank_card_number
        self.username = username
        self.hashtag = hashtag
        self.cashtag = cashtag
        self.command = command
        self.name = name
        self.language = language
        self.custom_emoji_id = custom_emoji_id
        self.timestamp = timestamp
        self.fallback_text = fallback_text
        self.user = user
        self.mathematical_expression = mathematical_expression

    def to_dict(self) -> Dict[str, Any]:
        data = {'type': self.type}
        if self.text:
            data['text'] = self.text
        if self.entities:
            data['entities'] = [e.to_dict() if hasattr(e, 'to_dict') else e for e in self.entities]
        for attr in ['url', 'email', 'phone_number', 'bank_card_number', 'username',
                     'hashtag', 'cashtag', 'command', 'name', 'language',
                     'custom_emoji_id', 'timestamp', 'fallback_text', 'mathematical_expression']:
            val = getattr(self, attr)
            if val is not None:
                data[attr] = val
        if self.user is not None:
            data['user'] = self.user.to_dict() if hasattr(self.user, 'to_dict') else self.user
        return data


class InputRichBlock:
    def __init__(
        self,
        type: str,
        text: Optional[Union['InputRichText', Dict]] = None,
        children: Optional[List['InputRichBlock']] = None,
        caption: Optional['InputRichBlockCaption'] = None,
        cells: Optional[List[List['InputRichBlockTableCell']]] = None,
        items: Optional[List['InputRichBlockListItem']] = None,
        file_id: Optional[str] = None,
        width: Optional[int] = None,
        height: Optional[int] = None,
        duration: Optional[int] = None,
        thumbnail: Optional[Any] = None,
        latitude: Optional[float] = None,
        longitude: Optional[float] = None,
        horizontal_accuracy: Optional[float] = None,
        live_period: Optional[int] = None,
        heading: Optional[int] = None,
        proximity_alert_radius: Optional[float] = None,
        title: Optional[str] = None,
        is_open: Optional[bool] = None,
        performer: Optional[str] = None,
        blocks: Optional[List['InputRichBlock']] = None,
        thinking_duration: Optional[int] = None,
        mathematical_expression: Optional[str] = None,
        mathematical_expression_language: Optional[str] = None,
        name: Optional[str] = None,
        preformatted_content: Optional[str] = None,
        preformatted_language: Optional[str] = None,
        # API 10.2 block fields
        size: Optional[int] = None,
        language: Optional[str] = None,
        expression: Optional[str] = None,
        summary: Optional[str] = None,
        is_bordered: Optional[bool] = None,
        is_striped: Optional[bool] = None,
        credit: Optional[Union['InputRichText', Dict]] = None,
        location: Optional[Any] = None,
        zoom: Optional[int] = None,
        animation: Optional[Any] = None,
        audio: Optional[Any] = None,
        photo: Optional[Any] = None,
        video: Optional[Any] = None,
        voice_note: Optional[Any] = None,
    ):
        self.type = type
        self.text = text
        self.children = children
        self.caption = caption
        self.cells = cells
        self.items = items
        self.file_id = file_id
        self.width = width
        self.height = height
        self.duration = duration
        self.thumbnail = thumbnail
        self.latitude = latitude
        self.longitude = longitude
        self.horizontal_accuracy = horizontal_accuracy
        self.live_period = live_period
        self.heading = heading
        self.proximity_alert_radius = proximity_alert_radius
        self.title = title
        self.is_open = is_open
        self.performer = performer
        self.blocks = blocks
        self.thinking_duration = thinking_duration
        self.mathematical_expression = mathematical_expression
        self.mathematical_expression_language = mathematical_expression_language
        self.name = name
        self.preformatted_content = preformatted_content
        self.preformatted_language = preformatted_language
        self.size = size
        self.language = language
        self.expression = expression
        self.summary = summary
        self.is_bordered = is_bordered
        self.is_striped = is_striped
        self.credit = credit
        self.location = location
        self.zoom = zoom
        self.animation = animation
        self.audio = audio
        self.photo = photo
        self.video = video
        self.voice_note = voice_note

    def to_dict(self) -> Dict[str, Any]:
        data = {'type': self.type}
        if self.text is not None:
            data['text'] = self.text.to_dict() if hasattr(self.text, 'to_dict') else self.text
        if self.children:
            data['children'] = [c.to_dict() if hasattr(c, 'to_dict') else c for c in self.children]
        if self.caption is not None:
            data['caption'] = self.caption.to_dict() if hasattr(self.caption, 'to_dict') else self.caption
        if self.cells:
            data['cells'] = [[c.to_dict() if hasattr(c, 'to_dict') else c for c in row] for row in self.cells]
        if self.items:
            data['items'] = [i.to_dict() if hasattr(i, 'to_dict') else i for i in self.items]
        for attr in ['file_id', 'width', 'height', 'duration', 'thumbnail',
                     'latitude', 'longitude', 'horizontal_accuracy', 'live_period',
                     'heading', 'proximity_alert_radius', 'title', 'is_open', 'performer',
                     'thinking_duration', 'mathematical_expression',
                     'mathematical_expression_language', 'name',
                     'preformatted_content', 'preformatted_language',
                     'size', 'language', 'expression', 'summary',
                     'is_bordered', 'is_striped', 'zoom']:
            val = getattr(self, attr)
            if val is not None:
                data[attr] = val
        for attr in ['credit', 'location', 'animation', 'audio', 'photo', 'video', 'voice_note']:
            val = getattr(self, attr)
            if val is not None:
                data[attr] = val.to_dict() if hasattr(val, 'to_dict') else val
        if self.blocks:
            data['blocks'] = [b.to_dict() if hasattr(b, 'to_dict') else b for b in self.blocks]
        return data


class InputRichBlockCaption:
    def __init__(
        self,
        text: Union['InputRichText', Dict],
        entities: Optional[List['InputRichText']] = None,
        position: Optional[str] = None
    ):
        self.text = text
        self.entities = entities
        self.position = position

    def to_dict(self) -> Dict[str, Any]:
        data = {'text': self.text.to_dict() if hasattr(self.text, 'to_dict') else self.text}
        if self.entities:
            data['entities'] = [e.to_dict() if hasattr(e, 'to_dict') else e for e in self.entities]
        if self.position is not None:
            data['position'] = self.position
        return data


class InputRichBlockTableCell:
    def __init__(
        self,
        text: Optional[Union['InputRichText', Dict]] = None,
        header: Optional[bool] = None,
        colspan: Optional[int] = None,
        rowspan: Optional[int] = None,
        align: Optional[str] = None
    ):
        self.text = text
        self.header = header
        self.colspan = colspan
        self.rowspan = rowspan
        self.align = align

    def to_dict(self) -> Dict[str, Any]:
        data = {}
        if self.text is not None:
            data['text'] = self.text.to_dict() if hasattr(self.text, 'to_dict') else self.text
        if self.header is not None:
            data['header'] = self.header
        if self.colspan is not None:
            data['colspan'] = self.colspan
        if self.rowspan is not None:
            data['rowspan'] = self.rowspan
        if self.align is not None:
            data['align'] = self.align
        return data


class InputRichBlockListItem:
    """
    Represents an item in a list to be sent (API 10.2).
    """
    def __init__(
        self,
        blocks: Optional[List[Union['InputRichBlock', Dict]]] = None,
        has_checkbox: Optional[bool] = None,
        is_checked: Optional[bool] = None,
        value: Optional[int] = None,
        type: Optional[str] = None,
        # Backward compatibility fields (older API 10.1)
        text: Optional[Union['InputRichText', Dict]] = None,
        children: Optional[List[Union['InputRichBlock', Dict]]] = None,
        num: Optional[int] = None
    ):
        self.blocks = blocks if blocks is not None else children
        self.has_checkbox = has_checkbox
        self.is_checked = is_checked
        self.value = value
        self.type = type
        self.text = text
        self.children = children
        self.num = num

    def to_dict(self) -> Dict[str, Any]:
        data = {}
        blocks = self.blocks if self.blocks is not None else self.children
        if blocks:
            data['blocks'] = [b.to_dict() if hasattr(b, 'to_dict') else b for b in blocks]
        if self.has_checkbox is not None:
            data['has_checkbox'] = self.has_checkbox
        if self.is_checked is not None:
            data['is_checked'] = self.is_checked
        if self.value is not None:
            data['value'] = self.value
        if self.type is not None:
            data['type'] = self.type
        if self.text is not None:
            data['text'] = self.text.to_dict() if hasattr(self.text, 'to_dict') else self.text
        if self.num is not None:
            data['num'] = self.num
        return data


class InputRichMessage:
    """
    Describes a rich message to send (API 10.1/10.2).
    """
    def __init__(
        self,
        blocks: Optional[List[Union['InputRichBlock', Dict]]] = None,
        html: Optional[str] = None,
        markdown: Optional[str] = None,
        media: Optional[List[Union['InputRichMessageMedia', Dict]]] = None,
        is_rtl: Optional[bool] = None,
        skip_entity_detection: Optional[bool] = None,
        caption: Optional[Union['InputRichBlockCaption', Dict]] = None
    ):
        self.blocks = blocks
        self.html = html
        self.markdown = markdown
        self.media = media
        self.is_rtl = is_rtl
        self.skip_entity_detection = skip_entity_detection
        self.caption = caption

    def to_dict(self) -> Dict[str, Any]:
        data = {}
        if self.blocks:
            data['blocks'] = [
                b.to_dict() if hasattr(b, 'to_dict') else b for b in self.blocks
            ]
        if self.html is not None:
            data['html'] = self.html
        if self.markdown is not None:
            data['markdown'] = self.markdown
        if self.media:
            data['media'] = [
                m.to_dict() if hasattr(m, 'to_dict') else m for m in self.media
            ]
        if self.is_rtl is not None:
            data['is_rtl'] = self.is_rtl
        if self.skip_entity_detection is not None:
            data['skip_entity_detection'] = self.skip_entity_detection
        if self.caption is not None:
            data['caption'] = self.caption.to_dict() if hasattr(self.caption, 'to_dict') else self.caption
        return data


class InputRichMessageContent:
    def __init__(self, rich_message: Union['InputRichMessage', Dict]):
        self.rich_message = rich_message

    def to_dict(self) -> Dict[str, Any]:
        rm = self.rich_message
        return {
            'rich_message': rm.to_dict() if hasattr(rm, 'to_dict') else rm
        }


# ==================== API 10.2: Media for rich messages ====================

class InputRichMessageMedia:
    """
    Explicitly specifies media used in markdown or html formatting when
    sending a rich message (API 10.2).

    The media is referenced via tg://photo?id=, tg://video?id=,
    tg://audio?id= links.
    """
    def __init__(
        self,
        id: str,
        media: Union['InputMediaVoiceNote', Dict, Any]
    ):
        self.id = id
        self.media = media

    def to_dict(self) -> Dict[str, Any]:
        data = {'id': self.id}
        if self.media is not None:
            data['media'] = self.media.to_dict() if hasattr(self.media, 'to_dict') else self.media
        return data


class InputMediaVoiceNote:
    """
    Represents a voice message to be sent (API 10.2).
    """
    def __init__(
        self,
        media: str,
        caption: Optional[str] = None,
        parse_mode: Optional[str] = None,
        caption_entities: Optional[List[Any]] = None,
        duration: Optional[int] = None,
        type: str = 'voice_note'
    ):
        self.type = type
        self.media = media
        self.caption = caption
        self.parse_mode = parse_mode
        self.caption_entities = caption_entities
        self.duration = duration

    def to_dict(self) -> Dict[str, Any]:
        data = {'type': self.type, 'media': self.media}
        if self.caption is not None:
            data['caption'] = self.caption
        if self.parse_mode is not None:
            data['parse_mode'] = self.parse_mode
        if self.caption_entities:
            data['caption_entities'] = [e.to_dict() if hasattr(e, 'to_dict') else e for e in self.caption_entities]
        if self.duration is not None:
            data['duration'] = self.duration
        return data


# ==================== API 10.2: InputRichBlock subtypes ====================

class InputRichBlockParagraph(InputRichBlock):
    """A paragraph block to be sent (type: 'paragraph')."""

    def __init__(
        self,
        text: Optional[Union['InputRichText', Dict]] = None
    ):
        super().__init__(type='paragraph', text=text)


class InputRichBlockSectionHeading(InputRichBlock):
    """A section heading block to be sent (type: 'heading')."""

    def __init__(
        self,
        text: Optional[Union['InputRichText', Dict]] = None,
        size: Optional[int] = None
    ):
        super().__init__(type='heading', text=text, size=size)


class InputRichBlockPreformatted(InputRichBlock):
    """A preformatted block to be sent (type: 'pre')."""

    def __init__(
        self,
        text: Optional[Union['InputRichText', Dict]] = None,
        language: Optional[str] = None
    ):
        super().__init__(type='pre', text=text, language=language)


class InputRichBlockFooter(InputRichBlock):
    """A footer block to be sent (type: 'footer')."""

    def __init__(
        self,
        text: Optional[Union['InputRichText', Dict]] = None
    ):
        super().__init__(type='footer', text=text)


class InputRichBlockDivider(InputRichBlock):
    """A divider block to be sent (type: 'divider')."""

    def __init__(self):
        super().__init__(type='divider')


class InputRichBlockMathematicalExpression(InputRichBlock):
    """A mathematical expression block to be sent (type: 'mathematical_expression')."""

    def __init__(
        self,
        expression: Optional[str] = None,
        language: Optional[str] = None
    ):
        super().__init__(
            type='mathematical_expression',
            expression=expression,
            language=language
        )


class InputRichBlockAnchor(InputRichBlock):
    """An anchor block to be sent (type: 'anchor')."""

    def __init__(
        self,
        name: Optional[str] = None
    ):
        super().__init__(type='anchor', name=name)


class InputRichBlockList(InputRichBlock):
    """A list block to be sent (type: 'list')."""

    def __init__(
        self,
        items: Optional[List[Union['InputRichBlockListItem', Dict]]] = None
    ):
        super().__init__(type='list', items=items)


class InputRichBlockBlockQuotation(InputRichBlock):
    """A block quotation block to be sent (type: 'blockquote')."""

    def __init__(
        self,
        blocks: Optional[List[Union['InputRichBlock', Dict]]] = None,
        credit: Optional[Union['InputRichText', Dict]] = None
    ):
        super().__init__(type='blockquote', blocks=blocks, credit=credit)


class InputRichBlockPullQuotation(InputRichBlock):
    """A pull quotation block to be sent (type: 'pullquote')."""

    def __init__(
        self,
        text: Optional[Union['InputRichText', Dict]] = None,
        credit: Optional[Union['InputRichText', Dict]] = None
    ):
        super().__init__(type='pullquote', text=text, credit=credit)


class InputRichBlockCollage(InputRichBlock):
    """A collage block to be sent (type: 'collage')."""

    def __init__(
        self,
        blocks: Optional[List[Union['InputRichBlock', Dict]]] = None,
        caption: Optional[Union['InputRichBlockCaption', Dict]] = None
    ):
        super().__init__(type='collage', blocks=blocks, caption=caption)


class InputRichBlockSlideshow(InputRichBlock):
    """A slideshow block to be sent (type: 'slideshow')."""

    def __init__(
        self,
        blocks: Optional[List[Union['InputRichBlock', Dict]]] = None,
        caption: Optional[Union['InputRichBlockCaption', Dict]] = None
    ):
        super().__init__(type='slideshow', blocks=blocks, caption=caption)


class InputRichBlockTable(InputRichBlock):
    """A table block to be sent (type: 'table')."""

    def __init__(
        self,
        cells: Optional[List[List[Union['InputRichBlockTableCell', Dict]]]] = None,
        is_bordered: Optional[bool] = None,
        is_striped: Optional[bool] = None,
        caption: Optional[Union['InputRichText', Dict]] = None
    ):
        super().__init__(
            type='table',
            cells=cells,
            is_bordered=is_bordered,
            is_striped=is_striped,
            caption=caption
        )


class InputRichBlockDetails(InputRichBlock):
    """A details block to be sent (type: 'details')."""

    def __init__(
        self,
        summary: Optional[str] = None,
        blocks: Optional[List[Union['InputRichBlock', Dict]]] = None,
        is_open: Optional[bool] = None
    ):
        super().__init__(
            type='details',
            summary=summary,
            blocks=blocks,
            is_open=is_open
        )


class InputRichBlockMap(InputRichBlock):
    """A map block to be sent (type: 'map')."""

    def __init__(
        self,
        location: Optional[Any] = None,
        zoom: Optional[int] = None,
        width: Optional[int] = None,
        height: Optional[int] = None,
        caption: Optional[Union['InputRichBlockCaption', Dict]] = None
    ):
        super().__init__(
            type='map',
            location=location,
            zoom=zoom,
            width=width,
            height=height,
            caption=caption
        )


class InputRichBlockAnimation(InputRichBlock):
    """An animation block to be sent (type: 'animation')."""

    def __init__(
        self,
        animation: Optional[Any] = None,
        caption: Optional[Union['InputRichBlockCaption', Dict]] = None
    ):
        super().__init__(type='animation', animation=animation, caption=caption)


class InputRichBlockAudio(InputRichBlock):
    """An audio block to be sent (type: 'audio')."""

    def __init__(
        self,
        audio: Optional[Any] = None,
        caption: Optional[Union['InputRichBlockCaption', Dict]] = None
    ):
        super().__init__(type='audio', audio=audio, caption=caption)


class InputRichBlockPhoto(InputRichBlock):
    """A photo block to be sent (type: 'photo')."""

    def __init__(
        self,
        photo: Optional[Any] = None,
        caption: Optional[Union['InputRichBlockCaption', Dict]] = None
    ):
        super().__init__(type='photo', photo=photo, caption=caption)


class InputRichBlockVideo(InputRichBlock):
    """A video block to be sent (type: 'video')."""

    def __init__(
        self,
        video: Optional[Any] = None,
        caption: Optional[Union['InputRichBlockCaption', Dict]] = None
    ):
        super().__init__(type='video', video=video, caption=caption)


class InputRichBlockVoiceNote(InputRichBlock):
    """A voice note block to be sent (type: 'voice_note')."""

    def __init__(
        self,
        voice_note: Optional[Any] = None,
        caption: Optional[Union['InputRichBlockCaption', Dict]] = None
    ):
        super().__init__(type='voice_note', voice_note=voice_note, caption=caption)


class InputRichBlockThinking(InputRichBlock):
    """A thinking block to be sent (type: 'thinking')."""

    def __init__(
        self,
        text: Optional[Union['InputRichText', Dict]] = None,
        thinking_duration: Optional[int] = None
    ):
        super().__init__(type='thinking', text=text, thinking_duration=thinking_duration)
