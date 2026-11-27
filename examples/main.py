"""
Examples of new Telegram Bot API 9.5 features

New in API 9.5:
1. sendMessageDraft - stream message sending
2. setChatMemberTag - member tag management
3. can_manage_tags - new admin permission
4. sender_tag - message sender tag
5. icon_custom_emoji_id - custom emoji for buttons
"""

import asyncio
import os
from telegram_async import Bot, Dispatcher, Context
from telegram_async.dispatcher.router import Router
from telegram_async.keyboards import InlineKeyboardMarkup, InlineKeyboardButton
from telegram_async.keyboards import ReplyKeyboardMarkup, ReplyKeyboardButton

TOKEN = os.environ.get("BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")
bot = Bot(TOKEN)
dp = Dispatcher()
router = Router(name="api95_examples")

# =====================================================
# 1. sendMessageDraft - Stream message sending
# =====================================================
# New API 9.5 method for streaming partial message content
# during generation. Creates native "typing" indicator
# and dynamically updates text.

@router.command("stream")
async def stream_message_example(ctx: Context):
    """Example using sendMessageDraft for streaming messages"""

    import random
    draft_id = random.randint(1, 999999999)

    await ctx.client.send_message_draft(
        chat_id=ctx.chat_id,
        draft_id=draft_id,
        text="Generowanie odpowiedzi..."
    )

    await asyncio.sleep(1)
    await ctx.client.send_message_draft(
        chat_id=ctx.chat_id,
        draft_id=draft_id,
        text="Generowanie odpowiedzi... Gotowe! ✅"
    )

    await asyncio.sleep(1)
    await ctx.reply("Odpowiedź wygenerowana!")


@router.command("stream_progress")
async def progress_stream_example(ctx: Context):
    """Example with progress streaming mode"""

    import random
    draft_id = random.randint(1, 999999999)

    for i in range(0, 101, 25):
        await ctx.client.send_message_draft(
            chat_id=ctx.chat_id,
            draft_id=draft_id,
            text=f"Przetwarzanie: {i}%"
        )
        await asyncio.sleep(0.5)

    await ctx.reply("Zakończono! 🎉")


# =====================================================
# 2. setChatMemberTag - Member tag management
# =====================================================
# API 9.5 allows setting tags for group members
# Bot needs can_manage_tags permission

@router.command("set_tag")
async def set_member_tag(ctx: Context):
    """Example of setting a tag for a user"""

    # Potrzebujemy user_id i chat_id
    user_id = ctx.user_id
    chat_id = ctx.chat_id

    # Set tag for the user
    success = await ctx.client.set_chat_member_tag(
        chat_id=chat_id,
        user_id=user_id,
        tag="vip_member"  # 0-16 znaków, bez emoji
    )

    if success:
        await ctx.reply("✅ Tag set successfully!")
    else:
        await ctx.reply("❌ Failed to set tag")


@router.command("set_admin_tag")
async def set_custom_tag(ctx: Context):
    """Example with custom tag"""

    # Various tag examples
    tags = ["moderator", "helper", "vip", "newbie"]

    for tag in tags:
        # You can set different tags for different users
        await ctx.client.set_chat_member_tag(
            chat_id=ctx.chat_id,
            user_id=ctx.user_id,
            tag=tag
        )
        await asyncio.sleep(0.5)

    await ctx.reply(f"Przykładowe tagi: {', '.join(tags)}")


# =====================================================
# 3. promote_chat_member with can_manage_tags
# =====================================================
# New API 9.5 permission for tag management

@router.command("promote_with_tags")
async def promote_with_tag_management(ctx: Context):
    """Promote user with tag management permission"""

    user_id = ctx.user_id  # In real code, use a different user_id

    success = await ctx.client.promote_chat_member(
        chat_id=ctx.chat_id,
        user_id=user_id,
        can_manage_chat=True,
        can_delete_messages=True,
        can_restrict_members=True,
        can_invite_users=True,
        can_manage_tags=True,
        can_promote_members=False
    )

    if success:
        await ctx.reply("✅ User promoted with tag management permission!")
    else:
        await ctx.reply("❌ Failed to promote user")


# =====================================================
# 4. sender_tag - Message sender tag
# =====================================================
# API 9.5 adds sender_tag field to Message object

