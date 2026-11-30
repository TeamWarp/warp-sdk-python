# File generated from our OpenAPI spec by Scalar. See README.md for details.

from __future__ import annotations

from typing import Optional

from pydantic import Field as FieldInfo

from .._models import BaseModel

from .public_paycheck_payroll import PublicPaycheckPayroll
from .public_paycheck_worker import PublicPaycheckWorker
from .public_paycheck_status import PublicPaycheckStatus
from .public_paycheck_payment_method import PublicPaycheckPaymentMethod
from .public_paycheck_detail_totals import PublicPaycheckDetailTotals
from .public_payroll_currency import PublicPayrollCurrency

__all__ = [
    "PublicPaycheckDetail",
    "YearToDate",
    "YearToDateTotals",
    "YearToDateTotalsGrossPay",
    "YearToDateTotalsNetPay",
    "YearToDateTotalsWorkerTaxes",
    "YearToDateTotalsWorkerBenefitContributions",
    "YearToDateTotalsReimbursements",
    "YearToDateTotalsPostTaxDeductions",
]


class YearToDateTotalsPostTaxDeductions(BaseModel):
    amount: int
    """minor units — cents, e.g. 2345 for $23.45"""

    currency: PublicPayrollCurrency
    """The ISO 4217 currency of this amount."""

    display: str
    """The server-formatted display string for the amount in its currency."""


class YearToDateTotalsReimbursements(BaseModel):
    amount: int
    """minor units — cents, e.g. 2345 for $23.45"""

    currency: PublicPayrollCurrency
    """The ISO 4217 currency of this amount."""

    display: str
    """The server-formatted display string for the amount in its currency."""


class YearToDateTotalsWorkerBenefitContributions(BaseModel):
    amount: int
    """minor units — cents, e.g. 2345 for $23.45"""

    currency: PublicPayrollCurrency
    """The ISO 4217 currency of this amount."""

    display: str
    """The server-formatted display string for the amount in its currency."""


class YearToDateTotalsWorkerTaxes(BaseModel):
    amount: int
    """minor units — cents, e.g. 2345 for $23.45"""

    currency: PublicPayrollCurrency
    """The ISO 4217 currency of this amount."""

    display: str
    """The server-formatted display string for the amount in its currency."""


class YearToDateTotalsNetPay(BaseModel):
    amount: int
    """minor units — cents, e.g. 2345 for $23.45"""

    currency: PublicPayrollCurrency
    """The ISO 4217 currency of this amount."""

    display: str
    """The server-formatted display string for the amount in its currency."""


class YearToDateTotalsGrossPay(BaseModel):
    amount: int
    """minor units — cents, e.g. 2345 for $23.45"""

    currency: PublicPayrollCurrency
    """The ISO 4217 currency of this amount."""

    display: str
    """The server-formatted display string for the amount in its currency."""


class YearToDateTotals(BaseModel):
    gross_pay: YearToDateTotalsGrossPay = FieldInfo(alias="grossPay")
    """Gross earnings year-to-date for the selected paystub."""

    net_pay: YearToDateTotalsNetPay = FieldInfo(alias="netPay")
    """Net pay year-to-date for the selected paystub."""

    worker_taxes: YearToDateTotalsWorkerTaxes = FieldInfo(alias="workerTaxes")
    """Employee taxes withheld year-to-date for the selected paystub."""

    worker_benefit_contributions: YearToDateTotalsWorkerBenefitContributions = FieldInfo(
        alias="workerBenefitContributions"
    )
    """Employee benefit contributions year-to-date for the selected paystub."""

    reimbursements: YearToDateTotalsReimbursements
    """Reimbursements year-to-date for the selected paystub."""

    post_tax_deductions: YearToDateTotalsPostTaxDeductions = FieldInfo(alias="postTaxDeductions")
    """Post-tax deductions year-to-date for the selected paystub."""


class YearToDate(BaseModel):
    as_of_date: str = FieldInfo(alias="asOfDate")

    totals: YearToDateTotals
    """Provider-reported employee YTD category totals, in signed USD cents."""

    earnings: object

    taxes: object

    benefits: object

    reimbursements: object

    deductions: object


class PublicPaycheckDetail(BaseModel):
    """A paycheck with currency-specific calculation lines, totals grouped by currency, and authoritative parent-payroll funding-currency totals. Source currencies for expenses, benefits, or other inputs are outside this payroll-calculation resource."""

    id: str
    """The tag of the paycheck."""

    payroll: PublicPaycheckPayroll
    """The payroll containing this paycheck."""

    worker: PublicPaycheckWorker
    """The worker and classification associated with this paycheck."""

    status: PublicPaycheckStatus
    """The paycheck's current processing status."""

    payday: str

    payment_method: PublicPaycheckPaymentMethod = FieldInfo(alias="paymentMethod")
    """How this paycheck is intended to be delivered."""

    totals: PublicPaycheckDetailTotals
    """Category totals grouped by calculation currency and converted to payroll funding currency."""

    year_to_date: Optional[YearToDate] = FieldInfo(alias="yearToDate", default=None)
    """Employee YTD amounts for the selected US W-2 paystub. Groups with a nonzero current or YTD amount are included, including historical-only groups with no amount on this paycheck."""

    description: Optional[str] = None

    exchange_rates: object = FieldInfo(alias="exchangeRates")

    reported_hours: Optional[float] = FieldInfo(alias="reportedHours", default=None)

    earnings: object

    reimbursements: object

    deductions: object

    benefits: object

    taxes: object
