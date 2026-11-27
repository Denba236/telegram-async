# Changelog

## July 14, 2026 — Bot API 10.2

### Rich Messages

- Added the class `InputRichMessageMedia`, which represents a rich message media to send.
- Added the field `media` to the class `InputRichMessage`.
- Added the class `InputMediaVoiceNote`, allowed to be used as a rich message media.
- Added the classes `InputRichBlockParagraph`, `InputRichBlockSectionHeading`, `InputRichBlockPreformatted`, `InputRichBlockFooter`, `InputRichBlockDivider`, `InputRichBlockMathematicalExpression`, `InputRichBlockAnchor`, `InputRichBlockList`, `InputRichBlockBlockQuotation`, `InputRichBlockPullQuotation`, `InputRichBlockCollage`, `InputRichBlockSlideshow`, `InputRichBlockTable`, `InputRichBlockDetails`, `InputRichBlockMap`, `InputRichBlockAnimation`, `InputRichBlockAudio`, `InputRichBlockPhoto`, `InputRichBlockVideo`, `InputRichBlockVoiceNote` and `InputRichBlockThinking`, which represent different types of blocks to send.
- Added the fields `size`, `language`, `expression`, `summary`, `is_bordered`, `is_striped`, `credit`, `location`, `zoom`, `animation`, `audio`, `photo`, `video` and `voice_note` to the class `InputRichBlock`.
- Added the fields `blocks`, `has_checkbox`, `is_checked`, `value` and `type` to the class `InputRichBlockListItem` (the previous `text`, `children` and `num` fields are kept for backward compatibility).

### Ephemeral Messages

- Added the field `is_ephemeral` to the class `BotCommand`.
- Added the fields `receiver_user` and `ephemeral_message_id` to the class `Message`.
- Added the parameters `receiver_user_id` and `callback_query_id` to the methods `sendMessage`, `sendPhoto`, `sendDocument`, `sendAudio`, `sendVideo`, `sendAnimation`, `sendVoice`, `sendVideoNote`, `sendLocation`, `sendVenue`, `sendContact`, `sendSticker` and `sendLivePhoto`.
- Added the field `ephemeral_message_id` to the class `ReplyParameters`.
- Added the methods `editEphemeralMessageText`, `editEphemeralMessageMedia`, `editEphemeralMessageCaption`, `editEphemeralMessageReplyMarkup` and `deleteEphemeralMessage`.

### Communities

- Added the class `Community`, representing a community.
- Added the classes `CommunityChatAdded` and `CommunityChatRemoved`, which represent a chat being added to or removed from a community.
- Added the fields `community_chat_added` and `community_chat_removed` to the class `Message`.
- Added the field `community` to the class `ChatFullInfo`.

### Subscription Payments

- Added the class `BotSubscriptionUpdated`, which represents a change in the state of a payment subscription.
- Added the field `subscription` to the class `Update`.
- Added the `subscription` handler to the `Router`.

---

## June 11, 2026 — Bot API 10.1

### Rich Messages

