# Teaching-Case Contract for Accounting

- Issue and milestone: #1043, planning only. Companion to [the accounting brief](primer_accounting.brief.md), revision accounting-plan-1 at planning base `c4f74c051fdf02f51f2f807bbab0acfa3c14bfe6`.
- Reader capability: Take a number from a report back to its source, explain how it got there, correct a plausible mistake, and use the revised position to make a decision.
- Case purpose: A distributor can sell more, earn more, and run short of money. Following the same invoices, goods, and payments makes it possible to distinguish a genuine timing problem from a bad set of books.
- Case boundary: Harbour Supply is a fictional single company selling one type of pump. Two management closes, 31 January and 28 February 2026, begin from zero on 1 January. Use pounds in the records and thousands of pounds in the summary tables unless marked otherwise. Keep all other companies and sensitivity calculations outside Harbour's books.

## What Goes Into the Books

Harbour issues ordinary shares for cash and takes out a loan with principal due in December 2028. It pays the previous month's interest each month from February. The equipment is ready for use on 1 January, has no residual value, and lasts 60 months. An independent warehouse operator provides three equal months of storage from January, with no identified asset controlled by Harbour. The goods are ready for sale before storage. Expense that service as consumed.

Purchases on account transfer control on receipt. Delivery transfers control to customers, establishing an unconditional right to any unpaid price. Assume no rebates, returns, or material financing component. Record inventory movements as they happen at a constant £200 per pump. Assume the remaining pumps are saleable above cost after selling costs. Exclude value added tax (VAT), income tax, dividends, other comprehensive income, and currency changes. Use separate extensions for those questions. Apply the pre-IFRS 18 teaching presentation in the brief, with interest paid classified consistently as financing. These are abbreviated management accounts with illustrative recognition policies. No claim of statutory or International Financial Reporting Standards (IFRS) compliance follows.

Use dated documents with immutable IDs. These controls specify the event batches the later author will break into source records. Monetary columns are in £000 unless marked.

| Source evidence | January | February | Trace to preserve |
|---|---:|---:|---|
| Share subscription and bank credit | 40 | 0 | Separate from customer receipts |
| Loan agreement and bank credit | 20 | 0 | Link interest to principal and due dates |
| Equipment invoice paid immediately | 12 | 0 | Add to asset register once |
| Three-month warehouse invoice paid in advance | 6 | 0 | Track unused service |
| Purchase order, signed goods receipt, and supplier invoice | 120 units for 24 | 120 units for 24 | Match quantity, price, and supplier before payment |
| Customer deliveries, tills, and invoices | 10 cash and 70 credit at £300 | 20 cash and 100 credit at £320 | Match delivery to both revenue and cost |
| Cash received on credit invoices | 5 | 6 | Apply both to the January customer |
| Supplier payments | 8 | 26 | Clear January first, then February |
| Wages paid | 2 | 2.5 | Tie payroll total to bank |
| Utilities paid and loan interest paid | 0 and 0 | 0.6 and 0.1 | Clear prior liabilities |
| Utility use and loan interest incurred | 0.6 and 0.1 | 0.7 and 0.1 | Accrue separately each month |
| Physical count at close | 40 units | 38 units | Confirm two missing in February after recount and cut-off checks |
| Estimated closing credit loss allowance | 0.2 | 0.8 | Stipulated closing estimates, no write-offs |

Use invoice J17 for 70 pumps delivered on 15 January, payment due on 14 February. Collect £5,000 on 29 January and £6,000 on 20 February. Invoice F24 covers 100 pumps delivered on 24 February to a different customer, payment due on 26 March. Plan separate cash sales on 22 January and 17 February. Purchases precede deliveries. At February close, £10,000 is overdue and £32,000 is still within terms. Give the bank, customer ledger, and warehouse log independent evidence, including a separate correction exercise with a bank timing difference. Do not invent a payment to force agreement.

The allowance is an estimate of amounts Harbour expects to lose on unpaid invoices. Illustrate what historical experience and forward-looking information would be needed to defend it. The stipulated amounts alone do not constitute an IFRS 9 loss model. For the February estimate, show why an expense of £600 changes an existing £200 allowance into £800. Separately test a wrong £800 charge, which would understate both profit and net receivables by £200.

