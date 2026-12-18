"""Member numbers and the downloadable member list for admins.

The list holds personal details, so it is built in memory and handed
straight to Telegram: nothing is written to disk or logged.
"""
import csv
import io
import logging

from database.prisma_connect import db
from repositories import membership_repository
from services import session_service

logger = logging.getLogger(__name__)

COLUMNS = ["First name", "Last name"]

# Spreadsheet apps run a cell starting with these as a formula. A member could
# set their Telegram name to "=HYPERLINK(...)" and have it run when an admin
# opens the file, so such cells are prefixed with ' to keep them as text.
FORMULA_STARTS = ("=", "+", "-", "@", "\t", "\r")


class Summary:
    def __init__(self, session: str, active: int, left: int, all_time: int):
        self.session = session
        self.active = active
        self.left = left
        self.all_time = all_time


async def summary() -> Summary:
    session = session_service.current()
    return Summary(
        session=session,
        active=await membership_repository.count(session, True),
        left=await membership_repository.count(session, False),
        all_time=await db.user.count(),
    )


def _safe(value) -> str:
    text = "" if value is None else str(value)
    return f"'{text}" if text.startswith(FORMULA_STARTS) else text


async def export_csv() -> tuple[str, bytes, int]:
    """The current session's active members as CSV. Returns (filename, data, row count)."""
    session = session_service.current()
    members = await membership_repository.list_active_names(session)

    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow(COLUMNS)
    for member in members:
        writer.writerow([_safe(member.firstName), _safe(member.lastName)])

    filename = f"prayer-force-members-{session.replace('/', '-')}.csv"
    # utf-8-sig so Excel shows names with accents and emoji correctly.
    return filename, buffer.getvalue().encode("utf-8-sig"), len(members)
