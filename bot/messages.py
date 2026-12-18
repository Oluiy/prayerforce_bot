"""All user-facing text the bot sends.

Keep wording changes here so handlers and jobs only deal with logic.
"""
from html import escape

from services import settings_service
from utils.dates import format_duration_left, format_moment
from utils.formatting import (
    format_duration,
    format_hours_minutes,
    full_name,
    rank_label,
)

# --- Command menu -------
BOT_COMMANDS = [
    ("start", "Get to know Tefillah"),
    ("announcement", "To get all necessary annoucement"),
    ("take_quiz", "Take the current active quiz"),
    ("history", "Want to know the history of Prayer Force?🙂 you can 'use the command'"),
    ("meetings", "Pre-service and Post-service"),
    ("merch", "Want to purchase shirt or food or both?"),
    ("leaderboard", "View quiz leaderboard"),
    ("prayer_request", "Send a private prayer request"),
    ("share_testimony", "Share your testimony with the family"),
]

# Shown only to admins (see handlers/menu.py).
ADMIN_COMMANDS = [
    ("generate_quiz", "Create a quiz from meeting notes"),
    ("quizzes", "See scheduled, open and recent quizzes"),
    ("end_quiz", "Close an open quiz now"),
    ("broadcastmessage", "Send a message to all members"),
    ("settings", "Change times, prices and quiz rules"),
    ("admins", "See who has admin access"),
    ("make_admin", "Give a member admin access for a while"),
    ("revoke_admin", "End someone's temporary admin access"),
    ("love_letters", "Send love letters to members"),
    ("add_letter", "Write a love letter for this week"),
    ("new_session", "Start a new session and ask members to rejoin"),
    ("members", "See member numbers and download the list"),
]


# --- Welcome & info ------
def welcome(first_name: str) -> str:
    return (
        f"Hi {escape(first_name)}! I'm Tefillah, the Prayer Force bot\n\n"
        "I’m here to help you stay connected with the Prayer Force family. Through me, you can get helpful information, learn new things, and even have a little fun along the way.\n\n"
        "You can also share your testimonies, because every testimony reminds us of what God is doing among us. If you need prayers, you can send in a prayer request anonymously, and the family will stand with you in prayer.\n\n"
        "Take a moment to explore. There’s something here for you.\n\n"
        "Remember Prayer Force loves you but Jesus loves you more!!!\n"
        "Don't forget to visit the office today🌚.\n\n"
        "Welcome again❤️"
    )


def announcement() -> str:
    return (
        "Get Edified🥰🙏 !!!\n\n\n"
        f"We’ll be going before the Lord by {settings_service.get('announcement_time')} today "
        "with hearts ready to seek Him. "
        "Tell a Prayer Force member to tell a Prayer Force member to tell another Prayer Force member "
        "that today's meeting is not one you want to miss."
    )

HISTORY = (
    "Prayer Force was founded in 2020 as a spiritual movement dedicated to prayer and intercession. "
    "Since then, we've grown into a community of believers committed to seeking God's presence through prayer."
)

def meetings() -> str:
    return (
        "Our Sunday meetings schedule:\n\n"
        f"1. Pre-service Prayer: {settings_service.get('pre_service_time')}\n"
        f"2. Post-service Prayer: {settings_service.get('post_service_time')}"
    )

def merch() -> str:
    return (
        "To purchase Prayer Force merchandise:\n\n"
        f"1. Prayer Force T-shirt - {settings_service.get('tshirt_price')}\n"
        f"2. Prayer Journal - {settings_service.get('journal_price')}\n\n"
        "Please use the /donate command to make payment and specify what you're purchasing in the description."
    )

OPERATION_CANCELLED = "Operation cancelled."
NOT_AUTHORIZED = "That command is for admins only."
COMMAND_MENU_REFRESHED = "Command menu refreshed."