## Trace

Each planned stage must supply the next. The [brief](primer_accounting.brief.md) traces the supporting routes separately.

| Stage | Description | Evidence or artefact | Status |
|---|---|---|---|
| Source inputs or assumptions | Inspect J17, its terms, delivery signature, and two receipts | Source register with customer, event and posting dates, units, price, source ID, and settlement link | Illustrative design |
| Construction, extraction, or transformation decisions | Decide when the sale occurs, separate the customer claim from goods leaving, and allocate receipts | For J17 debit receivables £21,000 and credit revenue £21,000, debit cost of sales £14,000 and credit inventory £14,000. Each receipt debits bank and credits receivables | Illustrative reasoning before automation |
| Intermediate records or representation | Post journal lines to the general ledger, preserve customer detail, and add cash sales and F24 | J17 £10,000 and F24 £32,000 tie to gross receivables of £42,000, before the allowance | Executable design, ledger |
| Stored or computed result | Reconcile stock, bank, and control accounts. Adjust usage, interest, credit losses, and missing goods. Close income and expenses to retained earnings and reopen only continuing balances | Unadjusted and adjusted trial balances, journal references, closing entries, comparative statements, policy note, and cash reconciliation | Executable design, ledger and bridge |
| Reader-facing query or operation | Explain how much cash is available before a proposed stock purchase | Match receipts to debtors, project dated payments, and test the delayed collection below | Executable design, bridge and decision |
| Interpretation of the result | Distinguish the claim on the late payer from available bank funds | Credit manager's note naming the amount, payment date to confirm, and cash consequence | Illustrative |
| Failure mode or scope limit | Duplicate the £6,000 receipt as another balanced entry while keeping bank evidence fixed | Debits still equal credits. Cash is £6,000 too high and gross receivables £6,000 too low | Executable design, ledger |
| Correction and re-evaluation | Reverse only the duplicate with an approved linked journal, reconcile again, and retest the order | Debit receivables and credit bank £6,000. Restore cash £23,200 and the funding gap below | Executable design, ledger and decision |

## Control Totals and the Decision

The following numbers are independent targets for the future journal implementation. Show both adjustments and closing entries in the teaching sequence. The adjusted trial balance here is before closing each month's income and expenses and carries forward January's closed profit into February.

| Measure in £000 unless marked | January | February |
|---|---:|---:|
| Sales less cost of units sold | 24 − 16 = 8 | 38.4 − 24 = 14.4 |
| Shortage shown separately below that margin | 0 | 0.4 |
| Wages, storage, utilities, depreciation, and credit loss | 5.0 | 6.0 |
| Operating profit | 3.0 | 8.0 |
| Monthly profit before tax after interest | 2.9 | 7.9 |
| Operating cash flow | −8.0 | −16.7 |
| Investing cash flow | −12 | 0 |
| Financing cash flow | 60 | −0.1 |
| Bank at close | 40 | 23.2 |
| Gross receivables less allowance | 16 − 0.2 = 15.8 | 42 − 0.8 = 41.2 |
| Inventory, unused storage, and net equipment | 8 + 4 + 11.8 | 7.6 + 2 + 11.6 |
| Assets | 79.6 | 85.6 |
| Trade payables, utilities, interest, and loan | 16 + 0.6 + 0.1 + 20 | 14 + 0.7 + 0.1 + 20 |
| Liabilities | 36.7 | 34.8 |
| Capital plus accumulated earnings | 40 + 2.9 = 42.9 | 40 + 10.8 = 50.8 |
| Adjusted trial balance on each side | 101.1 | 117.3 |

February's operating receipts are £6,400 at the till and £6,000 collected on account. Pay suppliers £26,000, staff £2,500, and the January utility bill of £600. The resulting £16,700 outflow agrees with the indirect calculation in £000. Start with operating profit 8.0, add depreciation 0.2, subtract the increase in net receivables 25.4, add the decreases in inventory 0.4 and prepayments 2.0, subtract the decline in trade payables 2.0, and add the increase in utilities due 0.1. The inventory movement already cancels the shortage expense. Net receivables already reflect the allowance. Adding either expense back again would overstate cash. Deduct the £100 interest payment once in financing. The bank falls by £16,800.

