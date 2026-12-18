"""/members: how many people are in the current session, and the member list.

Who can do what:
- any admin (including temporary ones) can see the numbers;
- only permanent admins can download the list, because it holds
  members' names;
- only in a private chat with the bot, so the list never lands in a group.

The download button re-checks all of this when pressed, because anyone who can
see a message can tap its buttons.
"""
import logging

import keyboards
import messages
from services import member_report_service
from telegram import InputFile, Update
from telegram.constants import ChatType
from telegram.ext import CallbackQueryHandler, CommandHandler, ContextTypes
from utils.auth import can_manage_admins, is_admin

logger = logging.getLogger(__name__)

EXPORT_CALLBACK = "members_export"


def _is_private(update: Update) -> bool:
    return update.effective_chat is not None and update.effective_chat.type == ChatType.PRIVATE


async def show_members(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_admin(update.effective_user):
        await update.message.reply_text(messages.MEMBERS_NOT_AUTHORIZED)
        return
    if not _is_private(update):
        await update.message.reply_text(messages.MEMBERS_PRIVATE_ONLY)
        return

    can_export = can_manage_admins(update.effective_user)
    await update.message.reply_text(
        messages.members_summary(await member_report_service.summary(), can_export),
        reply_markup=keyboards.members_markup(EXPORT_CALLBACK) if can_export else None,
        parse_mode="HTML",
    )


async def export_members(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    user = update.effective_user

    if not can_manage_admins(user) or not _is_private(update):
        await query.answer(messages.MEMBERS_EXPORT_NOT_AUTHORIZED, show_alert=True)
        return
    await query.answer(messages.MEMBERS_EXPORT_PREPARING)

    try:
        filename, data, rows = await member_report_service.export_csv()
    except Exception:
        logger.exception("Could not build the member list")
        await context.bot.send_message(chat_id=update.effective_chat.id, text=messages.MEMBERS_EXPORT_FAILED)
        return

    await context.bot.send_document(
        chat_id=update.effective_chat.id,
        document=InputFile(data, filename=filename),
        caption=messages.members_export_caption(rows),
        # Stops it being forwarded or saved out of the chat on most clients.
        protect_content=True,
    )
    # Who took a copy, never what was in it.
    logger.info("Member list (%s rows) downloaded by %s", rows, user.id)


members_handler = CommandHandler("members", show_members)
members_export_handler = CallbackQueryHandler(export_members, pattern=f"^{EXPORT_CALLBACK}$")
