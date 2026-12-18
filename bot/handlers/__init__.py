from telegram.ext import Application

from handlers.admin_manage import (
    admins_handler,
    make_admin_handler,
    revoke_admin_callback_handler,
    revoke_admin_handler,
)
from handlers.announcement import announcement_handler
from handlers.broadcast import manual_broadcast_handler
from handlers.forms import prayer_request_handler, testimony_handler
from handlers.info import (
    history_handler,
    purchase_shirt_handler,
    sunday_meetings_handler,
)
from handlers.leaderboard import leaderboard_callback_handler, leaderboard_handler
from handlers.love_letters import love_letters_handler
from handlers.members import members_export_handler, members_handler
from handlers.menu import commands_handler
from handlers.quiz_admin import quiz_admin_handler
from handlers.quiz_schedule import (
    end_quiz_callback_handler,
    end_quiz_handler,
    quizzes_handler,
)
from handlers.quiz_user import quiz_user_handler
from handlers.sessions import new_session_handler, session_invite_handler
from handlers.settings import settings_handler
from handlers.start import start_handler, start_text_handler

# Order matters: Telegram updates go to the first handler that matches.
HANDLERS = [
    start_handler,
    commands_handler,
    history_handler,
    sunday_meetings_handler,
    purchase_shirt_handler,
    announcement_handler,
    manual_broadcast_handler,
    prayer_request_handler,
    testimony_handler,
    quiz_admin_handler,
    quizzes_handler,
    end_quiz_handler,
    end_quiz_callback_handler,
    settings_handler,
    admins_handler,
    make_admin_handler,
    revoke_admin_handler,
    revoke_admin_callback_handler,
    love_letters_handler,
    new_session_handler,
    session_invite_handler,
    members_handler,
    members_export_handler,
    quiz_user_handler,
    leaderboard_handler,
    leaderboard_callback_handler,
    start_text_handler,  # catch-all for text containing "start", keep last
]


def register_handlers(app: Application):
    for handler in HANDLERS:
        app.add_handler(handler)