- Added support for Rich Messages, allowing bots to send highly structured text and stream AI-generated replies with seamless rich formatting.
- Added the classes `RichTextBold`, `RichTextItalic`, `RichTextUnderline`, `RichTextStrikethrough`, `RichTextSpoiler`, `RichTextDateTime`, `RichTextTextMention`, `RichTextSubscript`, `RichTextSuperscript`, `RichTextMarked`, `RichTextCode`, `RichTextCustomEmoji`, `RichTextMathematicalExpression`, `RichTextUrl`, `RichTextEmailAddress`, `RichTextPhoneNumber`, `RichTextBankCardNumber`, `RichTextMention`, `RichTextHashtag`, `RichTextCashtag`, `RichTextBotCommand`, `RichTextAnchor`, `RichTextAnchorLink`, `RichTextReference` and `RichTextReferenceLink`, which represent different types of rich formatted text.
- Added the class `RichText`, which represents rich formatted text.
- Added the class `RichBlockCaption`, which represents the caption of a rich formatted text.
- Added the class `RichBlockTableCell`, which represents a cell in a table.
- Added the class `RichBlockListItem`, which represents an item in a list.
- Added the classes `RichBlockParagraph`, `RichBlockSectionHeading`, `RichBlockPreformatted`, `RichBlockFooter`, `RichBlockDivider`, `RichBlockMathematicalExpression`, `RichBlockAnchor`, `RichBlockList`, `RichBlockBlockQuotation`, `RichBlockPullQuotation`, `RichBlockCollage`, `RichBlockSlideshow`, `RichBlockTable`, `RichBlockDetails`, `RichBlockMap`, `RichBlockAnimation`, `RichBlockAudio`, `RichBlockPhoto`, `RichBlockVideo`, `RichBlockVoiceNote` and `RichBlockThinking`, which represent different types of blocks in a rich formatted message.
- Added the class `RichBlock`, which represents a block in a rich formatted message.
- Added the class `RichMessage`, which represents a rich formatted message.
- Added the field `rich_message` to the class `Message`.
- Added the class `InputRichMessage`, describing a rich message to send.
- Added the class `InputRichMessageContent` and allowed it to be used as `InputMessageContent` in results of inline, guest, and Web App queries.
- Added the method `sendRichMessage`, allowing bots to send rich messages.
- Added the method `sendRichMessageDraft`, allowing bots to stream partial rich messages.
- Added the parameter `rich_message` to the method `editMessageText`, allowing bots to edit rich messages.

### Join Request Queries

- Added the field `supports_join_request_queries` to the class `User`.
- Added the field `guard_bot` to the class `ChatFullInfo`.
- Added the field `query_id` to the class `ChatJoinRequest`.
- Added the method `answerChatJoinRequestQuery`.
- Added the method `sendChatJoinRequestWebApp`.

### Polls

- Added the class `Link` and the field `link` to the class `PollMedia`.
- Added the class `InputMediaLink` and allowed it to be used as `InputPollOptionMedia`.

---

## May 8, 2026 — Bot API 10.0

### Guest Mode

- Introduced support for guest mode, allowing bots to receive certain messages and issue replies within chats they are not a member of.
- Added the field `supports_guest_queries` to the class `User`.
- Added the fields `guest_bot_caller_user` and `guest_bot_caller_chat` to the class `Message`.
- Added the field `guest_query_id` to the class `Message`.
- Added the field `guest_message` to the class `Update`.
- Added the class `SentGuestMessage` and the method `answerGuestQuery`.

### Chat Management

- Added the field `can_react_to_messages` to the classes `ChatMemberRestricted` and `ChatPermissions`.
- Added the parameter `return_bots` to the method `getChatAdministrators`.
- Added the method `deleteAllMessageReactions`.
- Added the method `deleteMessageReaction`.
- Added the ability to see certain messages sent by other bots in groups.

### Polls

- Added the classes `InputMediaSticker`, `InputMediaLocation`, and `InputMediaVenue`.
- Added the class `PollMedia`, representing a media in a poll.
- Added the field `media` to the class `Poll`, allowing bots to see media in polls.
- Added the field `explanation_media` to the class `Poll`, allowing bots to see media in quiz explanations.
- Added the field `media` to the class `PollOption`, allowing bots to see media in poll options.
- Added the class `InputPollMedia` and the parameters `media` and `explanation_media` to the method `sendPoll`, allowing bots to add media to polls.
- Added the class `InputPollOptionMedia` and the field `media` to the class `InputPollOption`, allowing bots to add media to poll options.
- Added the field `members_only` to the class `Poll`.
- Added the parameter `members_only` to the method `sendPoll`.
- Added the field `country_codes` to the class `Poll`.
- Added the parameter `country_codes` to the method `sendPoll`.
- Decreased the minimum number of poll options from 2 to 1.