# --- Forms -------------------------------------------------------------------
PRAYER_REQUEST_BUTTON = "Let us pray with you"
PRAYER_REQUEST_PROMPT = (
    "Do you have a prayer request? Click the button below to share it with our "
    "prayer team, and we'll pray with you! 🙏"
)
TESTIMONY_BUTTON = "Share your testimony"
TESTIMONY_PROMPT = "Hello beloved, \nWe’d love to celebrate what God is doing in your life 🤍"

# --- Broadcast (admin) -------------------------------------------------------
BROADCAST_NOT_AUTHORIZED = "You are not authorized to broadcast messages."
BROADCAST_ASK_MESSAGE = (
    "Please send the message you want to broadcast to all users.\n\n"
    "Send /cancel to abort."
)
BROADCAST_IN_PROGRESS = "Broadcasting... Please wait."
BROADCAST_CANCELLED = "Broadcast cancelled."


def broadcast_complete(sent: int, failed: int) -> str:
    return (
        f"✅ Broadcast Complete!\n\n"
        f"Successfully sent to: {sent} users.\n"
        f"Failed to send to: {failed} users."
    )


# --- Quiz generation (admin) -------------------------------------------------
QUIZ_GEN_NOT_AUTHORIZED = "Only the primary admin is authorized to regenerate quizzes."
QUIZ_GEN_ASK_NOTES = "Please send the meeting notes for this week's quiz generation."
QUIZ_GEN_PROCESSING = "Processing notes... Please wait."
QUIZ_GEN_PDF_EMPTY = "Error: The PDF file seems to be empty or contains scanned images without text."
QUIZ_GEN_PDF_FAILED = "Error: Failed to process the PDF file."
QUIZ_GEN_BAD_TEXT_FILE = (
    "Error: The file must be a text file (UTF-8 encoded) or a PDF. "
    "Please try again or paste the text directly."
)
QUIZ_GEN_NO_NOTES = "Please send the notes either as text or a PDF/text file."
QUIZ_GEN_GENERATING = "Generating quiz questions with AI... Please wait."
QUIZ_GEN_NO_QUESTIONS = "Failed to generate questions. Please try again with clearer notes."
QUIZ_GEN_UNEXPECTED_ERROR = "An unexpected error occurred. Please try again."
QUIZ_GEN_AI_FAILED = (
    "The AI could not generate the quiz, so nothing was saved. This is usually a "
    "problem with the GOOGLE_API_KEY or the model being unavailable - please try again."
)


def quiz_generation_rejected(reason: str) -> str:
    return f"I couldn't use those notes: {reason}"


QUIZ_GEN_CANCELLED = "Quiz generation cancelled."


def quiz_save_failed(error: Exception) -> str:
    return f"An error occurred while saving the quiz: {escape(str(error))}"


def quiz_generated(question_count: int) -> str:
    return f"✅ Quiz generated with {question_count} questions."


# --- Taking a quiz -----------------------------------------------------------
NO_ACTIVE_QUIZ = "There is no active quiz at the moment. We’ll let you know as soon as the next one opens!"
QUIZ_HAS_NO_QUESTIONS = "The quiz seems to have no questions. Please contact admin."
QUIZ_CANCELLED = "Quiz cancelled."


def already_taken(score: int) -> str:
    return f"You have already taken this quiz! You scored {score}."


def quiz_starting(quiz_type: str, question_count: int) -> str:
    return f"Starting the {quiz_type} quiz! You'll be asked {question_count} questions. Good luck!"


def question_header(index: int, total: int, text: str) -> str:
    return f"Question {index + 1}/{total}:\n{text}"


def with_full_timer(base_text: str) -> str:
    seconds = settings_service.get("question_seconds")
    return f"{base_text}\n\n⏱️ You have {seconds} seconds to answer!"


def with_time_left(base_text: str, seconds_left: int) -> str:
    return f"{base_text}\n\n⏱️ You have {seconds_left} seconds left!"


def times_up(base_text: str) -> str:
    return f"{base_text}\n\n⏰ Time's up!"


def answer_correct(question_text: str, answer_text: str) -> str:
    return f"{question_text}\n\n✅ Correct! ({answer_text})"


