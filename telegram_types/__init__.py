from .base import File
from .user import User, Chat, ChatPhoto, ChatPermissions, ChatLocation
from .message import Message, MessageEntity, MessageAutoDeleteTimerChanged, ReplyParameters
from .media import (
    PhotoSize, Animation, Audio, Document, Video, VideoNote, Voice,
    Sticker, MaskPosition
)
from .inline import InlineQuery, ChosenInlineResult, CallbackQuery
from .payments import (
    Invoice, SuccessfulPayment, OrderInfo, ShippingAddress,
    ShippingQuery, PreCheckoutQuery
)
from .passport import (
    PassportData, EncryptedPassportElement, PassportFile,
    EncryptedCredentials
)
from .misc import Contact, Dice, Location, Venue, Poll, PollOption, Game
from .chat_member import ChatMemberUpdated, ChatMember, ChatMemberRestricted, ChatInviteLink, ChatJoinRequest, ChatFullInfo
from .video_chat import (
    VideoChatScheduled, VideoChatStarted, VideoChatEnded,
    VideoChatParticipantsInvited
)
from .web_app import WebAppData
from .proximity import ProximityAlertTriggered
from .poll_answer import PollAnswer
from .update import Update
from .inline_query_results import (
    InlineQueryResult, InlineQueryResultArticle, InlineQueryResultPhoto,
    InlineQueryResultVideo, InlineQueryResultAudio, InlineQueryResultDocument,
    InlineQueryResultGif, InlineQueryResultLocation,
    InlineQueryResultCachedPhoto, InlineQueryResultCachedGif,
    InlineQueryResultCachedMpeg4Gif, InlineQueryResultCachedSticker,
    InlineQueryResultCachedDocument, InlineQueryResultCachedVideo,
    InlineQueryResultCachedAudio, InlineQueryResultCachedVoice,
    InlineQueryResultContact, InlineQueryResultVenue, InlineQueryResultVoice,
    InlineQueryResultGame, InlineQueryResultMpeg4Gif,
    InputTextMessageContent, answer_inline_query,
)
from .new_types import (
    BotCommand, BotCommandScope,
    LabeledPrice, ShippingOption, StarTransaction, StarTransactions,
    GameHighScore,
    ForumTopic, ForumTopicCreated, ForumTopicClosed, ForumTopicEdited,
    ForumTopicReopened, GeneralForumTopicHidden, GeneralForumTopicUnhidden,
    MenuButton,
    StickerSet, ReactionType, ReactionCount, MessageReactionUpdated,
    MessageReactionCountUpdated,
    BusinessConnection, BusinessMessagesDeleted, BusinessIntro,
    Gift, Gifts, GiftBackground, GiftWallpaper, ChatAvailableReactions,
    # API 9.6
    ManagedBotCreated, ManagedBotUpdated, ManagedBotInfo,
    KeyboardButtonRequestManagedBot, PreparedKeyboardButton,
    PollOptionExtended, PollExtended, PollOptionAdded, PollOptionDeleted,
    PollAnswerExtended,
    PaidMedia, PaidMediaPhoto, PaidMediaVideo, PaidMediaInfo,
    ChatInviteLink, ChatPermissions, ChatAdministratorRights,
    # API 10.0
    SentGuestMessage, PollMedia, InputPollMedia, InputPollOptionMedia, InputPollOption,
    LivePhoto, InputMediaLivePhoto, InputMediaSticker, InputMediaLocation, InputMediaVenue,
    PaidMediaLivePhoto, InputPaidMediaLivePhoto,
    ExternalReplyInfo, BotAccessSettings,
    # API 10.1
    Link, InputMediaLink,
    # API 10.2
    Community, CommunityChatAdded, CommunityChatRemoved, BotSubscriptionUpdated
)
from .chat_member import ChatMemberUpdated, ChatMember, ChatMemberRestricted, ChatInviteLink, ChatJoinRequest, ChatFullInfo
from .rich_messages import (
    RichText, RichBlock, RichBlockCaption, RichBlockTableCell, RichBlockListItem,
    RichMessage,
    InputRichText, InputRichBlock, InputRichBlockCaption,
    InputRichBlockTableCell, InputRichBlockListItem,
    InputRichMessage, InputRichMessageContent,
    # API 10.2
    InputRichMessageMedia, InputMediaVoiceNote,
    InputRichBlockParagraph, InputRichBlockSectionHeading,
    InputRichBlockPreformatted, InputRichBlockFooter, InputRichBlockDivider,
    InputRichBlockMathematicalExpression, InputRichBlockAnchor, InputRichBlockList,
    InputRichBlockBlockQuotation, InputRichBlockPullQuotation,
    InputRichBlockCollage, InputRichBlockSlideshow, InputRichBlockTable,
    InputRichBlockDetails, InputRichBlockMap, InputRichBlockAnimation,
    InputRichBlockAudio, InputRichBlockPhoto, InputRichBlockVideo,
    InputRichBlockVoiceNote, InputRichBlockThinking
)