### Live Photos

- Added the class `LivePhoto`, which represents a photo with a short video.
- Added the class `InputMediaLivePhoto`.
- Added the field `live_photo` to the classes `Message` and `ExternalReplyInfo`.
- Added the method `sendLivePhoto`, allowing bots to send live photos.
- Added the class `PaidMediaLivePhoto`, which describes a paid media with a live photo.
- Added the class `InputPaidMediaLivePhoto`, allowing bots to send live photos as paid media.
- Allowed to use live photos in `sendMediaGroup` and `editMessageMedia`.

### General

- Allowed Business Bots to manage user accounts without a Telegram Premium subscription.
- Added the ability to send messages to other bots via username if both bots enabled bot-to-bot communication.
- Added the ability to reply to other bots from a business bot if the business bot enabled bot-to-bot communication.
- Allowed bots to pass an empty text in the method `sendMessageDraft`.
- Added the class `BotAccessSettings` and the method `getManagedBotAccessSettings`.
- Added the method `setManagedBotAccessSettings`.
- Added the method `getUserPersonalChatMessages`.

---

## April 3, 2026 — Bot API 9.6

### Managed Bots

- Added the field `can_manage_bots` to the class `User`.
- Added the class `KeyboardButtonRequestManagedBot` and the field `request_managed_bot` to the class `KeyboardButton`.
- Added the class `ManagedBotCreated` and the field `managed_bot_created` to the class `Message`.
- Added updates about the creation of managed bots and the change of their token, represented by the class `ManagedBotUpdated` and the field `managed_bot` in the class `Update`.
- Added the methods `getManagedBotToken` and `replaceManagedBotToken`.
- Added the class `PreparedKeyboardButton` and the method `savePreparedKeyboardButton`, allowing bots to request users, chats and managed bots from Mini Apps.
- Added the method `requestChat` to the class `WebApp`.
- Added support for `https://t.me/newbot/{manager_bot_username}/{suggested_bot_username}[?name={suggested_bot_name}]` links, allowing bots to request the creation of a managed bot via a link.

### Polls

- Added support for quizzes with multiple correct answers.
- Replaced the field `correct_option_id` with the field `correct_option_ids` in the class `Poll`.
- Replaced the parameter `correct_option_id` with the parameter `correct_option_ids` in the method `sendPoll`.
- Allowed to pass `allows_multiple_answers` for quizzes in the method `sendPoll`.
- Increased the maximum time for automatic poll closure to 2628000 seconds.
- Added the field `allows_revoting` to the class `Poll`.
- Added the parameter `allows_revoting` to the method `sendPoll`.
- Added the parameter `shuffle_options` to the method `sendPoll`.
- Added the parameter `allow_adding_options` to the method `sendPoll`.
- Added the parameter `hide_results_until_closes` to the method `sendPoll`.
- Added the fields `description` and `description_entities` to the class `Poll`.
- Added the parameters `description`, `description_parse_mode`, and `description_entities` to the method `sendPoll`.
- Added the field `persistent_id` to the class `PollOption`, representing a persistent identifier for the option.
- Added the field `option_persistent_ids` to the class `PollAnswer`.
- Added the fields `added_by_user` and `added_by_chat` to the class `PollOption`, denoting the user and the chat which added the option.
- Added the field `addition_date` to the class `PollOption`, describing the date when the option was added.
- Added the class `PollOptionAdded` and the field `poll_option_added` to the class `Message`.
- Added the class `PollOptionDeleted` and the field `poll_option_deleted` to the class `Message`.
- Added the field `poll_option_id` to the class `ReplyParameters`, allowing bots to reply to a specific poll option.
- Added the field `reply_to_poll_option_id` to the class `Message`.
- Allowed "date_time" entities in checklist title, checklist task text, `TextQuote`, `ReplyParameters` quote, `sendGift`, and `giftPremiumSubscription`.
