"""
PrzykĹady uĹźycia Rich Messages (Bot API 10.1)

Rich Messages pozwalajÄ
 na tworzenie bogato formatowanych wiadomoĹci
 z uĹźyciem blokĂłw: tekst, nagĹĂłwki, listy, tabele, multimedia,
mapy, linki, kod, cytaty itp.

Wymagana wersja API: Telegram Bot API 10.1+
"""

import asyncio
import os
from telegram_async import Bot, Dispatcher, Context
from telegram_async.dispatcher.router import Router

from telegram_async.telegram_types import (
    InputRichText,
    InputRichBlock,
    InputRichBlockCaption,
    InputRichBlockTableCell,
    InputRichBlockListItem,
    InputRichMessage,
)

TOKEN = os.environ.get("BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")
bot = Bot(TOKEN)
dp = Dispatcher()
router = Router(name="rich_messages_examples")


# =====================================================
# 1. Podstawowy tekst sformatowany
# =====================================================
# RichText to pojedynczy fragment tekstu z formatowaniem.
# DostÄpne typy: bold, italic, underline, strikethrough,
# spoiler, code, pre, text_link, text_mention, custom_emoji

@router.command("rich_basic")
async def rich_basic_example(ctx: Context):
    """Podstawowe formatowanie tekstu"""

    message = InputRichMessage(
        blocks=[
            InputRichBlock(
                type="paragraph",
                text=InputRichText(type="bold", text="Pogrubiony tekst")
            ),
            InputRichBlock(
                type="paragraph",
                text=InputRichText(type="italic", text="Kursywa")
            ),
            InputRichBlock(
                type="paragraph",
                text=InputRichText(
                    type="underline",
                    text="PodkreĹlony tekst"
                )
            ),
            InputRichBlock(
                type="paragraph",
                text=InputRichText(
                    type="strikethrough",
                    text="PrzekreĹlony tekst"
                )
            ),
            InputRichBlock(
                type="paragraph",
                text=InputRichText(
                    type="spoiler",
                    text="Ukryty tekst (spoiler)"
                )
            ),
        ]
    )

    await ctx.client.send_rich_message(
        chat_id=ctx.chat_id,
        rich_message=message
    )


# =====================================================
# 2. Tekst z mieszanym formatowaniem
# =====================================================

@router.command("rich_mixed")
async def rich_mixed_example(ctx: Context):
    """Mieszane formatowanie w jednym bloku"""

    message = InputRichMessage(
        blocks=[
            InputRichBlock(
                type="paragraph",
                text=InputRichText(
                    type="bold",
                    text="WaĹźna informacja: ",
                    entities=[
                        InputRichText(
                            type="italic",
                            text="to jest kursywa "
                        ),
                        InputRichText(
                            type="underline",
                            text="a to podkreĹlone"
                        ),
                    ]
                )
            ),
        ]
    )

    await ctx.client.send_rich_message(
        chat_id=ctx.chat_id,
        rich_message=message
    )


# =====================================================
# 3. NagĹĂłwki (heading)
# =====================================================

@router.command("rich_headings")
async def rich_headings_example(ctx: Context):
    """NagĹĂłwki rĂłĹźnych poziomĂłw"""

    message = InputRichMessage(
        blocks=[
            InputRichBlock(
                type="heading",
                text=InputRichText(type="bold", text="GĹĂłwny nagĹĂłwek"),
                title="h1"
            ),
            InputRichBlock(
                type="heading",
                text=InputRichText(type="bold", text="Pod-nagĹĂłwek"),
                title="h2"
            ),
            InputRichBlock(
                type="paragraph",
                text=InputRichText(
                    type="regular",
                    text="To jest zwykĹy tekst pod nagĹĂłwkiem."
                )
            ),
        ]
    )

    await ctx.client.send_rich_message(
        chat_id=ctx.chat_id,
        rich_message=message
    )


# =====================================================
# 4. Cytaty (quote) i blok kodu
# =====================================================

@router.command("rich_quote")
async def rich_quote_example(ctx: Context):
    """Cytaty i bloki kodu"""

    message = InputRichMessage(
        blocks=[
            InputRichBlock(
                type="quote",
                text=InputRichText(
                    type="italic",
                    text="To jest cytat. MoĹźna go uĹźyÄ do podkreĹlenia waĹźnych fragmentĂłw."
                )
            ),
            InputRichBlock(
                type="preformatted",
                preformatted_content="def hello():\n    print('Hello, World!')",
                preformatted_language="python"
            ),
            InputRichBlock(
                type="paragraph",
                text=InputRichText(
                    type="code",
                    text="inline code snippet"
                )
            ),
        ]
    )

    await ctx.client.send_rich_message(
        chat_id=ctx.chat_id,
        rich_message=message
    )


