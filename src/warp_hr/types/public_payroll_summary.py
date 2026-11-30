# File generated from our OpenAPI spec by Scalar. See README.md for details.

from typing import Optional

from pydantic import Field as FieldInfo

from .._models import BaseModel

from .public_payroll_type import PublicPayrollType
from .public_payroll_subtype import PublicPayrollSubtype
from .public_payroll_status import PublicPayrollStatus
from .public_payroll_currency import PublicPayrollCurrency
from .public_pay_period import PublicPayPeriod
from .public_pay_frequency import PublicPayFrequency
from .public_funding_payroll_totals import PublicFundingPayrollTotals

__all__ = ["PublicPayrollSummary"]


class PublicPayrollSummary(BaseModel):
    """A compact payroll run with employer-facing totals expressed in fundingCurrency, the currency used to fund the payroll."""

    id: str
    """The tag of the payroll."""

    type: PublicPayrollType
    """Whether this payroll is calculated through US or global payroll."""

    subtype: PublicPayrollSubtype
    """The business purpose of this payroll."""

    status: PublicPayrollStatus
    """The current processing status of this payroll."""

    funding_currency: PublicPayrollCurrency = FieldInfo(alias="fundingCurrency")
    """The currency the employer uses to fund the payroll. Every amount in totals uses this currency."""

    payday: str

    pay_period: PublicPayPeriod = FieldInfo(alias="payPeriod")
    """The inclusive work period covered by this payroll."""

    pay_frequency: Optional[PublicPayFrequency] = FieldInfo(alias="payFrequency", default=None)
    """The cadence at which workers are paid."""

    description: Optional[str] = None

    approval_deadline: Optional[str] = FieldInfo(alias="approvalDeadline", default=None)

    paycheck_count: int = FieldInfo(alias="paycheckCount")

    totals: PublicFundingPayrollTotals
    """Employer-facing payroll totals expressed in fundingCurrency."""