### What the Trial Balance Can Catch

In a separate January exercise, a manual export carries the £5,000 bank debit for the 29 January receipt but drops the matching customer credit. The exported debits exceed credits by £5,000. Reject the import and regenerate it from the intact journal. If a legacy process has already posted a temporary credit to a suspense account to force agreement, inspect the remittance and journal first. Debit suspense £5,000 and credit the J17 customer's receivable £5,000. Check that suspense is zero, the customer owes £16,000 at 31 January, and the bank debit appears only once. Use one repair path. Posting both would recreate an error. Contrast this with the balanced February duplicate, which escapes the trial balance.

### Why February Beat the Budget

Plan 100 pumps at £310 each, bought for £200 each. Within this activity range, assume utilities cost £100 a month plus £5 per pump sold. Hold wages of £2,400, storage of £2,000, depreciation of £200, and interest of £100 constant in the budget. Allow £200 for credit losses on the expected book and no shortage. Treat credit loss as a separate estimate to revisit with the actual debtors. Hold all budget assumptions except volume constant in the flexible comparison.

Use pounds throughout this bridge. Show the difference between extra activity and performance at the actual volume.

| February amount | Original budget | Budget at 120 units | Actual |
|---|---:|---:|---:|
| Sales | 31,000 | 37,200 | 38,400 |
| Cost of pumps sold | 20,000 | 24,000 | 24,000 |
| Gross profit before shortage | 11,000 | 13,200 | 14,400 |
| Wages | 2,400 | 2,400 | 2,500 |
| Storage | 2,000 | 2,000 | 2,000 |
| Utilities | 600 | 700 | 700 |
| Depreciation | 200 | 200 | 200 |
| Credit loss | 200 | 200 | 600 |
| Shortage | 0 | 0 | 400 |
| Interest | 100 | 100 | 100 |
| Total expenses below gross profit | 5,500 | 5,600 | 6,500 |
| Profit before tax | 5,500 | 7,600 | 7,900 |

The extra 20 units add £2,200 gross profit and consume £100 more power. That leaves a £2,100 volume gain. Selling 120 units at £10 more adds £1,200. Higher wages cost £100, the additional credit loss £400, and the shortage £400. The gain against the original plan is £2,400. At the actual price, each pump leaves £120 gross profit but contributes £115 after variable power. Investigate payroll records, credit evidence, and stock movements before assigning responsibility.

### Two Offers for One Delivery Slot

Use a separate March decision after the February close. Pay suppliers £14,000 and utilities and interest £800 on 2 March, then committed payroll of £2,500 on 4 March. Starting cash of £23,200 leaves £5,900. No other cash moves before the offers settle unless the overdue customer pays. There is no credit facility. All 38 existing pumps are reserved for prior commitments. Each new order therefore requires the same number of additional pumps.

Two customers each require an answer on 5 March, purchase of stock for cash on 6 March, and delivery on 9 March. Each pays on 16 March. One eight-hour crew shift is available. Neither customer accepts a partial order, and no other work can use any spare hours. Wages, warehouse service, and base utility charges are committed. Incremental power of £5 per unit and the quoted freight are paid on 17 March, after customer settlement in the base scenario. Assume no other incremental costs and full payment unless stressed.

Compare the following mutually exclusive choices with declining both and retaining £5,900.

| Decision input or result | Offer A | Offer B |
|---|---:|---:|
| Quantity and price | 40 at £320 | 20 at £390 |
| Hours required | 8 | 5 |
| Customer proceeds | £12,800 | £7,800 |
| Cash purchase at £200 each | £8,000 | £4,000 |
| Power and freight | £200 + £400 | £100 + £100 |
| Incremental contribution | £4,200 | £3,600 |
| Cash after purchase if J17 remains unpaid | −£2,100 | £1,900 |

