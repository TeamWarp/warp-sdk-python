# File generated from our OpenAPI spec by Scalar. See README.md for details.

from __future__ import annotations

from typing import List
from typing_extensions import Annotated, Literal, TypedDict
from ..._types import SequenceNotStr

from ..._utils import PropertyInfo

from .public_health_plan_status import PublicHealthPlanStatus

__all__ = ["HealthPlanListParams"]


class HealthPlanListParams(TypedDict, total=False):
    limit: str

    after_id: Annotated[str, PropertyInfo(alias="afterId")]
    """The tag of a company health plan."""

    before_id: Annotated[str, PropertyInfo(alias="beforeId")]
    """The tag of a company health plan."""

    types: List[
        Literal[
            "medical",
            "dental",
            "vision",
            "life",
            "short_term_disability",
            "long_term_disability",
            "accident",
            "critical_illness",
            "hospital",
            "voluntary_life",
            "miscellaneous",
        ]
    ]

    statuses: List[PublicHealthPlanStatus]

    carrier_ids: Annotated[SequenceNotStr[str], PropertyInfo(alias="carrierIds")]
