# Changelog

## [0.5.0](https://github.com/TeamWarp/warp-sdk-python/compare/v0.4.0...v0.5.0) (2026-12-22)


### ⚠ BREAKING CHANGES

* **api:** 10 breaking changes to the SDK surface.
    - types-classes `types/benefits/deduction_create_params.py:PlanUnionMember0` — class only in before (breaking: removed; PlanHealthPlan, PlanRetirementPlan appeared in its place, likely a rename)
    - types-classes `types/benefits/deduction_create_params.py:PlanUnionMember1` — class only in before (breaking: removed; PlanHealthPlan, PlanRetirementPlan appeared in its place, likely a rename)
    - types-classes `types/custom_field_upsert_value_params.py:ValueUnionMember0` — class only in before (breaking: removed; ValueMultiSelect, ValuePercentage, ValueCurrency (and 5 more) appeared in its place, likely a rename)
    - …and 7 more breaking changes (see the commit body)
* **api:** 4 breaking changes to the SDK surface.
    - types-files `types/benefits/public_benefit_deduction_1.py` — type file only in before (1 member: 0 matched by name and kind elsewhere in after, 1 not found) (breaking: the new snapshot no longer has it)
    - types-files `types/benefits/public_retirement_plan_1.py` — type file only in before (1 member: 0 matched by name and kind elsewhere in after, 1 not found) (breaking: the new snapshot no longer has it)
    - types-classes `types/benefits/__init__.py:PublicBenefitDeduction1` — reexport only in before (breaking: the new snapshot no longer has it)
    - …and 1 more breaking change (see the commit body)
* **api:** 10 breaking changes to the SDK surface.
    - types-classes `types/benefits/deduction_create_params.py:Plan2` — class only in before (breaking: removed; PlanUnionMember0, PlanUnionMember1 appeared in its place, likely a rename)
    - types-classes `types/benefits/deduction_create_params.py:Plan3` — class only in before (breaking: removed; PlanUnionMember0, PlanUnionMember1 appeared in its place, likely a rename)
    - types-classes `types/custom_field_upsert_value_params.py:Value2` — class only in before (breaking: removed; ValueUnionMember2, ValueUnionMember0, ValueUnionMember1 (and 5 more) appeared in its place, likely a rename)
    - …and 7 more breaking changes (see the commit body)