def answer_wrong(question_text: str, correct_text: str | None) -> str:
    return f"{question_text}\n\n❌ Wrong! The correct answer was: {correct_text or 'Unknown'}"


def quiz_finished(score: int, total: int, elapsed_seconds: int) -> str:
    return (
        f"Quiz finished! 🏆\n"
        f"Your final score: {score}/{total}\n"
        f"⏱️ Total time: {format_duration(elapsed_seconds)}"
    )


# --- Leaderboards ------------------------------------------------------------
LEADERBOARD_EMPTY = (
    "🏆 <b>Leaderboard Update</b>\n\nNo quiz leaderboard right now. "
    "Results will appear once the next quiz has been taken!"
)
LEADERBOARD_TEASER = "🏆 <b>Leaderboard Update!</b> 🏆\n\nTap the button below to see who's leading! 👇"
LEADERBOARD_DETAILS_BUTTON = "View Details 📜"
LEADERBOARD_UNAVAILABLE = "Leaderboard unavailable"
LEADERBOARD_POPUP_HEADER = "🎉 Current Standings! 🎉\n\n"
LEADERBOARD_POPUP_EMPTY = "No scores yet!"


def leaderboard_line(rank: int, entry) -> str:
    time_text = format_duration(entry.timeTakenSeconds or 0)
    return f"{rank_label(rank)} {escape(full_name(entry.user))}: {entry.score} pts ({time_text})"


def leaderboard(title_suffix: str, entries) -> str:
    lines = [leaderboard_line(rank, entry) for rank, entry in enumerate(entries)]
    return (
        f"🏆 Leaderboard {title_suffix} 🏆\n\n"
        + "".join(f"{line}\n" for line in lines)
        + "\n🎁 The winner gets their gift at the next family meeting!"
    )


def leaderboard_popup(entries) -> str:
    """Short top-3 summary shown in the Telegram alert popup."""
    lines = [leaderboard_line(rank, entry) for rank, entry in enumerate(entries[:3])]
    if not lines:
        return LEADERBOARD_POPUP_HEADER + LEADERBOARD_POPUP_EMPTY
    return LEADERBOARD_POPUP_HEADER + "".join(f"{line}\n" for line in lines)


def monthly_leaderboard(month_label: str, entries) -> str:
    text = "🎊 <b>MONTHLY BIBLE QUIZ CHAMPIONS!</b> 🎊\n\n"
    text += f"🕯️ Final Standings for {month_label}\n\n"
    for rank, entry in enumerate(entries):
        time_text = format_hours_minutes(entry.timeTakenSeconds) if entry.timeTakenSeconds else "--"
        text += (
            f"{rank_label(rank)} {escape(full_name(entry.user))}\n"
            f"    📊 Score: {entry.cumulativeScore} pts | "
            f"📝 Quizzes: {entry.totalQuizzesCompleted} | "
            f"⏱️ Time: {time_text}\n\n"
        )
    text += "💪 Keep improving for next month's challenge!"
    return text


# --- Scheduled quiz announcements --------------------------------------------
QUIZ_LABELS = {"daily": "Daily Family Quiz", "weekly": "Weekly Family Quiz", "monthly": "Monthly Mega-Quiz"}
QUIZ_BLURBS = {
    "daily": "Test your knowledge of daily bible study.",
    "weekly": "Test your knowledge of this week's meeting notes.",
    "monthly": "Test your retention of this month's topics!",
}


def quiz_label(quiz_type: str) -> str:
    return QUIZ_LABELS.get(quiz_type, "Family Quiz")


def quiz_open(quiz_type: str, closes_at=None) -> str:
    text = (
        f"\U0001f4e2 <b>The {quiz_label(quiz_type)} is now OPEN!</b> \U0001f4e2\n\n"
        f"{QUIZ_BLURBS.get(quiz_type, '')}\n"
    )
    if closes_at:
        text += f"You have until {format_moment(closes_at)} to participate.\n"
    text += "\n\U0001f449 Type /take_quiz to start!"
    return text


