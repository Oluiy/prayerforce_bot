from prisma.models import User

User.create_partial("UserListItem",
    include={"firstName", "lastName"}
)

