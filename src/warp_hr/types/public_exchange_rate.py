# File generated from our OpenAPI spec by Scalar. See README.md for details.

from pydantic import Field as FieldInfo

from .._models import BaseModel

from .public_payroll_currency import PublicPayrollCurrency
from .public_exchange_rate_value import PublicExchangeRateValue

__all__ = ["PublicExchangeRate"]


class PublicExchangeRate(BaseModel):
    """A directed exchange rate where a fromCurrency major-unit amount multiplied by rate equals its toCurrency equivalent."""

    from_currency: PublicPayrollCurrency = FieldInfo(alias="fromCurrency")
    """The currency being converted."""

    to_currency: PublicPayrollCurrency = FieldInfo(alias="toCurrency")
    """The parent payroll's funding currency."""

    rate: PublicExchangeRateValue
    """The multiplier used to convert a major-unit amount from fromCurrency into its toCurrency equivalent."""
