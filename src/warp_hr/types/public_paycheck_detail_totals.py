# File generated from our OpenAPI spec by Scalar. See README.md for details.

from pydantic import Field as FieldInfo

from .._models import BaseModel

from .public_paycheck_currency_totals import PublicPaycheckCurrencyTotals

__all__ = ["PublicPaycheckDetailTotals"]


class PublicPaycheckDetailTotals(BaseModel):
    """Detailed paycheck totals in calculation and payroll funding currencies."""

    by_currency: object = FieldInfo(alias="byCurrency")

    in_funding_currency: PublicPaycheckCurrencyTotals = FieldInfo(alias="inFundingCurrency")
    """Authoritative category totals in the parent payroll funding currency. Each category is subtotaled by calculation currency, converted once, rounded to funding-currency minor units, and then summed."""
