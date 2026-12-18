# File generated from our OpenAPI spec by Scalar. See README.md for details.

from pydantic import Field as FieldInfo

from .._models import BaseModel

from .public_paycheck_payroll import PublicPaycheckPayroll
from .public_paycheck_worker import PublicPaycheckWorker
from .public_paycheck_status import PublicPaycheckStatus
from .public_paycheck_payment_method import PublicPaycheckPaymentMethod
from .public_paycheck_summary_totals import PublicPaycheckSummaryTotals

__all__ = ["PublicPaycheckSummary"]


class PublicPaycheckSummary(BaseModel):
    """A compact per-worker paycheck within a payroll."""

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

    totals: PublicPaycheckSummaryTotals
    """Net pay grouped by calculation currency and converted to payroll funding currency."""