With no further collection, choose B. Offer A cannot be funded, even though its contribution exceeds B's by £600. If J17's £10,000 clears before the decision, A leaves £7,900 after buying the stock. Choose A then. B returns £720 per crew hour against A's £525, but its three unused hours have no alternative use and the orders are indivisible. A per-hour ranking alone would sacrifice £600.

Test a downside before accepting A. If its carrier revises freight from £400 to £1,200, A contributes £3,400 and B wins even after J17 pays. Separately test a delayed customer payment. On 17 March B still leaves £1,700 if its proceeds have yet to arrive and J17 is unpaid. Check subsequent commitments before extending the recommendation beyond that date. These scenarios change the decision inputs, not the historical close.

## Two Other Sets of Books

The comparative companies are synthetic and use pounds. Give each a first encounter beside Harbour's sale, a separate close, and a joint decision after both comparative closes. Use an opening cash and equity contribution of £5,000 in each company for a simple balance check. Exclude taxes, interest, and other flows. The comparison concerns service, timing, and uncertainty. The businesses have different sizes.

**Beacon Software.** Receive £1,200 on 1 January for twelve equal monthly units of hosted access beginning immediately. There is one service promise and no separate licence, set-up service, refund, or renewal obligation. Record cash against an obligation to provide service, then release £100 monthly to revenue. Pay hosting costs of £30 each month. At 28 February cash is £6,140, the contract liability is £1,000, and equity is £5,140. Give the reader an alternative activation record dated 1 February for a full twelve months, leaving the January hosting cost unchanged. Only £100 has been earned by 28 February, so the obligation rises to £1,100 and equity falls to £5,040. A monthly recurring revenue measure can describe the active run rate even though annual cash has arrived. Test what a cancelled renewal changes about the next forecast and the service still owed.

**Quay Commercial.** A synthetic group of annual commercial combined policies covers property damage, business interruption, and liability. Receive £12,000 on 1 January. Assume eligibility for a simplified premium allocation approach, even service through December, no investment component, acquisition cash flows, or onerous loss, and ignore discounting and risk adjustment in the arithmetic. Test eligibility using the coverage period of each contract in the group. Separately test the timing of expected claim payments from the date claims are incurred for any discounting relief. One year of cover does not establish that liability claims settle within a year. Omitting the risk adjustment is a teaching simplification, not a consequence of eligibility. Under this teaching convention release £1,000 each month from the remaining coverage liability. A January fire generates expected property payments of £900 and interruption payments of £300. Pay £400 for property in January. In February pay £300 more for property and revise total expected fire payments upwards by £200 for interruption. Add a separate £500 estimate for liability events already incurred but unreported by February close. Nothing in that estimate identifies a known claimant.

At 31 January the unpaid estimate is £800. At 28 February it is £800 + £200 + £500 − £300 = £1,200. With no other flows, February closing cash of £16,300 equals £10,000 remaining coverage, £1,200 incurred claims, and £5,100 equity. Two months of service yield £2,000 revenue against £1,900 incurred claims. Omitting the £500 estimate inflates cumulative profit from £100 to £600. Ask for the event history, reporting lags, and uncertainty before accepting the estimate. Add a separate reinsurance illustration with a delayed recovery and retain the gross claim. Do not imply that these stripped-down movements measure a complete IFRS 17 liability, profitability after expenses, or regulatory capital.

### Which February Results Must Change?

After all three closes, ask the reader to sign off or return each set of February management accounts when a new £600 record emerges. These are isolated changes to the base cases, discovered before approval. Keep the existing Harbour allowance fixed for this exercise and assume no tax, additional costs, or losses on the new Beacon invoice.

- Harbour's bank confirms another £600 collected on J17 on 28 February. Debit cash and credit receivables. Cash rises to £23,800 and gross receivables fall to £41,400. Profit remains £7,900. The shortfall on A narrows to £1,500 if the remaining debt stays unpaid.
- Beacon completed a separately ordered, fixed-price training workshop for another customer on 28 February. Its £600 invoice falls due in March. Debit receivables and credit service revenue. February profit rises from £70 to £670 with no new cash. The subscription liability remains £1,000.
- Quay's loss adjuster supplies evidence of a further £600 of January fire damage beyond the estimate already included at February close. Record the revised estimate in February under the stipulated management convention. Debit claims expense and credit incurred claims. Unpaid claims rise to £1,800. The two-month £100 surplus becomes a £500 loss, with cash unchanged.

