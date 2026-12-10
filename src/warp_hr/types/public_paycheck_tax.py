# File generated from our OpenAPI spec by Scalar. See README.md for details.

from typing import Optional

from .._models import BaseModel

from .public_tax_payer import PublicTaxPayer
from .public_payroll_currency import PublicPayrollCurrency

__all__ = ["PublicPaycheckTax", "Amount"]


class Amount(BaseModel):
    amount: int
    """minor units — cents, e.g. 2345 for $23.45"""

    currency: PublicPayrollCurrency
    """The ISO 4217 currency of this amount."""

    display: str
    """The server-formatted display string for the amount in its currency."""


class PublicPaycheckTax(BaseModel):
    """One tax calculation line. Lines have no durable public identity."""

    payer: PublicTaxPayer
    """The party responsible for this tax amount."""

    amount: Amount
    """The tax amount attributed to the party identified by payer, expressed in the amount's currency. A negative amount is a tax refund on a correction."""

    description: Optional[str] = None
