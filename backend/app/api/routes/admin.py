from typing import Annotated

from fastapi import APIRouter, Depends

from app.api.dependencies import require_admin
from app.models.user import User

router = APIRouter(prefix="/admin", tags=["administration"])


@router.get("/access-check")
def admin_access_check(current_admin: Annotated[User, Depends(require_admin)]) -> dict[str, str]:
    return {"status": "authorized", "message": "Administrator access confirmed"}