# =====================================================
# 5. Listy (ordered / unordered)
# =====================================================

@router.command("rich_list")
async def rich_list_example(ctx: Context):
    """Listy numerowane i punktowane"""

    message = InputRichMessage(
        blocks=[
            InputRichBlock(
                type="bullet_list",
                items=[
                    InputRichBlockListItem(
                        text=InputRichText(type="regular", text="Pierwszy punkt")
                    ),
                    InputRichBlockListItem(
                        text=InputRichText(type="bold", text="Drugi punkt (pogrubiony)")
                    ),
                    InputRichBlockListItem(
                        text=InputRichText(type="italic", text="Trzeci punkt (kursywa)")
                    ),
                ]
            ),
            InputRichBlock(
                type="ordered_list",
                items=[
                    InputRichBlockListItem(
                        text=InputRichText(type="regular", text="Krok 1"),
                        num=1
                    ),
                    InputRichBlockListItem(
                        text=InputRichText(type="regular", text="Krok 2"),
                        num=2
                    ),
                    InputRichBlockListItem(
                        text=InputRichText(type="regular", text="Krok 3"),
                        num=3
                    ),
                ]
            ),
        ]
    )

    await ctx.client.send_rich_message(
        chat_id=ctx.chat_id,
        rich_message=message
    )


# =====================================================
# 6. Listy zagnieĹźdĹźone
# =====================================================

@router.command("rich_nested_list")
async def rich_nested_list_example(ctx: Context):
    """Listy zagnieĹźdĹźone"""

    message = InputRichMessage(
        blocks=[
            InputRichBlock(
                type="bullet_list",
                items=[
                    InputRichBlockListItem(
                        text=InputRichText(type="regular", text="GĹĂłwny punkt 1"),
                        children=[
                            InputRichBlock(
                                type="bullet_list",
                                items=[
                                    InputRichBlockListItem(
                                        text=InputRichText(
                                            type="regular",
                                            text="Podpunkt A"
                                        )
                                    ),
                                    InputRichBlockListItem(
                                        text=InputRichText(
                                            type="regular",
                                            text="Podpunkt B"
                                        )
                                    ),
                                ]
                            ),
                        ]
                    ),
                    InputRichBlockListItem(
                        text=InputRichText(type="regular", text="GĹĂłwny punkt 2")
                    ),
                ]
            ),
        ]
    )

    await ctx.client.send_rich_message(
        chat_id=ctx.chat_id,
        rich_message=message
    )


# =====================================================
# 7. Tabela
# =====================================================

@router.command("rich_table")
async def rich_table_example(ctx: Context):
    """Tabela z danymi"""

    message = InputRichMessage(
        blocks=[
            InputRichBlock(
                type="table",
                cells=[
                    [
                        InputRichBlockTableCell(
                            text=InputRichText(type="bold", text="Nazwa"),
                            header=True
                        ),
                        InputRichBlockTableCell(
                            text=InputRichText(type="bold", text="WartoĹÄ"),
                            header=True
                        ),
                        InputRichBlockTableCell(
                            text=InputRichText(type="bold", text="Status"),
                            header=True
                        ),
                    ],
                    # Wiersz 1
                    [
                        InputRichBlockTableCell(
                            text=InputRichText(type="regular", text="CPU")
                        ),
                        InputRichBlockTableCell(
                            text=InputRichText(type="regular", text="45%"),
                            align="right"
                        ),
                        InputRichBlockTableCell(
                            text=InputRichText(type="regular", text="OK")
                        ),
                    ],
                    # Wiersz 2
                    [
                        InputRichBlockTableCell(
                            text=InputRichText(type="regular", text="RAM")
                        ),
                        InputRichBlockTableCell(
                            text=InputRichText(type="regular", text="2.1 GB"),
                            align="right"
                        ),
                        InputRichBlockTableCell(
                            text=InputRichText(type="regular", text="OK")
                        ),
                    ],
                    # Wiersz 3
                    [
                        InputRichBlockTableCell(
                            text=InputRichText(type="regular", text="Dysk")
                        ),
                        InputRichBlockTableCell(
                            text=InputRichText(type="regular", text="85%"),
                            align="right"
                        ),
                        InputRichBlockTableCell(
                            text=InputRichText(type="bold", text="UWAGA"),
                            header=True
                        ),
                    ],
                ]
            ),
        ]
    )

    await ctx.client.send_rich_message(
        chat_id=ctx.chat_id,
        rich_message=message
    )