Return all three sets for correction. Only Beacon earned additional revenue. Require the revised bank tie, workshop completion record, and adjuster's estimate respectively before approval. Ask which conclusions would change if the evidence described March events instead.

## Teaching Decisions

- Executable stages: Plan `ledger`, `bridge`, `decision`, and `contracts` pairs with `-r` and `-python` suffixes in the future example manifest. The contracts pair reconciles the service schedules and claims movements. Use the same records in both languages.
- Illustrative stages: Source documents, choice of policy, manual postings, sign-off, report interpretation, and the following slice. Preserve the worked evidence for readers without code.
- Measured stages: None. Real report facts belong to the separate report exercise. No synthetic result estimates an actual company's performance.
- Required alternatives: Match dates and quantities across the hand-worked case, both scripts, tables, and plots. Rerun a changed receipt date and a changed claims estimate. Check both errors and repaired results.
- Expected abstentions or failures: A balanced journal cannot prove occurrence. A late invoice cannot establish default. A payment alone cannot establish service delivery. A claims payment cannot measure all losses already incurred.
- Evidence and freshness plan: Use the [brief's source map](primer_accounting.brief.md#source-map-and-coverage-challenge). At implementation record source revision, digest, and trace locators under the repository contract. Recheck effective dates, elections, and report scope before making a standards claim.

## Representative Teaching Slice

This separate illustration tests the proposed pace for a first encounter with Harbour's accounts. It assumes only the ordinary meanings of a sale and a payment. The figures come from the case above.

### Where Did the Money From the Sale Go?

On 15 January a customer signs for 70 pumps. Harbour bought the pumps on credit for £200 each and charges the customer £300 each. The customer has until 14 February to pay. For now, set the other sales aside. What has Harbour gained by the time the lorry drives away?

Start in the warehouse. Seventy pumps have gone, so Harbour no longer has goods that cost it £14,000. In exchange it has a right to collect £21,000. That right has a name in the balance sheet, **trade receivables**. The customer owes the money for goods already delivered. If you ask the bank what happened on the day of delivery, the answer is nothing.

Here is the effect of this sale alone, before any allowance for the risk of losing money on the debt. Read each line as a change from the moment before the delivery.

| What changed for Harbour? | Change on 15 January |
|---|---:|
| Pumps held for sale | −£14,000 |
| Amount owed by the customer | +£21,000 |
| Cash in the bank | £0 |
| Net increase in Harbour's resources | +£7,000 |

The £7,000 is the **gross profit** on this order. The income statement tells the same story over time. Harbour earned £21,000 of revenue by completing the delivery. It used £14,000 of goods to do so. Their cost now appears as an expense called **cost of sales**. There are still storage and staffing expenses to cover. Gross profit tells us how much this sale leaves towards those costs.

On 29 January the customer pays £5,000. The bank balance rises by £5,000. What should happen to the amount owed? It falls to £16,000. You can check the customer's account by asking what would settle the invoice in full. Harbour could collect £16,000 more. Asking for another £21,000 would ignore the payment.

This gives you a way to spot a surprisingly plausible mistake. Suppose the bookkeeper treats the £5,000 as another sale. The bank balance is right. Even the books can still balance. But the customer appears to owe the full £21,000, and the income statement now claims £26,000 of revenue from a single delivery. The customer's remittance identifies the invoice. Keep the cash entry, remove the extra revenue, and reduce the debt by £5,000. The gross profit returns to £7,000.

Try following the same invoice into February. On 20 February another £6,000 arrives. How much revenue does this payment create in February? How much is still due under the original terms?

The pumps changed hands in January. February brings £6,000 of cash and no new revenue from this order. The outstanding claim is £10,000, and it is overdue. Whether Harbour will collect it all is a different question. Before counting on that money for the next order, look for a dispute, ask when the customer intends to pay, and check when the supplier needs its money. A balance sheet can tell you what is owed at the reporting date. It cannot give you a promise that the bank will have the money when you need it.
