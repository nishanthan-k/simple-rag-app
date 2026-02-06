from typing import Generic, Optional, TypeVar
from pydantic import BaseModel, Field

T = TypeVar("T")


class ApiResponse(BaseModel, Generic[T]):
    success: bool
    message: str
    data: Optional[T] = Field(default=None)
    error: Optional[dict] = Field(default=None)

    class Config:
        orm_mode = True
        extra = "ignore"
        json_encoders = {
            dict: lambda v: v
        }

    def dict(self, **kwargs):
        """
        Override dict() so None fields are excluded automatically
        """
        kwargs.setdefault("exclude_none", True)
        return super().dict(**kwargs)

    @classmethod
    def success_response(
        cls,
        message: str = "OK",
        data: Optional[T] = None
    ):
        return cls(
            success=True,
            message=message,
            data=data
        )

    @classmethod
    def error_response(
        cls,
        message: str,
        code: str,
        details: Optional[str] = None
    ):
        return cls(
            success=False,
            message=message,
            error={
                "code": code,
                "details": details
            }
        )