def quiz_closed_teaser(quiz_type: str) -> str:
    return (
        f"\U0001f3c6 <b>{quiz_label(quiz_type)} Closed!</b> \U0001f3c6\n\n"
        "The results are in! Tap the button below to see who won! \U0001f447"
    )


VIEW_RESULTS_BUTTON = "View Results \U0001f4dc"


def daily_winner(first_name: str, score: int) -> str:
    return f"🏆 <b>Today's Winner!</b> 🏆\n\n{escape(first_name)}: {score} points"


def monthly_recap_released(question_count: int) -> str:
    return (
        f"🌟 <b>MONTHLY MEGA-QUIZ RELEASED!</b> 🌟\n\n"
        f"Test your retention of this month's topics!\n"
        f"Contains {question_count} questions from past weeks.\n\n"
        f"👉 /take_quiz to start!"
    )


# --- Birthdays ---------------------------------------------------------------
def birthday(first_name: str, mate_names: list[str]) -> str:
    text = f"🎉 Happy Birthday, {escape(first_name)}!"
    if mate_names:
        text += f"\nYou share your birthday with: {escape(', '.join(mate_names))}!"
    return text


# --- Scheduling a quiz (admin) -----------------------------------------------
SCHEDULE_ASK_OPEN = (
    "🗓️ <b>When should this quiz open?</b>\n\n"
    "Pick a button, or type a time such as <code>8pm</code>, <code>tomorrow 7:30am</code>, "
    "<code>+2h</code> or <code>2026-12-01 18:00</code>."
)
SCHEDULE_ASK_CLOSE = (
    "⏳ <b>When should it close?</b>\n\n"
    "Pick a button, or type a time the same way."
)
SCHEDULE_OPEN_NOW_BUTTON = "Open now"
SCHEDULE_CUSTOM_BUTTON = "Type a time"
DURATION_CUSTOM_BUTTON = "Type a length"
SCHEDULE_CANCEL_BUTTON = "Cancel"
SCHEDULE_CANCELLED = "Scheduling cancelled. The quiz is saved but won't open until you schedule it."
SCHEDULE_CLOSE_BEFORE_OPEN = "⚠️ The closing time must be after the opening time. Please pick again."
SCHEDULE_IN_THE_PAST = "⚠️ That time has already passed. Please pick a time in the future."
SCHEDULE_SAVE_FAILED = (
    "⚠️ I couldn't save the schedule. The quiz is stored — check /quizzes and try again."
)


def schedule_bad_time(reason: str) -> str:
    return f"⚠️ {escape(reason)}\n\nTry something like <code>8pm</code>, <code>tomorrow 7:30am</code> or <code>+2h</code>."


def schedule_confirmed(question_count: int, opens_at, closes_at, opened_now: bool) -> str:
    if opened_now:
        return (
            f"✅ <b>Quiz is now live</b> with {question_count} questions.\n\n"
            f"Closes: {format_moment(closes_at)}\n\n"
            "Members have been notified. Use /end_quiz to close it early."
        )
    return (
        f"✅ <b>Quiz scheduled</b> with {question_count} questions.\n\n"
        f"Opens: {format_moment(opens_at)}\n"
        f"Closes: {format_moment(closes_at)}\n\n"
        "Members will be notified when it opens. Use /quizzes to review it."
    )


# --- /quizzes (admin) --------------------------------------------------------
QUIZZES_NONE = "There are no quizzes yet. Use /generate_quiz to create one."
QUIZZES_NOT_AUTHORIZED = "Only admins can view the quiz schedule."