* **api:** 127 breaking changes to the SDK surface.
    - response-shape `GET v1/pay_splits→.data[]|PublicPercentagePaySplit.status` — shape kinds differ (enum vs struct) (breaking: changed in a way existing callers can observe)
    - response-shape `GET v1/pay_splits→.data[]|PublicAmountPaySplit.status` — shape kinds differ (enum vs struct) (breaking: changed in a way existing callers can observe)
    - response-shape `GET v1/paychecks/{p}→.payroll.type` — shape kinds differ (enum vs struct) (breaking: changed in a way existing callers can observe)
    - response-shape `GET v1/paychecks/{p}→.payroll.subtype` — shape kinds differ (enum vs struct) (breaking: changed in a way existing callers can observe)
    - response-shape `GET v1/paychecks/{p}→.payroll.status` — shape kinds differ (enum vs struct) (breaking: changed in a way existing callers can observe)
    - response-shape `GET v1/paychecks/{p}→.payroll.fundingCurrency` — shape kinds differ (enum vs struct) (breaking: changed in a way existing callers can observe)
    - response-shape `GET v1/paychecks/{p}→.status` — shape kinds differ (enum vs struct) (breaking: changed in a way existing callers can observe)
    - response-shape `GET v1/paychecks/{p}→.paymentMethod` — shape kinds differ (enum vs struct) (breaking: changed in a way existing callers can observe)
    - response-shape `GET v1/paychecks/{p}→.totals.inFundingCurrency.currency` — shape kinds differ (enum vs struct) (breaking: changed in a way existing callers can observe)
    - response-shape `GET v1/paychecks/{p}→.yearToDate.totals.grossPay.currency` — shape kinds differ (enum vs struct) (breaking: changed in a way existing callers can observe)
    - response-shape `GET v1/paychecks/{p}→.yearToDate.totals.netPay.currency` — shape kinds differ (enum vs struct) (breaking: changed in a way existing callers can observe)
    - response-shape `GET v1/paychecks/{p}→.yearToDate.totals.workerTaxes.currency` — shape kinds differ (enum vs struct) (breaking: changed in a way existing callers can observe)
    - response-shape `GET v1/paychecks/{p}→.yearToDate.totals.workerBenefitContributions.currency` — shape kinds differ (enum vs struct) (breaking: changed in a way existing callers can observe)
    - response-shape `GET v1/paychecks/{p}→.yearToDate.totals.reimbursements.currency` — shape kinds differ (enum vs struct) (breaking: changed in a way existing callers can observe)
    - response-shape `GET v1/paychecks/{p}→.yearToDate.totals.postTaxDeductions.currency` — shape kinds differ (enum vs struct) (breaking: changed in a way existing callers can observe)
    - response-shape `GET v1/payrolls/{p}→.type` — shape kinds differ (enum vs struct) (breaking: changed in a way existing callers can observe)
    - response-shape `GET v1/payrolls/{p}→.subtype` — shape kinds differ (enum vs struct) (breaking: changed in a way existing callers can observe)
    - response-shape `GET v1/payrolls/{p}→.status` — shape kinds differ (enum vs struct) (breaking: changed in a way existing callers can observe)
    - response-shape `GET v1/payrolls/{p}→.fundingCurrency` — shape kinds differ (enum vs struct) (breaking: changed in a way existing callers can observe)
    - response-shape `GET v1/payrolls/{p}→.fundingMethod` — shape kinds differ (enum vs struct) (breaking: changed in a way existing callers can observe)
    - response-shape `GET v1/workers→.data[].compensation.per` — shape kinds differ (enum vs struct) (breaking: changed in a way existing callers can observe)
    - types-classes `types/public_amount_pay_split.py:Status` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_company.py:BusinessAddress` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_company.py:MailingAddress` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_exchange_rate.py:FromCurrency` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_exchange_rate.py:Rate` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_exchange_rate.py:ToCurrency` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_hourly_rate.py:Amount` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_hourly_rate.py:Currency` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_currency_totals.py:Currency` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_deduction.py:TaxTreatment` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_detail.py:PaymentMethod` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_detail.py:Payroll` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_detail.py:PayrollFundingCurrency` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_detail.py:PayrollPayPeriod` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_detail.py:PayrollStatus` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_detail.py:PayrollSubtype` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_detail.py:PayrollType` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_detail.py:Status` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_detail.py:Totals` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_detail.py:TotalsInFundingCurrency` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_detail.py:TotalsInFundingCurrencyCurrency` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_detail.py:TotalsInFundingCurrencyEmployerTaxes` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_detail.py:TotalsInFundingCurrencyNetPay` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_detail.py:TotalsInFundingCurrencyWorkerTaxes` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_detail.py:Worker` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_detail.py:YearToDateTotalsGrossPayCurrency` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_detail.py:YearToDateTotalsNetPayCurrency` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_detail.py:YearToDateTotalsPostTaxDeductionsCurrency` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_detail.py:YearToDateTotalsReimbursementsCurrency` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_detail.py:YearToDateTotalsWorkerBenefitContributionsCurrency` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_detail.py:YearToDateTotalsWorkerTaxesCurrency` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_detail_totals.py:InFundingCurrency` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_detail_totals.py:InFundingCurrencyCurrency` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_detail_totals.py:InFundingCurrencyEmployerTaxes` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_detail_totals.py:InFundingCurrencyNetPay` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_detail_totals.py:InFundingCurrencyWorkerTaxes` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_earning.py:AmountCurrency` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_earning.py:SourceRateAmount` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_earning.py:SourceRateAmountCurrency` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_payroll.py:FundingCurrency` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_payroll.py:PayPeriod` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_payroll.py:Status` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_payroll.py:Subtype` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_payroll.py:Type` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_summary.py:PaymentMethod` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_summary.py:Payroll` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_summary.py:PayrollFundingCurrency` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_summary.py:PayrollPayPeriod` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_summary.py:PayrollStatus` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_summary.py:PayrollSubtype` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_summary.py:PayrollType` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_summary.py:Status` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_summary.py:Totals` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_summary.py:TotalsInFundingCurrency` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_summary.py:TotalsInFundingCurrencyCurrency` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_summary.py:TotalsInFundingCurrencyNetPay` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_summary.py:Worker` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_summary_currency_totals.py:Currency` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_summary_totals.py:InFundingCurrency` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_summary_totals.py:InFundingCurrencyCurrency` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_summary_totals.py:InFundingCurrencyNetPay` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_tax.py:AmountCurrency` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_paycheck_tax.py:Payer` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_payroll_detail.py:FundingCurrency` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_payroll_detail.py:FundingMethod` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_payroll_detail.py:PayPeriod` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_payroll_detail.py:Status` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_payroll_detail.py:Subtype` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_payroll_detail.py:Timeline` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_payroll_detail.py:Totals` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_payroll_detail.py:TotalsCashRequirement` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_payroll_detail.py:TotalsEmployerTaxes` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_payroll_detail.py:TotalsNetPay` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_payroll_detail.py:TotalsTotalCost` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_payroll_detail.py:TotalsWorkerTaxes` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_payroll_detail.py:Type` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_payroll_money_amount.py:Currency` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_payroll_money_amount_1.py:Currency` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_payroll_money_amount_2.py:Currency` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_payroll_money_amount_3.py:Currency` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_payroll_money_amount_4.py:Currency` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_payroll_summary.py:FundingCurrency` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_payroll_summary.py:PayPeriod` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_payroll_summary.py:Status` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_payroll_summary.py:Subtype` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_payroll_summary.py:Totals` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_payroll_summary.py:TotalsEmployerTaxes` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_payroll_summary.py:TotalsNetPay` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_payroll_summary.py:TotalsTotalCost` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_payroll_summary.py:TotalsWorkerTaxes` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_payroll_summary.py:Type` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_percentage_pay_split.py:Status` — class only in before (breaking: the new snapshot no longer has it)
    - types-classes `types/public_worker_compensation.py:Per` — class only in before (breaking: the new snapshot no longer has it)
    - response-shape `GET v1/paychecks/{p}→.totals.inFundingCurrency.grossPay` — untyped in before, typed in the other (review: direction-dependent; read the hunk)
    - response-shape `GET v1/paychecks/{p}→.totals.inFundingCurrency.reimbursements` — untyped in before, typed in the other (review: direction-dependent; read the hunk)
    - response-shape `GET v1/paychecks/{p}→.totals.inFundingCurrency.preTaxDeductions` — untyped in before, typed in the other (review: direction-dependent; read the hunk)
    - response-shape `GET v1/paychecks/{p}→.totals.inFundingCurrency.postTaxDeductions` — untyped in before, typed in the other (review: direction-dependent; read the hunk)
    - response-shape `GET v1/paychecks/{p}→.totals.inFundingCurrency.workerBenefitContributions` — untyped in before, typed in the other (review: direction-dependent; read the hunk)
    - response-shape `GET v1/paychecks/{p}→.totals.inFundingCurrency.employerBenefitContributions` — untyped in before, typed in the other (review: direction-dependent; read the hunk)
    - response-shape `GET v1/payrolls/{p}→.totals.grossPay` — untyped in before, typed in the other (review: direction-dependent; read the hunk)
    - response-shape `GET v1/payrolls/{p}→.totals.reimbursements` — untyped in before, typed in the other (review: direction-dependent; read the hunk)
    - response-shape `GET v1/payrolls/{p}→.totals.preTaxDeductions` — untyped in before, typed in the other (review: direction-dependent; read the hunk)
    - response-shape `GET v1/payrolls/{p}→.totals.postTaxDeductions` — untyped in before, typed in the other (review: direction-dependent; read the hunk)
    - response-shape `GET v1/payrolls/{p}→.totals.workerBenefitContributions` — untyped in before, typed in the other (review: direction-dependent; read the hunk)
    - response-shape `GET v1/payrolls/{p}→.totals.employerBenefitContributions` — untyped in before, typed in the other (review: direction-dependent; read the hunk)
    - response-shape `GET v1/payrolls/{p}→.totals.transactionFees` — untyped in before, typed in the other (review: direction-dependent; read the hunk)
* **api:** 30 breaking changes to the SDK surface.
    - response-shape GET v1/workers→.data[].dietaryRestrictions — required in after only (review: direction-dependent; read the hunk)
    - response-shape GET v1/workers→.data[].dietaryRestrictions — optional wrapper only in before (review: direction-dependent; read the hunk)
    - response-shape GET v1/workers/{p}→.dietaryRestrictions — required in after only (review: direction-dependent; read the hunk)
    - response-shape GET v1/workers/{p}→.dietaryRestrictions — optional wrapper only in before (review: direction-dependent; read the hunk)
    - response-shape PATCH v1/workers/{p}→.dietaryRestrictions — required in after only (review: direction-dependent; read the hunk)
    - response-shape PATCH v1/workers/{p}→.dietaryRestrictions — optional wrapper only in before (review: direction-dependent; read the hunk)
    - response-shape POST v1/workers/contractor→.dietaryRestrictions — required in after only (review: direction-dependent; read the hunk)
    - response-shape POST v1/workers/contractor→.dietaryRestrictions — optional wrapper only in before (review: direction-dependent; read the hunk)
    - response-shape POST v1/workers/employee→.dietaryRestrictions — required in after only (review: direction-dependent; read the hunk)
    - response-shape POST v1/workers/employee→.dietaryRestrictions — optional wrapper only in before (review: direction-dependent; read the hunk)
    - response-shape POST v1/workers/{p}/invite→.dietaryRestrictions — required in after only (review: direction-dependent; read the hunk)
    - response-shape POST v1/workers/{p}/invite→.dietaryRestrictions — optional wrapper only in before (review: direction-dependent; read the hunk)
    - response-shape webhooks.parseunsafe→|WorkerCreatedWebhookEvent.data.dietaryRestrictions — required in after only (review: direction-dependent; read the hunk)
    - response-shape webhooks.parseunsafe→|WorkerCreatedWebhookEvent.data.dietaryRestrictions — optional wrapper only in before (review: direction-dependent; read the hunk)
    - response-shape webhooks.parseunsafe→|WorkerUpdatedWebhookEvent.data.dietaryRestrictions — required in after only (review: direction-dependent; read the hunk)
    - response-shape webhooks.parseunsafe→|WorkerUpdatedWebhookEvent.data.dietaryRestrictions — optional wrapper only in before (review: direction-dependent; read the hunk)
    - response-shape webhooks.parseunsafe→|WorkerDeletedWebhookEvent.data.dietaryRestrictions — required in after only (review: direction-dependent; read the hunk)
    - response-shape webhooks.parseunsafe→|WorkerDeletedWebhookEvent.data.dietaryRestrictions — optional wrapper only in before (review: direction-dependent; read the hunk)
    - response-shape webhooks.parseunsafe→|WorkerInviteSentWebhookEvent.data.dietaryRestrictions — required in after only (review: direction-dependent; read the hunk)
    - response-shape webhooks.parseunsafe→|WorkerInviteSentWebhookEvent.data.dietaryRestrictions — optional wrapper only in before (review: direction-dependent; read the hunk)
    - response-shape webhooks.parseunsafe→|WorkerInviteAcceptedWebhookEvent.data.dietaryRestrictions — required in after only (review: direction-dependent; read the hunk)
    - response-shape webhooks.parseunsafe→|WorkerInviteAcceptedWebhookEvent.data.dietaryRestrictions — optional wrapper only in before (review: direction-dependent; read the hunk)
    - response-shape webhooks.parseunsafe→|WorkerOnboardingCompletedWebhookEvent.data.dietaryRestrictions — required in after only (review: direction-dependent; read the hunk)
    - response-shape webhooks.parseunsafe→|WorkerOnboardingCompletedWebhookEvent.data.dietaryRestrictions — optional wrapper only in before (review: direction-dependent; read the hunk)
    - response-shape webhooks.parseunsafe→|WorkerOffboardingStartedWebhookEvent.data.dietaryRestrictions — required in after only (review: direction-dependent; read the hunk)
    - response-shape webhooks.parseunsafe→|WorkerOffboardingStartedWebhookEvent.data.dietaryRestrictions — optional wrapper only in before (review: direction-dependent; read the hunk)
    - response-shape webhooks.parseunsafe→|WorkerOffboardedWebhookEvent.data.dietaryRestrictions — required in after only (review: direction-dependent; read the hunk)
    - response-shape webhooks.parseunsafe→|WorkerOffboardedWebhookEvent.data.dietaryRestrictions — optional wrapper only in before (review: direction-dependent; read the hunk)
    - response-shape webhooks.parseunsafe→|WorkerReactivatedWebhookEvent.data.dietaryRestrictions — required in after only (review: direction-dependent; read the hunk)
    - response-shape webhooks.parseunsafe→|WorkerReactivatedWebhookEvent.data.dietaryRestrictions — optional wrapper only in before (review: direction-dependent; read the hunk)
* **api:** 4 breaking changes to the SDK surface.
    - enum-values GET v1/benefits/deductions→.data[].type — values differ — only after: [retirement_loan_repayment], only before: [—] (breaking: new enum value; breaks exhaustive switches and matches)
    - enum-values GET v1/benefits/deductions.types[] — values differ — only after: [retirement_loan_repayment], only before: [—] (breaking: new enum value; breaks exhaustive switches and matches)
    - enum-values POST v1/benefits/deductions→.type — values differ — only after: [retirement_loan_repayment], only before: [—] (breaking: new enum value; breaks exhaustive switches and matches)
    - enum-values POST v1/benefits/deductions.type — values differ — only after: [retirement_loan_repayment], only before: [—] (breaking: new enum value; breaks exhaustive switches and matches)
* **api:** 26 breaking changes to the SDK surface.
    - types-files types/public_currency_money_amount_13.py — type file only in before (1 member: 0 matched by name and kind elsewhere in after, 1 not found) (breaking: the new snapshot no longer has it)
    - types-files types/public_currency_money_amount_14.py — type file only in before (1 member: 0 matched by name and kind elsewhere in after, 1 not found) (breaking: the new snapshot no longer has it)
    - types-files types/public_currency_money_amount_15.py — type file only in before (1 member: 0 matched by name and kind elsewhere in after, 1 not found) (breaking: the new snapshot no longer has it)
    - types-files types/public_currency_money_amount_16.py — type file only in before (1 member: 0 matched by name and kind elsewhere in after, 1 not found) (breaking: the new snapshot no longer has it)
    - types-files types/public_currency_money_amount_17.py — type file only in before (1 member: 0 matched by name and kind elsewhere in after, 1 not found) (breaking: the new snapshot no longer has it)
    - types-files types/public_currency_money_amount_18.py — type file only in before (1 member: 0 matched by name and kind elsewhere in after, 1 not found) (breaking: the new snapshot no longer has it)
    - types-files types/public_currency_money_amount_19.py — type file only in before (1 member: 0 matched by name and kind elsewhere in after, 1 not found) (breaking: the new snapshot no longer has it)
    - types-files types/public_currency_money_amount_20.py — type file only in before (1 member: 0 matched by name and kind elsewhere in after, 1 not found) (breaking: the new snapshot no longer has it)
    - types-files types/public_payroll_money_amount_5.py — type file only in before (2 members: 1 matched by name and kind elsewhere in after, 1 not found) (breaking: the new snapshot no longer has it)
    - types-classes types/__init__.py:PublicCurrencyMoneyAmount13 — reexport only in before (breaking: the new snapshot no longer has it)
    - types-classes types/__init__.py:PublicCurrencyMoneyAmount14 — reexport only in before (breaking: the new snapshot no longer has it)
    - types-classes types/__init__.py:PublicCurrencyMoneyAmount15 — reexport only in before (breaking: the new snapshot no longer has it)
    - types-classes types/__init__.py:PublicCurrencyMoneyAmount16 — reexport only in before (breaking: the new snapshot no longer has it)
    - types-classes types/__init__.py:PublicCurrencyMoneyAmount17 — reexport only in before (breaking: the new snapshot no longer has it)
    - types-classes types/__init__.py:PublicCurrencyMoneyAmount18 — reexport only in before (breaking: the new snapshot no longer has it)
    - types-classes types/__init__.py:PublicCurrencyMoneyAmount19 — reexport only in before (breaking: the new snapshot no longer has it)
    - types-classes types/__init__.py:PublicCurrencyMoneyAmount20 — reexport only in before (breaking: the new snapshot no longer has it)
    - types-classes types/__init__.py:PublicPayrollMoneyAmount5 — reexport only in before (breaking: the new snapshot no longer has it)
    - response-shape GET v1/paychecks/{p}→.totals.inFundingCurrency.netPay — untyped in before, typed in the other (review: direction-dependent; read the hunk)
    - response-shape GET v1/paychecks/{p}→.totals.inFundingCurrency.workerTaxes — untyped in before, typed in the other (review: direction-dependent; read the hunk)
    - response-shape GET v1/paychecks/{p}→.totals.inFundingCurrency.employerTaxes — untyped in before, typed in the other (review: direction-dependent; read the hunk)
    - response-shape GET v1/payrolls/{p}→.totals.cashRequirement — untyped in before, typed in the other (review: direction-dependent; read the hunk)
    - response-shape GET v1/payrolls/{p}→.totals.netPay — untyped in before, typed in the other (review: direction-dependent; read the hunk)
    - response-shape GET v1/payrolls/{p}→.totals.workerTaxes — untyped in before, typed in the other (review: direction-dependent; read the hunk)
    - response-shape GET v1/payrolls/{p}→.totals.employerTaxes — untyped in before, typed in the other (review: direction-dependent; read the hunk)
    - response-shape GET v1/payrolls/{p}→.totals.totalCost — untyped in before, typed in the other (review: direction-dependent; read the hunk)
* **api:** enum-values GET v1/payrolls.subtypes[] — values differ — only after: [amendment, balancing], only before: [—] (breaking: new enum value; breaks exhaustive switches and matches)
* **api:** 4 breaking changes to the SDK surface.
    - Property `public_health_plan.type` shape changed (`enum(medical | dental | vision | …)`).
    - Property `public_benefit_deduction.type` shape changed (`enum(medical | dental | vision | …)`).
    - Property `public_benefit_deduction_1.type` shape changed (`enum(medical | dental | vision | …)`).
    - Property `public_paycheck_benefit.type` shape changed (`enum(medical | dental | vision | …) | null`).
* **api:** 4 breaking changes to the SDK surface.
    - Property `public_health_plan.type` shape changed (`enum(medical | dental | vision | …)`).
    - Property `public_benefit_deduction.type` shape changed (`enum(medical | dental | vision | …)`).
    - Property `public_benefit_deduction_1.type` shape changed (`enum(medical | dental | vision | …)`).
    - Property `public_paycheck_benefit.type` shape changed (`enum(medical | dental | vision | …) | null`).
* **api:** Schema `public_retirement_plan_provider` shape changed.
* **api:** `409` error response of `offers.resend` changed from `invalid_offer_status_error_encoded` to `application/json`.
* **api:** Property `public_paycheck_earning.type` shape changed (`enum(hourly | salaried | overtime | …)`).

### Features

* **api:** update 409 error response on offers.resend (+6 more changes) ([ec54f5e](https://github.com/TeamWarp/warp-sdk-python/commit/ec54f5e15ffcd7794a745df5e26deb39ad3306ab))
* **api:** update enum-values GET v1/payrolls.subtypes[] ([09ceca9](https://github.com/TeamWarp/warp-sdk-python/commit/09ceca97455ef67ea7cdcd71a02079bd0fb0fa8e))
* **api:** update property public_health_plan.type (+3 more changes) ([0798746](https://github.com/TeamWarp/warp-sdk-python/commit/079874691c9002fa4c7ff18dabe8afbca44a2f59))
* **api:** update property public_health_plan.type (+4 more changes) ([380e6aa](https://github.com/TeamWarp/warp-sdk-python/commit/380e6aa215798170fd9b17a4b3dc33e8768d8f43))
* **api:** update property public_paycheck_earning.type ([ddbf494](https://github.com/TeamWarp/warp-sdk-python/commit/ddbf494b4f229ff9f680b1fb754f241676c69e7a))
* **api:** update schema public_retirement_plan_provider ([f468de7](https://github.com/TeamWarp/warp-sdk-python/commit/f468de70aa46d837060632db5f8c83b3af2cf660))
* **api:** update SDK surface (127 changes) ([d7082a2](https://github.com/TeamWarp/warp-sdk-python/commit/d7082a210cd59f40735727834a57135c2daf206c))
* **api:** update SDK surface (16 changes) ([30bd291](https://github.com/TeamWarp/warp-sdk-python/commit/30bd291292299bb8c41fc03d1577bfecf4831c93))
* **api:** update SDK surface (20 changes) ([fa6a206](https://github.com/TeamWarp/warp-sdk-python/commit/fa6a2065ff0362604d7a3ac776ecfeaccfc1f58f))
* **api:** update SDK surface (23 changes) ([d0a78b0](https://github.com/TeamWarp/warp-sdk-python/commit/d0a78b026a4babd3e1b97ad5f6f2295f9aa4528c))
* **api:** update SDK surface (25 changes) ([eb0d76d](https://github.com/TeamWarp/warp-sdk-python/commit/eb0d76d881eb826042ba51a1a2a293aabe05d50b))
* **api:** update SDK surface (30 changes) ([953a0b2](https://github.com/TeamWarp/warp-sdk-python/commit/953a0b2cba1943156f6ba190327f96f018d3572f))
* **api:** update SDK surface (4 changes) ([810dc6c](https://github.com/TeamWarp/warp-sdk-python/commit/810dc6c6d2bb0db8c540dbe02c1c8e0c530b59aa))
* **api:** update SDK surface (58 changes) ([0c4fb90](https://github.com/TeamWarp/warp-sdk-python/commit/0c4fb906ccfad6fe4057a8aa5155ef226662e581))
* **api:** update SDK surface (62 changes) ([a8bd74c](https://github.com/TeamWarp/warp-sdk-python/commit/a8bd74c8f355481f000ab25acab6054b98904e96))


### Chores

* **api:** regenerate SDK ([2746a68](https://github.com/TeamWarp/warp-sdk-python/commit/2746a6868038ec06eeb59a7566f54f631cf6226d))
* **api:** regenerate SDK ([65c9810](https://github.com/TeamWarp/warp-sdk-python/commit/65c9810f234ee357fcea9ce950f0c04e371e66cf))
* **api:** update generated SDK content ([3d24133](https://github.com/TeamWarp/warp-sdk-python/commit/3d241333f8775e4276a036109c0c733b3cad67f1))
* **api:** update generated SDK content ([9b59e45](https://github.com/TeamWarp/warp-sdk-python/commit/9b59e4535331b6f95a3d2e07a6abc69c9aec95c4))
* **api:** update generated SDK content ([bf092a4](https://github.com/TeamWarp/warp-sdk-python/commit/bf092a4c731a66ed5365e02fd0bf69305a9b0caa))
* **api:** update generated SDK content ([8aa3aa4](https://github.com/TeamWarp/warp-sdk-python/commit/8aa3aa4a9f2f9fa49870c9905baecb73a5007a38))
* **api:** update SDK repository content ([9faf746](https://github.com/TeamWarp/warp-sdk-python/commit/9faf7466a8b2a509bbad808d3e91ac5c983ef8e4))
* **api:** update SDK repository content ([8676e65](https://github.com/TeamWarp/warp-sdk-python/commit/8676e65c4799536a96ce090e6a023897f702b2e0))
* **api:** update SDK repository content ([c44d694](https://github.com/TeamWarp/warp-sdk-python/commit/c44d6945552c9b246148b97d0f46a3b711643281))
* **api:** update SDK repository content ([9dac713](https://github.com/TeamWarp/warp-sdk-python/commit/9dac713bf8f5b5b334cb3d04f2ad4a40fe2bf204))
* **api:** update SDK repository content ([617fc90](https://github.com/TeamWarp/warp-sdk-python/commit/617fc9075e03a3a408841ddb69b480d500c8a01d))
* **api:** update SDK repository content ([587f688](https://github.com/TeamWarp/warp-sdk-python/commit/587f6887f06678bf1776639882dd9bf862d6e97b))

## [0.4.0](https://github.com/TeamWarp/warp-sdk-python/compare/v0.3.0...v0.4.0) (2026-10-31)


### ⚠ BREAKING CHANGES

* **api:** 82 breaking changes to the SDK surface.
    - URL of environment `production` changed from `https://api.joinwarp.com` to `https://api.joinwarp.com/public`.
    - query param `limit` on `departments.list` is now required.
    - `401` error response of `departments.list` changed from `ApiKeyUnauthorized` to `api_key_unauthorized_encoded`.
    - `429` error response of `departments.list` changed from `RateLimitExceeded` to `rate_limit_exceeded_encoded`.
    - `401` error response of `departments.create` changed from `ApiKeyUnauthorized` to `api_key_unauthorized_encoded`.
    - `409` error response of `departments.create` changed from `DepartmentAlreadyExists` to `department_already_exists_encoded`.
    - `429` error response of `departments.create` changed from `RateLimitExceeded` to `rate_limit_exceeded_encoded`.
    - `401` error response of `departments.update` changed from `ApiKeyUnauthorized` to `api_key_unauthorized_encoded`.
    - `404` error response of `departments.update` changed from `DepartmentNotFound` to `department_not_found_encoded`.
    - `409` error response of `departments.update` changed from `DepartmentAlreadyExists` to `department_already_exists_encoded`.
    - `429` error response of `departments.update` changed from `RateLimitExceeded` to `rate_limit_exceeded_encoded`.
    - query param `limit` on `timeOff.listAssignments` is now required.
    - `401` error response of `timeOff.listAssignments` changed from `ApiKeyUnauthorized` to `api_key_unauthorized_encoded`.
    - `429` error response of `timeOff.listAssignments` changed from `RateLimitExceeded` to `rate_limit_exceeded_encoded`.
    - query param `limit` on `timeOff.listBalances` is now required.
    - `401` error response of `timeOff.listBalances` changed from `ApiKeyUnauthorized` to `api_key_unauthorized_encoded`.
    - `404` error response of `timeOff.listBalances` changed from `TimeOffPolicyNotFound` to `time_off_policy_not_found_encoded`.
    - `429` error response of `timeOff.listBalances` changed from `RateLimitExceeded` to `rate_limit_exceeded_encoded`.
    - query param `limit` on `timeOff.listRequests` is now required.
    - `401` error response of `timeOff.listRequests` changed from `ApiKeyUnauthorized` to `api_key_unauthorized_encoded`.
    - `404` error response of `timeOff.listRequests` changed from `TimeOffRequestNotFoundError` to `time_off_request_not_found_error_encoded`.
    - `429` error response of `timeOff.listRequests` changed from `RateLimitExceeded` to `rate_limit_exceeded_encoded`.
    - query param `limit` on `timeOff.policies.list` is now required.
    - `401` error response of `timeOff.policies.list` changed from `ApiKeyUnauthorized` to `api_key_unauthorized_encoded`.
    - `404` error response of `timeOff.policies.list` changed from `TimeOffPolicyNotFound` to `time_off_policy_not_found_encoded`.
    - `429` error response of `timeOff.policies.list` changed from `RateLimitExceeded` to `rate_limit_exceeded_encoded`.
    - `401` error response of `workers.delete` changed from `ApiKeyUnauthorized` to `api_key_unauthorized_encoded`.
    - `404` error response of `workers.delete` changed from `WorkerNotFoundError` to `worker_not_found_error_encoded`.
    - `409` error response of `workers.delete` changed from `CannotDeleteWorker` to `cannot_delete_worker_encoded`.
    - `429` error response of `workers.delete` changed from `RateLimitExceeded` to `rate_limit_exceeded_encoded`.
    - query param `limit` on `workers.list` is now required.
    - `401` error response of `workers.list` changed from `ApiKeyUnauthorized` to `api_key_unauthorized_encoded`.
    - `429` error response of `workers.list` changed from `RateLimitExceeded` to `rate_limit_exceeded_encoded`.
    - `400` error response of `workers.createEmployee` changed from `application/json` to `state_registration_required_encoded`.
    - `401` error response of `workers.createEmployee` changed from `ApiKeyUnauthorized` to `api_key_unauthorized_encoded`.
    - `429` error response of `workers.createEmployee` changed from `RateLimitExceeded` to `rate_limit_exceeded_encoded`.
    - `401` error response of `workers.createContractor` changed from `ApiKeyUnauthorized` to `api_key_unauthorized_encoded`.
    - `429` error response of `workers.createContractor` changed from `RateLimitExceeded` to `rate_limit_exceeded_encoded`.
    - `401` error response of `workers.invite` changed from `ApiKeyUnauthorized` to `api_key_unauthorized_encoded`.
    - `404` error response of `workers.invite` changed from `WorkerNotFoundError` to `worker_not_found_error_encoded`.
    - `429` error response of `workers.invite` changed from `RateLimitExceeded` to `rate_limit_exceeded_encoded`.
    - query param `limit` on `workplaces.list` is now required.
    - `401` error response of `workplaces.list` changed from `ApiKeyUnauthorized` to `api_key_unauthorized_encoded`.
    - `429` error response of `workplaces.list` changed from `RateLimitExceeded` to `rate_limit_exceeded_encoded`.
    - `400` error response of `workplaces.create` changed from `application/json` to `address_invalid_encoded`.
    - `401` error response of `workplaces.create` changed from `ApiKeyUnauthorized` to `api_key_unauthorized_encoded`.
    - `409` error response of `workplaces.create` changed from `WorkplaceAlreadyExists` to `workplace_already_exists_encoded`.
    - `429` error response of `workplaces.create` changed from `RateLimitExceeded` to `rate_limit_exceeded_encoded`.
    - `401` error response of `workplaces.update` changed from `ApiKeyUnauthorized` to `api_key_unauthorized_encoded`.
    - `404` error response of `workplaces.update` changed from `WorkplaceNotFound` to `workplace_not_found_encoded`.
    - `409` error response of `workplaces.update` changed from `WorkplaceAlreadyExists` to `workplace_already_exists_encoded`.
    - `429` error response of `workplaces.update` changed from `RateLimitExceeded` to `rate_limit_exceeded_encoded`.
    - Removed operation `timeOff.policies.retrieve` (`GET /v1/time_off/policies/{id}`).
    - Removed operation `workers.retrieve` (`GET /v1/workers/{id}`).
    - Removed schema `Date`.
    - Removed schema `HttpApiDecodeError`.
    - Removed schema `Issue`.
    - Removed schema `PropertyKey`.
    - Removed schema `InternalServerError`.
    - Removed schema `ApiKeyUnauthorized`.
    - Removed schema `RateLimitExceeded`.
    - Removed schema `DateTimeUtc`.
    - Removed schema `MissingRequiredCompanyPermissions`.
    - Removed schema `ApiNotEnabled`.
    - Removed schema `Trimmed`.
    - Removed schema `DepartmentAlreadyExists`.
    - Removed schema `DepartmentNotFound`.
    - Removed schema `ManagerNotFoundError`.
    - Removed schema `TimeOffPolicyNotFound`.
    - Removed schema `TimeOffRequestNotFoundError`.
    - Removed schema `WorkerNotFoundError`.
    - Removed schema `OfficeWorkLocation`.
    - Removed schema `RemoteWorkLocation`.
    - Removed schema `StateRegistrationRequired`.
    - Removed schema `WorkplaceNotFound`.
    - Removed schema `PayScheduleNotConfigured`.
    - Removed schema `SubscriptionLimitError`.
    - Removed schema `InvalidWorkerStatusError`.
    - Removed schema `WorkerAlreadyExistsError`.
    - Removed schema `CannotDeleteWorker`.
    - Removed schema `AddressInvalid`.
    - Removed schema `WorkplaceAlreadyExists`.
