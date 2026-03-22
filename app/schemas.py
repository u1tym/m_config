from typing import Self

from pydantic import BaseModel, ConfigDict, Field, model_validator


class SettingsUpdateBody(BaseModel):
    """
    Request body: `id` (must be 0) plus arbitrary keyword → value entries (strings only).
    """

    model_config = ConfigDict(extra="allow")

    id: int = Field(description="Must be 0 (shared user).")

    @model_validator(mode="after")
    def extra_values_must_be_str(self) -> Self:
        extra = self.__pydantic_extra__ or {}
        for key, val in extra.items():
            if not isinstance(val, str):
                raise ValueError(f"Setting {key!r} must be a string, got {type(val).__name__}")
        return self

    def setting_pairs(self) -> dict[str, str]:
        return dict(self.__pydantic_extra__ or {})