# =====================================================
# 8. Linki
# =====================================================

@router.command("rich_links")
async def rich_links_example(ctx: Context):
    """Bloki z linkami"""

    message = InputRichMessage(
        blocks=[
            InputRichBlock(
                type="paragraph",
                text=InputRichText(
                    type="text_link",
                    text="Kliknij tutaj aby odwiedziÄ Telegram",
                    url="https://telegram.org"
                )
            ),
            InputRichBlock(
                type="paragraph",
                text=InputRichText(
                    type="email",
                    text="Napisz maila",
                    email="example@telegram.org"
                )
            ),
            InputRichBlock(
                type="paragraph",
                text=InputRichText(
                    type="phone_number",
                    text="ZadzwoĹ",
                    phone_number="+48123456789"
                )
            ),
        ]
    )

    await ctx.client.send_rich_message(
        chat_id=ctx.chat_id,
        rich_message=message
    )


# =====================================================
# 9. Mapa
# =====================================================

@router.command("rich_map")
async def rich_map_example(ctx: Context):
    """Blok mapy z lokalizacjÄ"""

    message = InputRichMessage(
        blocks=[
            InputRichBlock(
                type="map",
                latitude=52.2297,
                longitude=21.0122,
                title="Warszawa, Polska",
                horizontal_accuracy=1000
            ),
            InputRichBlock(
                type="paragraph",
                text=InputRichText(
                    type="regular",
                    text="To jest centrum Warszawy!"
                )
            ),
        ]
    )

    await ctx.client.send_rich_message(
        chat_id=ctx.chat_id,
        rich_message=message
    )


# =====================================================
# 10. WysyĹanie rich_messages z caption (podpisem)
# =====================================================
# Caption moĹźe byÄ wyĹwietlony powyĹźej lub poniĹźej blokĂłw

@router.command("rich_caption")
async def rich_caption_example(ctx: Context):
    """Rich message z caption"""

    caption = InputRichBlockCaption(
        text=InputRichText(
            type="bold",
            text="Raport systemowy"
        ),
        position="above"
    )

    message = InputRichMessage(
        blocks=[
            InputRichBlock(
                type="paragraph",
                text=InputRichText(
                    type="regular",
                    text="System dziaĹa poprawnie. Wszystkie serwisy sÄaktywne."
                )
            ),
        ],
        caption=caption
    )

    await ctx.client.send_rich_message(
        chat_id=ctx.chat_id,
        rich_message=message
    )


# =====================================================
# 11. Collage / slideshow
# =====================================================

@router.command("rich_collage")
async def rich_collage_example(ctx: Context):
    """UkĹad typu collage (wiele blokĂłw obok siebie)"""

    message = InputRichMessage(
        blocks=[
            InputRichBlock(
                type="collage",
                blocks=[
                    InputRichBlock(
                        type="paragraph",
                        text=InputRichText(
                            type="bold",
                            text="Blok 1"
                        )
                    ),
                    InputRichBlock(
                        type="paragraph",
                        text=InputRichText(
                            type="italic",
                            text="Blok 2"
                        )
                    ),
                    InputRichBlock(
                        type="paragraph",
                        text=InputRichText(
                            type="underline",
                            text="Blok 3"
                        )
                    ),
                ]
            ),
        ]
    )

    await ctx.client.send_rich_message(
        chat_id=ctx.chat_id,
        rich_message=message
    )


# =====================================================
# 12. Rich text z custom emoji
# =====================================================

@router.command("rich_emoji")
async def rich_emoji_example(ctx: Context):
    """Tekst z custom emoji"""

    message = InputRichMessage(
        blocks=[
            InputRichBlock(
                type="paragraph",
                text=InputRichText(
                    type="custom_emoji",
                    text="⭐",
                    custom_emoji_id="5368324170646659234"
                )
            ),
            InputRichBlock(
                type="paragraph",
                text=InputRichText(
                    type="regular",
                    text=" ",
                    entities=[
                        InputRichText(
                            type="bold",
                            text="To jest tekst z "
                        ),
                        InputRichText(
                            type="custom_emoji",
                            text="✨",
                            custom_emoji_id="5368324170646659235"
                        ),
                        InputRichText(
                            type="bold",
                            text=" custom emoji!"
                        ),
                    ]
                )
            ),
        ]
    )

    await ctx.client.send_rich_message(
        chat_id=ctx.chat_id,
        rich_message=message
    )