* **api:** Property `MissingRequiredCompanyPermissions.requiredPermissions` type changed from `Array<object>` to `Array<object>`.

### Features

* **api:** initial SDK generation ([8e80652](https://github.com/TeamWarp/warp-sdk-python/commit/8e80652dbfd19bba60028ac25508c60f6c3b9a2c))
* **api:** update environment production (+369 more changes) ([c63939f](https://github.com/TeamWarp/warp-sdk-python/commit/c63939f401df44fb74c2b492a3b45cc5c0b5ffcc))
* **api:** update SDK surface (2 changes) ([56a6df4](https://github.com/TeamWarp/warp-sdk-python/commit/56a6df4ac79da2f80635c2922e1bf6ffa1df4695))


### Chores

* **api:** regenerate SDK ([a5cd83d](https://github.com/TeamWarp/warp-sdk-python/commit/a5cd83dc52e0caed22292ea3555a39f88e1887ce))
* **api:** update generated SDK content ([92d1432](https://github.com/TeamWarp/warp-sdk-python/commit/92d14323f0771d7d328dc80e559cc51124cb69d1))
* initialize SDK repository ([525c5a0](https://github.com/TeamWarp/warp-sdk-python/commit/525c5a0fb87ef6ecce6e7421814b58e51688104d))

## [0.3.0](https://github.com/TeamWarp/warp-sdk-python/compare/v0.2.0...v0.3.0) (2026-10-31)


### ⚠ BREAKING CHANGES

* **api:** 82 breaking changes to the SDK surface.
    - URL of environment `production` changed from `https://api.joinwarp.com` to `https://api.joinwarp.com/public`.
    - query param `limit` on `departments.list` is now required.
    - `401` error response of `departments.list` changed from `ApiKeyUnauthorized` to `api_key_unauthorized_encoded`.
    - `429` error response of `departments.list` changed from `RateLimitExceeded` to `rate_limit_exceeded_encoded`.
    - `401` error response of `departments.create` changed from `ApiKeyUnauthorized` to `api_key_unauthorized_encoded`.
    - `409` error response of `departments.create` changed from `DepartmentAlreadyExists` to `department_already_exists_encoded`.
    - `429` error response of `departments.create` changed from `RateLimitExceeded` to `rate_limit_exceeded_encoded`.
    - `401` error response of `departments.update` changed from `ApiKeyUnauthorized` to `api_key_unauthorized_encoded`.
    - `404` error response of `departments.update` changed from `DepartmentNotFound` to `department_not_found_encoded`.
    - `409` error response of `departments.update` changed from `DepartmentAlreadyExists` to `department_already_exists_encoded`.
    - `429` error response of `departments.update` changed from `RateLimitExceeded` to `rate_limit_exceeded_encoded`.
    - query param `limit` on `timeOff.listAssignments` is now required.
    - `401` error response of `timeOff.listAssignments` changed from `ApiKeyUnauthorized` to `api_key_unauthorized_encoded`.
    - `429` error response of `timeOff.listAssignments` changed from `RateLimitExceeded` to `rate_limit_exceeded_encoded`.
    - query param `limit` on `timeOff.listBalances` is now required.
    - `401` error response of `timeOff.listBalances` changed from `ApiKeyUnauthorized` to `api_key_unauthorized_encoded`.
    - `404` error response of `timeOff.listBalances` changed from `TimeOffPolicyNotFound` to `time_off_policy_not_found_encoded`.
    - `429` error response of `timeOff.listBalances` changed from `RateLimitExceeded` to `rate_limit_exceeded_encoded`.
    - query param `limit` on `timeOff.listRequests` is now required.
    - `401` error response of `timeOff.listRequests` changed from `ApiKeyUnauthorized` to `api_key_unauthorized_encoded`.
    - `404` error response of `timeOff.listRequests` changed from `TimeOffRequestNotFoundError` to `time_off_request_not_found_error_encoded`.
    - `429` error response of `timeOff.listRequests` changed from `RateLimitExceeded` to `rate_limit_exceeded_encoded`.
    - query param `limit` on `timeOff.policies.list` is now required.
    - `401` error response of `timeOff.policies.list` changed from `ApiKeyUnauthorized` to `api_key_unauthorized_encoded`.
    - `404` error response of `timeOff.policies.list` changed from `TimeOffPolicyNotFound` to `time_off_policy_not_found_encoded`.
    - `429` error response of `timeOff.policies.list` changed from `RateLimitExceeded` to `rate_limit_exceeded_encoded`.
    - `401` error response of `workers.delete` changed from `ApiKeyUnauthorized` to `api_key_unauthorized_encoded`.
    - `404` error response of `workers.delete` changed from `WorkerNotFoundError` to `worker_not_found_error_encoded`.
    - `409` error response of `workers.delete` changed from `CannotDeleteWorker` to `cannot_delete_worker_encoded`.
    - `429` error response of `workers.delete` changed from `RateLimitExceeded` to `rate_limit_exceeded_encoded`.
    - query param `limit` on `workers.list` is now required.
    - `401` error response of `workers.list` changed from `ApiKeyUnauthorized` to `api_key_unauthorized_encoded`.
    - `429` error response of `workers.list` changed from `RateLimitExceeded` to `rate_limit_exceeded_encoded`.
    - `400` error response of `workers.createEmployee` changed from `application/json` to `state_registration_required_encoded`.
    - `401` error response of `workers.createEmployee` changed from `ApiKeyUnauthorized` to `api_key_unauthorized_encoded`.
    - `429` error response of `workers.createEmployee` changed from `RateLimitExceeded` to `rate_limit_exceeded_encoded`.
    - `401` error response of `workers.createContractor` changed from `ApiKeyUnauthorized` to `api_key_unauthorized_encoded`.
    - `429` error response of `workers.createContractor` changed from `RateLimitExceeded` to `rate_limit_exceeded_encoded`.
    - `401` error response of `workers.invite` changed from `ApiKeyUnauthorized` to `api_key_unauthorized_encoded`.
    - `404` error response of `workers.invite` changed from `WorkerNotFoundError` to `worker_not_found_error_encoded`.
    - `429` error response of `workers.invite` changed from `RateLimitExceeded` to `rate_limit_exceeded_encoded`.
    - query param `limit` on `workplaces.list` is now required.
    - `401` error response of `workplaces.list` changed from `ApiKeyUnauthorized` to `api_key_unauthorized_encoded`.
    - `429` error response of `workplaces.list` changed from `RateLimitExceeded` to `rate_limit_exceeded_encoded`.
    - `400` error response of `workplaces.create` changed from `application/json` to `address_invalid_encoded`.
    - `401` error response of `workplaces.create` changed from `ApiKeyUnauthorized` to `api_key_unauthorized_encoded`.
    - `409` error response of `workplaces.create` changed from `WorkplaceAlreadyExists` to `workplace_already_exists_encoded`.
    - `429` error response of `workplaces.create` changed from `RateLimitExceeded` to `rate_limit_exceeded_encoded`.
    - `401` error response of `workplaces.update` changed from `ApiKeyUnauthorized` to `api_key_unauthorized_encoded`.
    - `404` error response of `workplaces.update` changed from `WorkplaceNotFound` to `workplace_not_found_encoded`.
    - `409` error response of `workplaces.update` changed from `WorkplaceAlreadyExists` to `workplace_already_exists_encoded`.
    - `429` error response of `workplaces.update` changed from `RateLimitExceeded` to `rate_limit_exceeded_encoded`.
    - Removed operation `timeOff.policies.retrieve` (`GET /v1/time_off/policies/{id}`).
    - Removed operation `workers.retrieve` (`GET /v1/workers/{id}`).
    - Removed schema `Date`.
    - Removed schema `HttpApiDecodeError`.
    - Removed schema `Issue`.
    - Removed schema `PropertyKey`.
    - Removed schema `InternalServerError`.
    - Removed schema `ApiKeyUnauthorized`.
    - Removed schema `RateLimitExceeded`.
    - Removed schema `DateTimeUtc`.
    - Removed schema `MissingRequiredCompanyPermissions`.
    - Removed schema `ApiNotEnabled`.
    - Removed schema `Trimmed`.
    - Removed schema `DepartmentAlreadyExists`.
    - Removed schema `DepartmentNotFound`.
    - Removed schema `ManagerNotFoundError`.
    - Removed schema `TimeOffPolicyNotFound`.
    - Removed schema `TimeOffRequestNotFoundError`.
    - Removed schema `WorkerNotFoundError`.
    - Removed schema `OfficeWorkLocation`.
    - Removed schema `RemoteWorkLocation`.
    - Removed schema `StateRegistrationRequired`.
    - Removed schema `WorkplaceNotFound`.
    - Removed schema `PayScheduleNotConfigured`.
    - Removed schema `SubscriptionLimitError`.
    - Removed schema `InvalidWorkerStatusError`.
    - Removed schema `WorkerAlreadyExistsError`.
    - Removed schema `CannotDeleteWorker`.
    - Removed schema `AddressInvalid`.
    - Removed schema `WorkplaceAlreadyExists`.

### Features

* **api:** update environment production (+369 more changes) ([c63939f](https://github.com/TeamWarp/warp-sdk-python/commit/c63939f401df44fb74c2b492a3b45cc5c0b5ffcc))


### Chores

* **api:** update generated SDK content ([92d1432](https://github.com/TeamWarp/warp-sdk-python/commit/92d14323f0771d7d328dc80e559cc51124cb69d1))

## [0.2.0](https://github.com/TeamWarp/warp-sdk-python/compare/v0.1.0...v0.2.0) (2026-07-21)


### ⚠ BREAKING CHANGES

* **api:** Property `MissingRequiredCompanyPermissions.requiredPermissions` type changed from `Array<object>` to `Array<object>`.

### Features

* **api:** initial SDK generation ([8e80652](https://github.com/TeamWarp/warp-sdk-python/commit/8e80652dbfd19bba60028ac25508c60f6c3b9a2c))
* **api:** update SDK surface (2 changes) ([56a6df4](https://github.com/TeamWarp/warp-sdk-python/commit/56a6df4ac79da2f80635c2922e1bf6ffa1df4695))


### Chores

* **api:** regenerate SDK ([a5cd83d](https://github.com/TeamWarp/warp-sdk-python/commit/a5cd83dc52e0caed22292ea3555a39f88e1887ce))
* initialize SDK repository ([525c5a0](https://github.com/TeamWarp/warp-sdk-python/commit/525c5a0fb87ef6ecce6e7421814b58e51688104d))
