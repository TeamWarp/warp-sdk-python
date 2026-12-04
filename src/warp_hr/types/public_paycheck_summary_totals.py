# File generated from our OpenAPI spec by Scalar. See README.md for details.

from pydantic import Field as FieldInfo

from .._models import BaseModel

from .public_paycheck_summary_currency_totals import PublicPaycheckSummaryCurrencyTotals

__all__ = ["PublicPaycheckSummaryTotals"]


class PublicPaycheckSummaryTotals(BaseModel):
    """Compact paycheck totals in calculation and payroll funding currencies."""

    by_currency: object = FieldInfo(alias="byCurrency")

    in_funding_currency: PublicPaycheckSummaryCurrencyTotals = FieldInfo(alias="inFundingCurrency")
    """Authoritative totals converted to the parent payroll funding currency after per-currency subtotaling and rounding."""