# =====================================================
# 13. Rich message draft - strumieniowanie
# =====================================================
# send_rich_message_draft pozwala na stopniowe
# wysyĹanie rich message, np. podczas generowania treĹci

@router.command("rich_stream")
async def rich_stream_example(ctx: Context):
    """Strumieniowanie rich message (draft)"""

    import random
    draft_id = random.randint(1, 999999999)

    # Krok 1: wysyĹamy wstÄpny blok
    await ctx.client.send_rich_message_draft(
        chat_id=ctx.chat_id,
        draft_id=draft_id,
        rich_message=InputRichMessage(
            blocks=[
                InputRichBlock(
                    type="paragraph",
                    text=InputRichText(
                        type="italic",
                        text="Generowanie raportu..."
                    )
                ),
            ]
        )
    )
    await asyncio.sleep(1)

    # Krok 2: dodajemy wiÄcej treĹci
    await ctx.client.send_rich_message_draft(
        chat_id=ctx.chat_id,
        draft_id=draft_id,
        rich_message=InputRichMessage(
            blocks=[
                InputRichBlock(
                    type="paragraph",
                    text=InputRichText(
                        type="italic",
                        text="Generowanie raportu..."
                    )
                ),
                InputRichBlock(
                    type="heading",
                    text=InputRichText(
                        type="bold",
                        text="Raport systemowy"
                    ),
                    title="h1"
                ),
            ]
        )
    )
    await asyncio.sleep(1)

    # Krok 3: koĹcowa wersja
    await ctx.client.send_rich_message_draft(
        chat_id=ctx.chat_id,
        draft_id=draft_id,
        rich_message=InputRichMessage(
            blocks=[
                InputRichBlock(
                    type="paragraph",
                    text=InputRichText(
                        type="italic",
                        text="Generowanie raportu... Gotowe! ✅"
                    )
                ),
                InputRichBlock(
                    type="heading",
                    text=InputRichText(
                        type="bold",
                        text="Raport systemowy"
                    ),
                    title="h1"
                ),
                InputRichBlock(
                    type="paragraph",
                    text=InputRichText(
                        type="regular",
                        text="System dziaĹa bez problemĂłw."
                    )
                ),
                InputRichBlock(
                    type="bullet_list",
                    items=[
                        InputRichBlockListItem(
                            text=InputRichText(
                                type="regular",
                                text="CPU: 23%"
                            )
                        ),
                        InputRichBlockListItem(
                            text=InputRichText(
                                type="regular",
                                text="RAM: 1.2 GB"
                            )
                        ),
                    ]
                ),
            ]
        )
    )


# =====================================================
# 14. Rich message jako odpowiedĹş na wiadomoĹÄ
# =====================================================

@router.command("rich_reply")
async def rich_reply_example(ctx: Context):
    """Rich message jako odpowiedĹş"""

    message = InputRichMessage(
        blocks=[
            InputRichBlock(
                type="quote",
                text=InputRichText(
                    type="italic",
                    text="This is a reply with rich formatting!"
                )
            ),
            InputRichBlock(
                type="paragraph",
                text=InputRichText(
                    type="regular",
                    text="MoĹźesz odpowiadaÄ na wiadomoĹci uĹźywajÄc rich_message."
                )
            ),
        ]
    )

    await ctx.client.send_rich_message(
        chat_id=ctx.chat_id,
        rich_message=message,
        reply_to_message_id=ctx.message.message_id
    )


# =====================================================
# 15. Rich message z linkiem do kanaĹu/uĹźytkownika
# =====================================================

@router.command("rich_mention")
async def rich_mention_example(ctx: Context):
    """Wzmianka o uĹźytkowniku / link do kanaĹu"""

    message = InputRichMessage(
        blocks=[
            InputRichBlock(
                type="paragraph",
                text=InputRichText(
                    type="text_link",
                    text="Telegram Bot API",
                    url="https://core.telegram.org/bots/api"
                )
            ),
            InputRichBlock(
                type="paragraph",
                text=InputRichText(
                    type="regular",
                    text="Kliknij powyĹźej aby przejĹÄ do dokumentacji."
                )
            ),
        ]
    )

    await ctx.client.send_rich_message(
        chat_id=ctx.chat_id,
        rich_message=message
    )


