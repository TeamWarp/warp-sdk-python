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
from .public_payroll_detail_totals import PublicPayrollDetailTotals
from .public_payroll_funding_method import PublicPayrollFundingMethod
from .public_payroll_timeline import PublicPayrollTimeline

__all__ = ["PublicPayrollDetail"]


class PublicPayrollDetail(BaseModel):
    """A payroll run with funding and lifecycle details. Every amount in totals is expressed in fundingCurrency; line-derived categories are converted and rounded per paycheck before aggregation, while netPay remains provider-authoritative."""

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

    totals: PublicPayrollDetailTotals
    """Employer-facing payroll totals and the provider-reported cash requirement."""

    funding_method: PublicPayrollFundingMethod = FieldInfo(alias="fundingMethod")
    """How the employer funds this payroll."""

    reopen_deadline: Optional[str] = FieldInfo(alias="reopenDeadline", default=None)

    timeline: PublicPayrollTimeline
    """Approval timing for this payroll."""