def quizzes_overview(open_quizzes, scheduled, recently_closed) -> str:
    text = "🗂️ <b>Quiz schedule</b>\n"

    text += "\n<b>Open now</b>\n"
    if open_quizzes:
        for quiz in open_quizzes:
            closes = format_moment(quiz.closesAt) if quiz.closesAt else "no closing time set"
            text += f"• {quiz_label(quiz.type)} — closes {closes}\n"
    else:
        text += "• none\n"

    text += "\n<b>Scheduled</b>\n"
    if scheduled:
        for quiz in scheduled:
            if quiz.opensAt:
                text += f"• {quiz_label(quiz.type)} — opens {format_moment(quiz.opensAt)}\n"
            else:
                text += f"• {quiz_label(quiz.type)} — ⚠️ no opening time set\n"
    else:
        text += "• none\n"

    if recently_closed:
        text += "\n<b>Recently closed</b>\n"
        for quiz in recently_closed:
            early = " (ended early)" if quiz.closedEarlyBy else ""
            text += f"• {quiz_label(quiz.type)}{early}\n"
    return text


# --- /end_quiz (admin) -------------------------------------------------------
END_QUIZ_NOT_AUTHORIZED = "Only admins can end a quiz."
END_QUIZ_NONE_OPEN = "There is no open quiz to end right now."
END_QUIZ_ASK = "Which quiz should I close now? Members will get the results straight away."
END_QUIZ_GONE = "That quiz is no longer open — someone may have closed it already."


def end_quiz_option(quiz) -> str:
    closes = format_moment(quiz.closesAt) if quiz.closesAt else "no closing time"
    return f"{quiz_label(quiz.type)} (closes {closes})"


def end_quiz_done(quiz, score_count: int) -> str:
    return (
        f"✅ <b>{quiz_label(quiz.type)} closed early.</b>\n\n"
        f"{score_count} member(s) took it. The results have been sent out."
    )


# --- /settings (admin) ------------------------------------------------------
SETTINGS_NOT_AUTHORIZED = "Only admins can change settings."
SETTINGS_HEADER = "⚙️ <b>Settings</b>\n\nTap a setting to change it. These take effect right away — no redeploy needed."
SETTINGS_CANCELLED = "No changes made."
SETTINGS_SAVE_FAILED = "⚠️ I couldn't save that. Nothing was changed — please try again."
SETTINGS_CANCEL_BUTTON = "Done"


def settings_ask_value(definition, current) -> str:
    text = f"⚙️ <b>{definition.label}</b>\n\nCurrent value: <code>{escape(definition.to_text(current))}</code>\n\n"
    if definition.hint:
        text += f"_{definition.hint}_\n\n"
    text += "Send the new value, or /cancel to leave it unchanged."
    return text


def settings_saved(definition, value) -> str:
    return f"✅ <b>{definition.label}</b> is now <code>{escape(definition.to_text(value))}</code>."


def settings_rejected(reason: str) -> str:
    return f"⚠️ {escape(reason)}\n\nSend another value, or /cancel to leave it unchanged."


def settings_option(definition, current) -> str:
    return f"{definition.label}: {definition.to_text(current)}"


# --- Temporary admins (admin) ------------------------------------------------
ADMIN_MANAGE_NOT_AUTHORIZED = (
    "Only a permanent admin can hand out or take back admin access."
)
MAKE_ADMIN_ASK_MEMBER = (
    "👤 <b>Who should get admin access?</b>\n\n"
    "Send part of their name, or their Telegram ID number.\n\n"
    "Send /cancel to stop."
)
MAKE_ADMIN_NO_MATCH = (
    "I couldn't find a member by that name. Try a different spelling, or send their "
    "Telegram ID number instead."
)
MAKE_ADMIN_PICK_MEMBER = "Which one did you mean?"
def make_admin_ask_duration(name: str) -> str:
    return (
        f"⏳ <b>How long should {escape(name)} have access?</b>\n\n"
        "Pick a button, or type a length such as <code>30m</code>, <code>4h</code> or <code>2d</code>."
    )
MAKE_ADMIN_CANCELLED = "No admin access was given."
MENU_EXPIRED = (
    "That menu is no longer active \u2014 the bot may have restarted. "
    "Please run the command again."
)
ADMIN_GRANT_SAVE_FAILED = "⚠️ I couldn't save that. Nothing was changed — please try again."

REVOKE_ADMIN_NONE = "No one currently has temporary admin access."
REVOKE_ADMIN_ASK = "Whose access should I end now?"
REVOKE_ADMIN_GONE = "Their access had already ended."

