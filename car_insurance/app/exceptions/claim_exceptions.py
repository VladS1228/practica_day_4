from starlette import status

from app.utils.custom_exception import AppException


class ClaimValidationError(AppException):
    def __init__(self, message: str):
        super().__init__(
            message=message,
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            error_code="claim_validation_error",
        )