# =====================================================
# 16. PeĹen przykĹad - zĹoĹźony raport
# =====================================================

@router.command("rich_report")
async def rich_report_example(ctx: Context):
    """ZĹoĹźony raport z wieloma blokami"""

    caption = InputRichBlockCaption(
        text=InputRichText(
            type="bold",
            text="📊 PeĹny raport systemowy"
        ),
        position="above"
    )

    message = InputRichMessage(
        blocks=[
            InputRichBlock(
                type="heading",
                text=InputRichText(type="bold", text="Podsumowanie"),
                title="h1"
            ),
            InputRichBlock(
                type="paragraph",
                text=InputRichText(
                    type="regular",
                    text="PoniĹźej znajduje siÄ szczegĂłĹowy raport stanu systemu."
                )
            ),
            InputRichBlock(
                type="heading",
                text=InputRichText(type="bold", text="Zasoby"),
                title="h2"
            ),
            InputRichBlock(
                type="table",
                cells=[
                    [
                        InputRichBlockTableCell(
                            text=InputRichText(type="bold", text="ZasĂłb"),
                            header=True
                        ),
                        InputRichBlockTableCell(
                            text=InputRichText(type="bold", text="UĹźycie"),
                            header=True
                        ),
                        InputRichBlockTableCell(
                            text=InputRichText(type="bold", text="Status"),
                            header=True
                        ),
                    ],
                    [
                        InputRichBlockTableCell(
                            text=InputRichText(type="regular", text="CPU")
                        ),
                        InputRichBlockTableCell(
                            text=InputRichText(type="regular", text="34%"),
                            align="right"
                        ),
                        InputRichBlockTableCell(
                            text=InputRichText(type="regular", text="✅ OK")
                        ),
                    ],
                    [
                        InputRichBlockTableCell(
                            text=InputRichText(type="regular", text="RAM")
                        ),
                        InputRichBlockTableCell(
                            text=InputRichText(type="regular", text="2.1 GB / 8 GB"),
                            align="right"
                        ),
                        InputRichBlockTableCell(
                            text=InputRichText(type="regular", text="✅ OK")
                        ),
                    ],
                ]
            ),
            InputRichBlock(
                type="heading",
                text=InputRichText(type="bold", text="Ostatnie zdarzenia"),
                title="h2"
            ),
            InputRichBlock(
                type="ordered_list",
                items=[
                    InputRichBlockListItem(
                        text=InputRichText(type="regular", text="Backup wykonany"),
                        num=1
                    ),
                    InputRichBlockListItem(
                        text=InputRichText(type="regular", text="Aktualizacja systemu"),
                        num=2
                    ),
                    InputRichBlockListItem(
                        text=InputRichText(
                            type="bold",
                            text="Wykryto nowy serwer"
                        ),
                        num=3
                    ),
                ]
            ),
            InputRichBlock(
                type="quote",
                text=InputRichText(
                    type="italic",
                    text="Raport wygenerowano automatycznie."
                )
            ),
        ],
        caption=caption
    )

    await ctx.client.send_rich_message(
        chat_id=ctx.chat_id,
        rich_message=message
    )


# =====================================================
# 17. UĹźycie rich_message w editMessageText
# =====================================================

@router.command("rich_edit")
async def rich_edit_example(ctx: Context):
    """Edycja zwykĹej wiadomoĹci na rich message"""

    sent = await ctx.reply("Za chwilÄ zostanie to zastÄpione rich message...")
    await asyncio.sleep(2)

    rich_msg = InputRichMessage(
        blocks=[
            InputRichBlock(
                type="heading",
                text=InputRichText(type="bold", text="Zaktualizowano!"),
                title="h1"
            ),
            InputRichBlock(
                type="paragraph",
                text=InputRichText(
                    type="regular",
                    text="Ta wiadomoĹÄ zostaĹa zastÄpiona rich message."
                )
            ),
        ]
    )

    await ctx.client.edit_message_text(
        chat_id=ctx.chat_id,
        message_id=sent['result']['message_id'],
        text="placeholder",
        rich_message=rich_msg
    )


# =====================================================
# Main
# =====================================================

dp.include_router(router)

async def main():
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())