ADMINS_NONE_TEMPORARY = "No one has temporary access right now."


def admin_grant_rejected(reason: str) -> str:
    return f"⚠️ {escape(reason)}"


def admin_duration_rejected(reason: str) -> str:
    return f"⚠️ {escape(reason)}\n\nTry something like <code>30m</code>, <code>4h</code> or <code>2d</code>."


def member_name(user, telegram_id=None) -> str:
    """Plain display name. Button labels aren't HTML-parsed, so use this there."""
    if user is not None:
        return full_name(user)
    return f"ID {telegram_id}"


def member_label(user, telegram_id=None) -> str:
    """Escaped display name, for use inside an HTML message."""
    return escape(member_name(user, telegram_id))


def disambiguate(entries) -> list[tuple[str, str]]:
    """Turn (user, telegram_id) pairs into (telegram_id, label) pairs.

    Members often share a first name, so any label that would read the same
    as another gets its Telegram ID appended. Labels are plain text, for
    buttons; escape them before putting them in an HTML message.
    """
    names = [member_name(user, telegram_id) for user, telegram_id in entries]
    repeated = {name for name in names if names.count(name) > 1}
    return [
        (str(telegram_id), f"{name} \u00b7 {telegram_id}" if name in repeated else name)
        for (_, telegram_id), name in zip(entries, names)
    ]


def member_matches(term: str, shown: int, total: int) -> str:
    if total > shown:
        return (
            f"{total} members match \u201c{term}\u201d. Here are the first {shown} \u2014 "
            "send more of the name to narrow it down, or send their Telegram ID."
        )
    return f"{total} members match \u201c{term}\u201d. Which one did you mean?"


def admin_granted(label: str, until) -> str:
    return (
        f"✅ <b>{label}</b> is now an admin.\n\n"
        f"Access ends {format_moment(until)} ({format_duration_left(until)}).\n\n"
        "Use /admins to review, or /revoke_admin to end it sooner."
    )


def admin_granted_notice(until) -> str:
    """Sent to the member themselves."""
    return (
        "🔑 <b>You've been given admin access to Tefillah.</b>\n\n"
        f"It lasts until {format_moment(until)}.\n\n"
        "Check your command menu for what you can now do. "
        "Your access ends automatically — nothing to remember."
    )


def admin_revoked(label: str) -> str:
    return f"✅ <b>{label}</b> no longer has admin access."


ADMIN_REVOKED_NOTICE = (
    "🔒 Your admin access to Tefillah has ended. Thank you for helping out!"
)
ADMIN_EXPIRED_NOTICE = (
    "🔒 Your temporary admin access has now ended. Thank you for helping out!"
)


def admins_overview(permanent, temporary) -> str:
    """`permanent` and `temporary` are lists of (label, extra) pairs."""
    text = "🛡️ <b>Admins</b>\n\n<b>Permanent</b>\n"
    for label, extra in permanent:
        text += f"• {escape(label)}{extra}\n"

    text += "\n<b>Temporary</b>\n"
    if temporary:
        for label, extra in temporary:
            text += f"• {escape(label)}{extra}\n"
    else:
        text += "• none\n"

    text += "\nPermanent admins are set in the server's <code>.env</code> file. "
    text += "Temporary access is given with /make_admin."
    return text


# --- Weekly meeting reminders -----------------------------------------------
def meeting_reminder(service_day: str, pre_service_time: str,post_service_time: str | None = None,) -> str:
    reminder = (
        f"🔔 <b>REMINDER: {service_day.upper()} SERVICE TOMORROW!</b>\n\n"
        "Get ready for our time of prayer and fellowship.\n\n"
        f"🙏 <b>Pre-service Prayer:</b> {pre_service_time}\n"
    )

    if post_service_time:
        reminder += (f"🙏 <b>Post-service Prayer:</b> {post_service_time}\n")

    reminder += (
        "\nAbba looks forward to having you there!\n\n"
        "Stay prepared and stay connected. ❤️"
    )

    return reminder
