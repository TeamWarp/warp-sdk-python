# File generated from our OpenAPI spec by Scalar. See README.md for details.

from typing import Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

from .public_hourly_rate import PublicHourlyRate
from .public_payroll_currency import PublicPayrollCurrency
from .public_payroll_money_amount import PublicPayrollMoneyAmount

__all__ = ["PublicPaycheckEarning", "Amount", "SourceRate", "EarningCode"]


class EarningCode(BaseModel):
    id: str
    """The custom earning code id."""

    name: str
    """The display name of the custom earning code."""

    type: Literal[
        "hourly",
        "salaried",
        "overtime",
        "double_overtime",
        "paid_holiday",
        "pto",
        "sick",
        "commission",
        "bonus",
        "severance",
        "non_hourly_regular",
        "fixed",
        "group_term_life",
        "other_imputed",
        "2_percent_shareholder_benefits",
        "paycheck_tips",
    ]
    """The underlying earning type that determines payroll and tax treatment."""


class SourceRate(BaseModel):
    amount: PublicPayrollMoneyAmount
    """The compensation rate amount before pay-period proration."""

    basis: Literal["yearly", "monthly", "weekly", "hourly"]


class Amount(BaseModel):
    amount: int
    """minor units — cents, e.g. 2345 for $23.45"""

    currency: PublicPayrollCurrency
    """The ISO 4217 currency of this amount."""

    display: str
    """The server-formatted display string for the amount in its currency."""


class PublicPaycheckEarning(BaseModel):
    """One earning calculation line. Lines have no durable public identity."""

    type: Literal[
        "hourly",
        "salaried",
        "overtime",
        "double_overtime",
        "paid_holiday",
        "pto",
        "sick",
        "commission",
        "bonus",
        "severance",
        "non_hourly_regular",
        "fixed",
        "group_term_life",
        "other_imputed",
        "2_percent_shareholder_benefits",
        "paycheck_tips",
    ]

    workplace_id: Optional[str] = FieldInfo(alias="workplaceId", default=None)
    """Public workplace identifier"""

    amount: Amount
    """The gross earnings attributed to this line in the amount's currency. A negative line is a clawback."""

    hours: Optional[float] = None

    hourly_rate: Optional[PublicHourlyRate] = FieldInfo(alias="hourlyRate", default=None)
    """A non-negative major-unit hourly rate. The earning amount remains authoritative."""

    source_rate: Optional[SourceRate] = FieldInfo(alias="sourceRate", default=None)
    """The effective compensation rate captured when the earning was saved, before proration."""

    description: Optional[str] = None

    earning_code: Optional[EarningCode] = FieldInfo(alias="earningCode", default=None)
    """A reference to a custom earning code."""