__all__ = [
    # Base
    'File',

    # User & Chat
    'User', 'Chat', 'ChatPhoto', 'ChatPermissions', 'ChatLocation',

    # Message
    'Message', 'MessageEntity', 'MessageAutoDeleteTimerChanged', 'ReplyParameters',

    # Media
    'PhotoSize', 'Animation', 'Audio', 'Document', 'Video',
    'VideoNote', 'Voice', 'Sticker', 'MaskPosition',

    # Inline
    'InlineQuery', 'ChosenInlineResult', 'CallbackQuery',

    # Payments
    'Invoice', 'SuccessfulPayment', 'OrderInfo', 'ShippingAddress',
    'ShippingQuery', 'PreCheckoutQuery',

    # Passport
    'PassportData', 'EncryptedPassportElement', 'PassportFile',
    'EncryptedCredentials',

    # Misc
    'Contact', 'Dice', 'Location', 'Venue', 'Poll', 'PollOption', 'Game',

    # Chat Member
    'ChatMemberUpdated', 'ChatMember', 'ChatMemberRestricted', 'ChatInviteLink', 'ChatJoinRequest',

    # Video Chat
    'VideoChatScheduled', 'VideoChatStarted', 'VideoChatEnded',
    'VideoChatParticipantsInvited',

    # Web App
    'WebAppData',

    # Proximity
    'ProximityAlertTriggered',

    # Poll Answer
    'PollAnswer',

    # Update
    'Update',

    # InlineQuery Results
    'InlineQueryResult', 'InlineQueryResultArticle', 'InlineQueryResultPhoto',
    'InlineQueryResultVideo', 'InlineQueryResultAudio', 'InlineQueryResultDocument',
    'InlineQueryResultGif', 'InlineQueryResultLocation',
    'InlineQueryResultCachedPhoto', 'InlineQueryResultCachedGif',
    'InlineQueryResultCachedMpeg4Gif', 'InlineQueryResultCachedSticker',
    'InlineQueryResultCachedDocument', 'InlineQueryResultCachedVideo',
    'InlineQueryResultCachedAudio', 'InlineQueryResultCachedVoice',
    'InlineQueryResultContact', 'InlineQueryResultVenue', 'InlineQueryResultVoice',
    'InlineQueryResultGame', 'InlineQueryResultMpeg4Gif',
    'InputTextMessageContent', 'answer_inline_query',

    # New API 9.5+ types
    'BotCommand', 'BotCommandScope',
    'LabeledPrice', 'ShippingOption', 'StarTransaction', 'StarTransactions',
    'GameHighScore',
    'ForumTopic', 'ForumTopicCreated', 'ForumTopicClosed', 'ForumTopicEdited',
    'ForumTopicReopened', 'GeneralForumTopicHidden', 'GeneralForumTopicUnhidden',
    'MenuButton',
    'StickerSet', 'ReactionType', 'ReactionCount', 'MessageReactionUpdated',
    'MessageReactionCountUpdated',
    'BusinessConnection', 'BusinessMessagesDeleted', 'BusinessIntro',
    'Gift', 'Gifts', 'GiftBackground', 'GiftWallpaper', 'ChatAvailableReactions',
    
    # API 9.6
    'ManagedBotCreated', 'ManagedBotUpdated', 'ManagedBotInfo',
    'KeyboardButtonRequestManagedBot', 'PreparedKeyboardButton',
    'PollOptionExtended', 'PollExtended', 'PollOptionAdded', 'PollOptionDeleted',
    'PollAnswerExtended',
    'PaidMedia', 'PaidMediaPhoto', 'PaidMediaVideo', 'PaidMediaInfo',
    'ChatInviteLink', 'ChatAdministratorRights',
    # API 10.0
    'SentGuestMessage', 'PollMedia', 'InputPollMedia', 'InputPollOptionMedia', 'InputPollOption',
    'LivePhoto', 'InputMediaLivePhoto', 'InputMediaSticker', 'InputMediaLocation', 'InputMediaVenue',
    'PaidMediaLivePhoto', 'InputPaidMediaLivePhoto',
    'ExternalReplyInfo', 'BotAccessSettings',
    # API 10.1
    'Link', 'InputMediaLink',
    'RichText', 'RichBlock', 'RichBlockCaption', 'RichBlockTableCell', 'RichBlockListItem',
    'RichMessage',
    'InputRichText', 'InputRichBlock', 'InputRichBlockCaption',
    'InputRichBlockTableCell', 'InputRichBlockListItem',
    'InputRichMessage', 'InputRichMessageContent',
    # API 10.2
    'InputRichMessageMedia', 'InputMediaVoiceNote',
    'InputRichBlockParagraph', 'InputRichBlockSectionHeading',
    'InputRichBlockPreformatted', 'InputRichBlockFooter', 'InputRichBlockDivider',
    'InputRichBlockMathematicalExpression', 'InputRichBlockAnchor', 'InputRichBlockList',
    'InputRichBlockBlockQuotation', 'InputRichBlockPullQuotation',
    'InputRichBlockCollage', 'InputRichBlockSlideshow', 'InputRichBlockTable',
    'InputRichBlockDetails', 'InputRichBlockMap', 'InputRichBlockAnimation',
    'InputRichBlockAudio', 'InputRichBlockPhoto', 'InputRichBlockVideo',
    'InputRichBlockVoiceNote', 'InputRichBlockThinking',
    'Community', 'CommunityChatAdded', 'CommunityChatRemoved', 'BotSubscriptionUpdated',
    'ChatFullInfo'
]