# --- Love letters (admin) ----------------------------------------------------
LOVE_LETTERS_NOT_AUTHORIZED = "Only admins can send love letters."
LOVE_LETTERS_CANCELLED = "Love letters closed. Nothing was sent."
LOVE_LETTERS_SAVE_FAILED = "I couldn't save that letter. Nothing was changed - please try again."
LOVE_LETTERS_SEND_FAILED = (
    "Something went wrong while sending. Check the logs - some letters may "
    "already have gone out, so review before trying again."
)


def _letter_preview(body: str, limit: int = 90) -> str:
    text = " ".join(body.split())
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "…"


def love_letters_hub(week: str, letter_count: int, member_count: int, served: int) -> str:
    if letter_count:
        pool = f"📝 <b>{letter_count}</b> letter(s) ready for this week"
    else:
        pool = "📝 <b>No letters for this week yet</b> — add one first"
    return (
        "💌 <b>Love letters</b>\n\n"
        f"Week <b>{escape(week)}</b>\n"
        f"{pool}\n"
        f"👥 {member_count} member(s) can receive them\n"
        f"✅ {served} already had one this week"
    )


LOVE_LETTERS_ASK_TEXT = (
    "Send me the love letter text.\n\n"
    "Use <b>{name}</b> where the member's first name should go. If their name "
    "is missing it becomes \"prayer force member\".\n\n"
    "Send /cancel when you're finished."
)


def love_letter_saved(count: int, week: str) -> str:
    return (
        f"✅ Saved. This week ({escape(week)}) now has {count} letter(s).\n\n"
        "Send another, or /cancel when you're done."
    )


def love_letters_rejected(reason: str) -> str:
    return f"I couldn't save that letter: {escape(reason)}"


def love_letters_list(letters) -> str:
    if not letters:
        return "💌 No letters for this week yet. Add one with /add_letter."
    lines = [
        f"{index}. {escape(_letter_preview(letter.body, 120))}"
        for index, letter in enumerate(letters, start=1)
    ]
    return "💌 <b>This week's letters</b>\n\n" + "\n\n".join(lines)


def love_letters_preview(letter_count: int, member_count: int) -> str:
    return (
        f"Send this week's letters to <b>{member_count}</b> member(s)?\n\n"
        f"Each person gets one of the <b>{letter_count}</b> letters at random. "
        "Anyone who already received one this week will be skipped."
    )


def love_letters_report(report) -> str:
    return (
        "💌 <b>Love letters sent</b>\n\n"
        f"✅ Sent: {report.sent}\n"
        f"⚠️ Failed: {report.failed}\n"
        f"⏭️ Skipped (already had one): {report.skipped}\n\n"
        f"📝 In this week's pool: {report.pool_size}\n"
        f"👥 Members: {report.total}"
    )


LOVE_LETTERS_ASK_MEMBER = "Send me the member's name, or their Telegram ID."
LOVE_LETTERS_NO_MATCH = "I couldn't find anyone by that name. Try another spelling."
LOVE_LETTERS_MEMBER_GONE = "I lost track of who to send to. Please start again."
LOVE_LETTERS_LETTER_GONE = "That letter is no longer available."
LOVE_LETTERS_RANDOM_BUTTON = "🎲 Pick one at random"


def love_letters_choose_member(term: str, shown: int, total: int) -> str:
    if total > shown:
        return (
            f"<b>{total}</b> members match \"{escape(term)}\". "
            f"Showing the first {shown} — pick one, or send a fuller name."
        )
    return f"Which \"{escape(term)}\" did you mean?"


def love_letters_ask_letter(name: str, letter_count: int) -> str:
    return (
        f"Sending to <b>{escape(name)}</b>.\n\n"
        f"Which of this week's {letter_count} letter(s)?"
    )


def love_letters_confirm_delete(index: int, body: str) -> str:
    return (
        f"Remove letter {index}?\n\n"
        f"<i>{escape(_letter_preview(body, 300))}</i>\n\n"
        "It won't be sent to anyone. This only affects this week."
    )


