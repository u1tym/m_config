from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db_session
from app.models import ConfigValue
from app.schemas import SettingsUpdateBody

router = APIRouter(prefix="/settings", tags=["settings"])

SHARED_USER_ID: int = 0


@router.get(
    "",
    summary="Get shared user settings",
    response_model=dict[str, str],
    response_model_exclude_none=False,
)
async def get_shared_settings(
    session: Annotated[AsyncSession, Depends(get_db_session)],
) -> dict[str, str]:
    """Return all `config.value` rows for `id = 0` as a keyword → value object."""
    result = await session.execute(
        select(ConfigValue.keyword, ConfigValue.value).where(ConfigValue.id == SHARED_USER_ID)
    )
    rows: list[tuple[str, str]] = list(result.all())
    return {keyword: value for keyword, value in rows}


@router.put(
    "",
    summary="Update shared user settings",
    status_code=status.HTTP_200_OK,
)
async def update_shared_settings(
    body: SettingsUpdateBody,
    session: Annotated[AsyncSession, Depends(get_db_session)],
) -> dict[str, str | int]:
    """Update values for the given keywords for `id = 0`. `id` in body must be 0."""
    if body.id != SHARED_USER_ID:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"id must be {SHARED_USER_ID} (shared user); got {body.id}",
        )
    pairs = body.setting_pairs()
    if not pairs:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="No keyword/value fields to update (besides id).",
        )

    rows = [
        {"id": SHARED_USER_ID, "keyword": keyword, "value": value}
        for keyword, value in pairs.items()
    ]
    stmt = insert(ConfigValue).values(rows)
    stmt = stmt.on_conflict_do_update(
        index_elements=[ConfigValue.id, ConfigValue.keyword],
        set_={"value": stmt.excluded.value},
    )
    await session.execute(stmt)
    await session.commit()
    return {"updated": len(pairs), "id": SHARED_USER_ID}
