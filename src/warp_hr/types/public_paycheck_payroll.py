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

__all__ = ["PublicPaycheckPayroll"]


class PublicPaycheckPayroll(BaseModel):
    """The parent payroll context for a paycheck."""

    id: str
    """The tag of the payroll."""

    type: PublicPayrollType
    """Whether this paycheck is calculated through US or global payroll."""

    subtype: PublicPayrollSubtype
    """The business purpose of the payroll containing this paycheck."""

    status: PublicPayrollStatus
    """The current status of the parent payroll."""

    funding_currency: PublicPayrollCurrency = FieldInfo(alias="fundingCurrency")
    """The currency the employer uses to fund the parent payroll."""

    pay_period: PublicPayPeriod = FieldInfo(alias="payPeriod")
    """The work period covered by the parent payroll."""

    pay_frequency: Optional[PublicPayFrequency] = FieldInfo(alias="payFrequency", default=None)
    """The cadence at which workers are paid."""