def love_letter_deleted(count: int, body: str) -> str:
    return (
        f"🗑 Removed: <i>{escape(_letter_preview(body, 120))}</i>\n\n"
        f"This week now has {count} letter(s)."
    )


def letter_option(index: int, body: str) -> str:
    return f"{index}. {_letter_preview(body, 40)}"


def love_letters_direct_sent(name: str, body: str) -> str:
    return (
        f"✅ Sent to <b>{escape(name)}</b>.\n\n"
        f"<i>{escape(_letter_preview(body, 200))}</i>"
    )


# --- Sessions ----------------------------------------------------------------
NEW_SESSION_NOT_AUTHORIZED = "Only a permanent admin can start a new session."
NEW_SESSION_CANCELLED = "Nothing changed. The session is the same as before."
NEW_SESSION_CONFIRM_BUTTON = "Yes, start it"
SESSION_JOIN_BUTTON = "✅ Yes, count me in"
SESSION_LEAVE_BUTTON = "I've moved on"
SESSION_INVITE_OLD = "That question was for an earlier session, so nothing changed."


def new_session_ask(current: str, member_count: int, suggested: str) -> str:
    return (
        f"🗓 <b>The current session is {escape(current)}</b> "
        f"with {member_count} active member(s).\n\n"
        f"Tap below to start <b>{escape(suggested)}</b>, or type another one, like "
        "<code>2026/2027</code>.\n\n"
        "Send /cancel to stop."
    )


def new_session_rejected(reason: str) -> str:
    return f"⚠️ {escape(reason)}"


def new_session_confirm(previous: str, new: str, member_count: int) -> str:
    return (
        f"Start <b>{escape(new)}</b>?\n\n"
        f"Broadcasts, reminders, birthdays and love letters will only go to people in {escape(new)}. "
        f"The {member_count} member(s) of {escape(previous)} will each be asked whether "
        "they're continuing. Anyone who says no, or doesn't answer, stops getting messages.\n\n"
        "Nobody's history is deleted."
    )


def new_session_started(new: str, sent: int, failed: int) -> str:
    text = f"✅ <b>{escape(new)}</b> has started. I asked {sent} member(s) whether they're continuing."
    if failed:
        text += f"\n\n{failed} couldn't be reached (they may have blocked the bot)."
    return text


def session_invite(new: str, name: str) -> str:
    return (
        f"Hi {escape(name)}! 🙏\n\n"
        f"A new Prayer Force session, <b>{escape(new)}</b>, has started.\n\n"
        "Are you still part of us this session? If you are, tap below to keep getting "
        "meeting reminders, quizzes and updates."
    )


def session_joined(session: str) -> str:
    return f"🎉 Welcome to {escape(session)}! You'll keep getting updates."


def session_left(session: str) -> str:
    return (
        f"Thank you for everything. You won't get {escape(session)} updates.\n\n"
        "If that changes, just send /start."
    )


# --- Members (admin) ---------------------------------------------------------
MEMBERS_NOT_AUTHORIZED = "Only admins can see member numbers."
MEMBERS_PRIVATE_ONLY = "Member details are only shown in a private chat with me."
MEMBERS_EXPORT_NOT_AUTHORIZED = "Only a permanent admin can download the member list, in a private chat."
MEMBERS_EXPORT_PREPARING = "Preparing the list..."
MEMBERS_EXPORT_FAILED = "⚠️ I couldn't build the member list. Please try again."
MEMBERS_EXPORT_BUTTON = "📄 Download member list"


def members_summary(summary, can_export: bool) -> str:
    text = (
        f"👥 <b>Members in {escape(summary.session)}</b>\n\n"
        f"Active: <b>{summary.active}</b>\n"
        f"Said they've moved on: {summary.left}\n"
        f"Everyone who has ever used the bot: {summary.all_time}"
    )
    if can_export:
        text += "\n\nThe list has members' names. Please keep it private."
    return text


def members_export_caption(rows: int) -> str:
    return f"{rows} active member(s). Please don't share this file."