@router.message()
async def show_sender_tag(ctx: Context):
    """Shows sender_tag from message (if exists)"""

    # Check if message has sender_tag
    if hasattr(ctx.message, 'sender_tag') and ctx.message.sender_tag:
        await ctx.reply(f"🏷️ Sender tag: {ctx.message.sender_tag}")
    else:
        await ctx.reply("📝 This message has no sender tag")


# =====================================================
# 5. icon_custom_emoji_id - Custom emoji in buttons
# =====================================================
# API 9.5 allows adding custom emoji to buttons

@router.command("emoji_buttons")
async def custom_emoji_buttons(ctx: Context):
    """Example buttons with custom emoji (API 9.5)"""

    # InlineKeyboardButton z custom emoji
    inline_keyboard = InlineKeyboardMarkup.row(
        InlineKeyboardButton(
            text="🎯 Click me",
            callback_data="click_me",
            icon_custom_emoji_id="5368324170646659234"  # Custom emoji ID
        ),
        InlineKeyboardButton(
            text="⭐ Favorites",
            callback_data="favorite",
            icon_custom_emoji_id="5368324170646659235"
        )
    )

    await ctx.reply(
        "Buttons with custom emoji:",
        reply_markup=inline_keyboard
    )


@router.command("reply_emoji")
async def reply_keyboard_with_emoji(ctx: Context):
    """ReplyKeyboard with custom emoji (BottomButton API 9.5)"""

    # ReplyKeyboardButton with custom emoji
    keyboard = ReplyKeyboardMarkup()
    keyboard.add(
        "📊 Statystyki",
        "⚙️ Ustawienia"
    )

    # To add custom emoji, use ReplyKeyboardButton object
    keyboard_with_emoji = ReplyKeyboardMarkup(
        keyboard=[
            [
                ReplyKeyboardButton(
        text="🎮 Play",
                ),
                ReplyKeyboardButton(
                    text="🏆 Ranking",
                    icon_custom_emoji_id="5368324170646659241"
                )
            ]
        ],
        resize_keyboard=True
    )

    await ctx.reply(
        "Choose option:",
        reply_markup=keyboard_with_emoji
    )


# =====================================================
# 6. Composite Examples - Combined features
# =====================================================

@router.command("tagged_message")
async def send_tagged_message(ctx: Context):
    """Send message with tag and custom emoji button"""

    # First set the tag
    await ctx.client.set_chat_member_tag(
        chat_id=ctx.chat_id,
        user_id=ctx.user_id,
        tag="active_user"
    )

    # Then send message with emoji button
    keyboard = InlineKeyboardMarkup.row(
        InlineKeyboardButton(
            text="✨ Check your tag",
            callback_data="check_my_tag",
            icon_custom_emoji_id="5368324170646659250"
        )
    )

    await ctx.reply(
        "🏷️ Your tag has been set! Click the button to check.",
        reply_markup=keyboard
    )


@router.callback_query()
async def handle_tag_callback(ctx: Context):
    """Handle callback for checking tag"""

    if ctx.callback_query.data == "check_my_tag":
        # Get chat member info with tag
        chat_member = await ctx.client.get_chat_member(
            chat_id=ctx.chat_id,
            user_id=ctx.user_id
        )

        tag = chat_member.get('tag', 'no tag')

        await ctx.answer_callback(
                text=f"Your tag: {tag}",
            show_alert=True
        )


# =====================================================
# 7. MessageEntity date_time type (API 9.5)
# =====================================================

@router.command("datetime_entity")
async def datetime_entity_example(ctx: Context):
    """
    Example of new date_time entity type (API 9.5)

    MessageEntity type "date_time" allows bots to display
    formatted date and time to the user.
    """

    from telegram_async.telegram_types import MessageEntity

    await ctx.reply(
        "📅 Next meeting: 2026-03-15 at 14:30\n"
        "date_time entity enables clickable dates in messages!"
    )


# =====================================================
# Main
# =====================================================

dp.include_router(router)

async def main():
    print("🤖 Bot with API 9.5 support started!")
    print("\nAvailable commands:")
    print("  /stream - Stream message example")
    print("  /stream_progress - Progress mode example")
    print("  /set_tag - Set tag for user")
    print("  /set_admin_tag - Tag examples")
    print("  /promote_with_tags - Promote with can_manage_tags")
    print("  /emoji_buttons - Custom emoji buttons")
    print("  /reply_emoji - Reply keyboard with custom emoji")
    print("  /tagged_message - Message with tag")
    print("  /datetime_entity - date_time entity example")

    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())
