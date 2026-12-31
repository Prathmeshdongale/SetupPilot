
from pydantic import ValidationError

from app.schemas import (
    RoadParameters,
    REQUIRED_FIELDS
)

def validate_parameters(data):

    try:

        parameters = RoadParameters.model_validate(data)

        validated_data = parameters.model_dump()

        errors = []

        for field in REQUIRED_FIELDS:

            if validated_data.get(field) is None:

                errors.append(
                    f"{field} is required"
                )

        if errors:

            return {
                "valid": False,
                "missing_fields": [
                    field
                    for field in REQUIRED_FIELDS
                    if validated_data.get(field) is None
                ],
                "errors": errors,
                "data": validated_data
            }

        return {
            "valid": True,
            "missing_fields": [],
            "errors": [],
            "data": validated_data
        }

    except ValidationError as error:

        return {
            "valid": False,
            "missing_fields": [],
            "errors": error.errors(),
            "data": None
        }