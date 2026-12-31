
from typing import Optional, Literal
from pydantic import BaseModel, Field

class RoadParameters(BaseModel):

    project_name: Optional[str] = None

    road_type: Optional[
        Literal["Flexible", "Rigid"]
    ] = None

    number_of_lanes: Optional[int] = Field(
        default=None,
        ge=1,
        le=6
    )

    carriageway_width: Optional[float] = Field(
        default=None,
        ge=3,
        le=24
    )

    shoulder_left: Optional[float] = Field(
        default=None,
        ge=0,
        le=5
    )

    shoulder_right: Optional[float] = Field(
        default=None,
        ge=0,
        le=5
    )

REQUIRED_FIELDS = [
    "project_name",
    "road_type",
    "number_of_lanes",
    "carriageway_width",
    "shoulder_left",
    "shoulder_right"
]