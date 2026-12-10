# File generated from our OpenAPI spec by Scalar. See README.md for details.

from __future__ import annotations

from typing import List
from typing_extensions import Annotated, Literal, TypedDict

from .._utils import PropertyInfo

__all__ = ["OfferListParams"]


class OfferListParams(TypedDict, total=False):
    limit: str

    after_id: Annotated[str, PropertyInfo(alias="afterId")]
    """The tag of the offer."""

    before_id: Annotated[str, PropertyInfo(alias="beforeId")]
    """The tag of the offer."""

    statuses: List[Literal["draft", "sent", "accepted", "void", "expired"]]

    worker_types: Annotated[
        List[Literal["employee", "us_contractor", "global_contractor", "eor_employee"]],
        PropertyInfo(alias="workerTypes"),
    ]

    candidate_email: Annotated[str, PropertyInfo(alias="candidateEmail")]
    """An email with a reasonably valid regex (based on RFC 5321 atext characters)"""
