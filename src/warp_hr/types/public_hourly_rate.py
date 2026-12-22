# File generated from our OpenAPI spec by Scalar. See README.md for details.

from typing_extensions import Literal

from .._models import BaseModel

from .public_hourly_rate_amount import PublicHourlyRateAmount
from .public_payroll_currency import PublicPayrollCurrency

__all__ = ["PublicHourlyRate"]


class PublicHourlyRate(BaseModel):
    """A non-negative major-unit hourly rate. The earning amount remains authoritative."""

    amount: PublicHourlyRateAmount
    """The exact hourly rate in major currency units. This is a decimal string because rates may carry sub-minor-unit precision."""

    currency: PublicPayrollCurrency
    """The currency of the hourly rate."""

    per: Literal["hour"]
