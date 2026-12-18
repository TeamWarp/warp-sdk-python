# File generated from our OpenAPI spec by Scalar. See README.md for details.

from __future__ import annotations

from typing import List
from typing_extensions import Annotated, TypedDict

from .._utils import PropertyInfo

from .public_payroll_type import PublicPayrollType
from .public_payroll_subtype import PublicPayrollSubtype
from .public_payroll_status import PublicPayrollStatus
from .public_pay_frequency import PublicPayFrequency

__all__ = ["PayrollListParams"]


class PayrollListParams(TypedDict, total=False):
    limit: str
    """The maximum number of payrolls to return, from 1 to 50."""

    after_id: Annotated[str, PropertyInfo(alias="afterId")]
    """Return payrolls after this payroll ID in the stable cursor order. Cannot be used with beforeId."""

    before_id: Annotated[str, PropertyInfo(alias="beforeId")]
    """Return payrolls before this payroll ID in the stable cursor order. Cannot be used with afterId."""

    types: List[PublicPayrollType]
    """Payroll calculation types to include."""

    subtypes: List[PublicPayrollSubtype]
    """Payroll subtypes to include."""

    statuses: List[PublicPayrollStatus]
    """Lifecycle statuses to include. Omit to include every status."""

    pay_frequencies: Annotated[List[PublicPayFrequency], PropertyInfo(alias="payFrequencies")]
    """Pay cadences to include."""

    payday_on_or_after: Annotated[str, PropertyInfo(alias="paydayOnOrAfter")]
    """Inclusive start of the half-open payday range."""

    payday_before: Annotated[str, PropertyInfo(alias="paydayBefore")]
    """Exclusive end of the half-open payday range."""

    pay_period_end_on_or_after: Annotated[str, PropertyInfo(alias="payPeriodEndOnOrAfter")]
    """Inclusive start of the half-open pay-period-end range."""

    pay_period_end_before: Annotated[str, PropertyInfo(alias="payPeriodEndBefore")]
    """Exclusive end of the half-open pay-period-end range."""
