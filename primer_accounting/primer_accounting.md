# Accounting

A company's **accounts** tell you what it has, what it owes, and what it earned and spent over a period. Why go beyond the bank statement? Imagine a shop that takes delivery of goods today and agrees to pay the supplier next month. The shelves are fuller and the shop owes money. Neither change appears in today's bank transactions.

Harbour Supply sells pumps. On 31 January 2026 it had £40,000 in the bank. During February it sold more pumps, charged a higher price, and earned a profit of £7,900. On 28 February the bank held £23,200. A customer now wants a delivery that would cost Harbour £8,000 in cash to buy in. Can Harbour take the order?

The bank appears to have almost three times the money needed. But who else expects to be paid first? And if February was so profitable, where did the missing £16,800 go? Accounting gives us a way to reconstruct what happened, put a value on what remains, and check one explanation against another.

You need only the four basic arithmetic operations and the ability to read a table. Start with the short extracts below from Harbour's **management accounts**, reports prepared for the people running the business. These illustrative accounts put sales and costs in the months in which Harbour earned them or used the resources, even when payment fell in another month. We'll build the reports from individual records, make mistakes that leave the arithmetic intact, and see what evidence exposes them. The optional R and Python examples let you repeat the longer calculations. You can follow the argument entirely by hand.

On a first reading, work through the two monthly **closes** in order. A close is the process of checking the records and completing the accounts for a period. Follow Harbour through the order decision, then take the same questions to other businesses.

- **Can you trust a number?** Read the [statements](#reading-a-set-of-accounts), decide [when a sale counts](#when-an-event-belongs-in-the-accounts), and trace it from the [documents](#from-documents-to-the-general-ledger) through the [January close](#closing-january). Then [reopen the books](#reopening-the-books-and-explaining-february) and [compare the finished statements](#connecting-profit-equity-and-cash).
- **Can Harbour afford the order?** Examine the [judgements behind the figures](#judgements-behind-the-headline-figures), [diagnose the business](#diagnosing-the-business), and [test the proposed orders](#management-accounts-and-the-next-order) against the dates money must change hands.
- **Which accounts would you approve?** Go straight from the order decision to the [February review of three companies](#which-february-results-must-change). For a closer look at customers who pay in advance, try [hosted software](#when-customers-pay-before-delivery), [insurance](#selling-insurance-cover), or both before the review. Each example can also be read separately after January's close.
- **What can you check in a published report?** Establish [whose accounts you have and which rules apply](#which-rules-and-whose-accounts). Then investigate a [distribution group's annual report](#reading-a-published-annual-report) and decide whether to offer more credit when the underlying invoices are beyond your reach.

Use the [glossary and sources](#further-reading-and-glossary) for reference.

Harbour Supply, Beacon Software, and Quay Commercial are fictional. Their abbreviated accounts isolate problems that also arise in practice. They omit requirements necessary for statutory reporting. The aim is to read, construct, and challenge an explanation of company performance. Preparing tax returns, determining legal obligations, valuing a company, and certifying compliance with a reporting framework require further work.

*Verified against primary sources for IFRS 9, 15, 17 and 18, FRS 102, US inventory and leases, Irish solvency, and selected Bunzl report figures; other standards and jurisdiction-specific details are cited but have not been comprehensively verified.*

## Reading a Set of Accounts

Suppose you have ten minutes with Harbour's manager. You want to know why a profitable month used £16,800 of cash. Before reading a full page of figures, imagine following just one pump through the business.

Harbour has a pump that cost £200. A customer takes delivery for £300 and agrees to pay next month. What can you point to at the end of today? There is an empty space in the warehouse and a bill the customer owes. The bank balance hasn't moved. Yet Harbour has exchanged something that cost £200 for a right to collect £300. That leaves £100 towards paying staff and meeting other costs.

Next month the customer pays. The bank now holds £300 more, but the right to collect £300 has gone. To earn another £100 from a sale like this, Harbour would have to deliver another pump. This illustration uses January's prices and assumes payment in full the following month. We'll use the actual payment dates when we open Harbour's records.

Each statement gives you a different way to follow that pump.

- The **balance sheet** shows what Harbour has and owes on a particular date. Look for the pump before delivery, the customer's debt afterwards, and the cash after payment.
- The **income statement** shows what Harbour earned and what it cost over a period. Look for the £300 sale and the £200 cost in the month of delivery.
- The **statement of cash flows** shows the money that moved over a period. Look for the £300 receipt in the month of payment.

Start with the two dates. On the first pass, follow just the bank and the customers' debts across the page. Then read down the February column to see where those amounts fit.

### A Balance Sheet at Two Dates

The **balance sheet**, also called the **statement of financial position**, describes a business at a particular instant. Imagine stopping work at the end of 28 February. The warehouse team can count the pumps. The bank can confirm the amount on deposit. Someone else must list the customers who still owe money. Each exercise answers a question about something that exists at that instant, however long ago it arose.

Here is an abbreviated balance sheet for Harbour Supply alone. The heading £000 means thousands of pounds. Multiply each figure by 1,000 to recover the amount in the records. For example, 15.8 means £15,800. Both columns give end-of-day balances in 2026.

| Harbour Supply, £000 | 31 January | 28 February |
|:------------------------------|-----------:|------------:|
| Bank | 40.0 | 23.2 |
| Customers' debts, after expected losses | 15.8 | 41.2 |
| Pumps held for sale | 8.0 | 7.6 |
| Storage paid for and still to come | 4.0 | 2.0 |
| Equipment after use to date | 11.8 | 11.6 |
| **Total assets** | **79.6** | **85.6** |
| Amounts due to the pump supplier | 16.0 | 14.0 |
| Power and loan interest due | 0.7 | 0.8 |
| Loan principal | 20.0 | 20.0 |
| **Total liabilities** | **36.7** | **34.8** |
| **Equity** | **42.9** | **50.8** |

The first five lines describe **assets**. Each represents a resource the company controls because of something that has already happened. Think of the right behind each amount. Harbour can withdraw the deposit, enforce the sale terms against a customer, sell a pump, require the warehouse operator to provide storage, or use the equipment.

A right to a service is easy to miss because there is nothing to count on a shelf. Harbour would have to find another £2,000 for March storage if it hadn't already paid.

The next group contains **liabilities**, present obligations resulting from past events that require Harbour to transfer resources. The pump supplier has delivered goods on terms that allow payment later. A lender has advanced money that Harbour has agreed to return. The **principal** is the sum borrowed and still outstanding. **Interest** is the price Harbour pays for using that money over time. One can remain fixed while the other builds up each month.

Subtract everything Harbour owes from the recorded assets. At 28 February that leaves £85,600 less £34,800, or £50,800. This remainder is **equity**, the owners' interest in the recorded net assets. Check January in the same way. The £42,900 that remains after the subtraction is already represented by things such as pumps, equipment, and money owed to Harbour. Adding it to the bank balance to measure spending power would count some resources twice.

You can also read the statement from the bottom up. Between them, the obligations to others and the owners' residual interest account for the whole amount recorded as assets. This relationship is the **accounting equation**. In words, assets equal liabilities plus equity. For February it says that £85,600 equals £34,800 plus £50,800. We'll use it to test the combined effect of changes to several figures.

A balance sheet can balance even when some of its entries are wrong. Suppose a report includes £1,000 for a sale that never happened, increasing both the amount customers owe and the earnings attributed to the owners. Assets and equity both rise by £1,000. The subtraction still works. To check whether the sale happened, you need evidence from outside the calculation.

Try a first comparison. Apart from the bank, which line changed most between January and February?

The bank fell by £16,800 and Harbour has slightly less stock, another name for goods held for sale or use in production. But look at the customers' debts. Subtract 15.8 from 41.2 and you get 25.4, an increase of £25,400. That increase warrants a question about collections. It leaves open whether customers are taking longer to pay, whether Harbour has just made a large sale, or whether someone has entered a sale twice.

### Income, Changes in Equity, and Cash Flows {#what-changed-between-the-dates}

A photograph of a full warehouse tells you little about how busy it was last month. Harbour could have made no sales, or it could have sold every pump and replaced it. You need a count of the movements over the interval. Economists call a quantity measured at an instant a **stock** and a quantity measured over an interval a **flow**. In this sense the bank balance is a stock too. In a set of trading accounts the word "stock" on its own often means the pumps, or **inventory**.

The **income statement**, also called the **statement of profit or loss**, reports flows over a period. **Revenue** here is the price earned on pumps supplied to customers. The **expenses** measure the costs consumed and losses incurred in earning the period's result. **Profit** is the amount by which income exceeds expenses. If expenses exceed income the difference is a loss. All of Harbour's income in these months comes from sales.

Read each column below as one month's activity. A minus sign marks an amount to subtract. Bold lines are subtotals or results. When you reach a subtotal, carry it forward once.

| Harbour Supply, £000 | January 2026 | February 2026 |
|:-----------------------------------|-------------:|--------------:|
| Sales revenue | 24.0 | 38.4 |
| Cost of pumps sold | −16.0 | −24.0 |
| **Gross profit before shortages** | **8.0** | **14.4** |
| Other operating expenses and losses | −5.0 | −6.4 |
| **Operating profit** | **3.0** | **8.0** |
| Interest on the loan | −0.1 | −0.1 |
| **Profit before tax** | **2.9** | **7.9** |

Start with the 120 pumps Harbour delivered in February. At £320 each they earned £38,400. Each pump had cost £200 to acquire, so £24,000 of purchase cost belongs to these sales. This **cost of sales** leaves £14,400 of **gross profit** available to meet the other costs of running the business. We show missing goods separately below that line. A business that includes shortages in cost of sales will report a different gross profit even if the final profit is identical.

**Operating profit** here measures what remains after staff, storage, power, equipment use, and losses on goods and customer debts. The lender's charge comes next. In an annual report check what the company includes in any subtotal before comparing it with this one. Our case omits income tax, so £7,900 also represents February's entire profit. If a company owed tax on its earnings you would follow the calculation further to profit after tax.

Which two numbers from the first table can you use to check the £7,900?

Subtract January's equity of £42,900 from February's £50,800. The difference is exactly £7,900. This works because there were no further contributions from owners, payments to them as owners, or other gains and losses outside profit in February.

Try using the same reasoning for January. The company started with zero net assets and ended with £42,900. Only £2,900 came from profit. Where did the other £40,000 come from?

The **statement of changes in equity** distinguishes the money the owners put in for shares from the earnings kept in the business. A **share** represents a unit of ownership. An owner who subscribes for new ordinary shares gives money to the company in exchange for an interest in its fortunes. That January contribution accounts for the missing £40,000. A distribution of earnings to shareholders, known as a **dividend**, would move equity in the opposite direction.

There is one more reason to check this statement. Some reporting rules put specified gains and losses in **other comprehensive income** (OCI). Add those items to profit or loss to get **total comprehensive income**. This measures a wider set of changes in equity from the company's activities. The accounts keep owner contributions and distributions separate even from that wider measure. We'll change the value of a piece of equipment later to see the distinction in numbers. Both months have zero OCI in the original case.

To find out where the money went, turn to the **statement of cash flows**. It sorts receipts and payments by what generated them. Harbour uses three categories.

- **Operating** cash flows come from everyday trading, such as collecting money from customers and paying suppliers.
- **Investing** cash flows include the purchase of long-lived equipment.
- **Financing** cash flows include funds raised from the owners and the lender. Harbour also puts interest paid here under its chosen policy.

The bank is Harbour's only cash balance. Money paid at the till reaches it on the day of sale.

Here are the net movements, amounts received less amounts paid in each category. A negative amount means the category used cash.

| Harbour Supply, £000 | January 2026 | February 2026 |
|:-----------------------------|-------------:|--------------:|
| Bank at start | 0.0 | 40.0 |
| Operating cash flow | −8.0 | −16.7 |
| Investing cash flow | −12.0 | 0.0 |
| Financing cash flow | 60.0 | −0.1 |
| **Bank at end** | **40.0** | **23.2** |

The first and last lines are balances. The three lines between them are flows. January ended with £40,000 because Harbour raised £60,000 and used £20,000. The fact that the bank then held exactly the amount subscribed by the owners is a coincidence. The company also borrowed £20,000. There is no separate pile of the owners' money sitting untouched in the account.

For February, start with £40,000, subtract £16,700 for operations and £100 for financing, and arrive at £23,200. That last line must agree with the bank line on the balance sheet. It tells you immediately that the main drain came from trading. Buying another machine would have appeared in the investing line. Repaying the loan would have reduced both the financing flow and the outstanding principal. Neither explanation fits.

Try combining both months. You can add the monthly profits to get £10,800 and the operating flows to get a £24,700 outflow.

Adding the two closing bank balances gives £63,200, a figure that tells you neither how much cash is available nor how much passed through the bank. January's closing money already enters February's calculation as the starting amount. Keep the 28 February balance and take movements back to the start of whichever period you want to examine.

### Following a Number Into the Notes

Start with the £41,200 for customer debts. Who owes it, how much is late, and when can it be spent? Look for a number or link alongside the line in a published statement. It directs you to a **note**, a part of the accounts that explains a policy, breaks down an aggregate, or describes uncertainty behind an amount. Before interpreting the detail, read the note giving the **basis of preparation**. It tells you whose accounts these are and which reporting rules and assumptions give the figures their meaning.

Here is the basis for the extracts you've just read. They cover one distributor from the start of trading on 1 January 2026. Amounts are in pounds sterling, abbreviated to £000 in summary tables. The comparative column provides the previous month's equivalent amount.

Harbour expects to keep trading. It values the pumps at their purchase cost while it expects to recover at least that amount from selling them after the costs still to come. It records equipment at cost less an allocation for use to date. It earns revenue when customers take control on delivery and shows unpaid amounts after deducting an estimate of collection losses.

We use the presentation familiar from International Accounting Standard (IAS) 1 and IAS 7 before the changes made by International Financial Reporting Standard (IFRS) 18. Harbour applies the earlier presentation throughout. Interest paid goes into financing throughout. We exclude value added tax (VAT), income tax, currency movements, dividends, and OCI from these two closes. The [IAS 1 description of a complete set of financial statements](https://www.ifrs.org/issued-standards/list-of-standards/ias-1-presentation-of-financial-statements/) includes comparative figures and explanatory notes. These monthly extracts borrow the structure for teaching. They carry no assertion of compliance with IFRS Accounting Standards.

Now read Harbour's note on **trade receivables**, amounts due from customers for goods or services supplied in the ordinary course of business. The **gross** amount is the outstanding contractual claim. A **loss allowance** deducts the estimated credit loss to arrive at the **net** amount shown as an asset.

| Harbour Supply, trade receivables, £000 | 31 January | 28 February |
|:-----------------------------------------|-----------:|------------:|
| Outstanding invoices, gross | 16.0 | 42.0 |
| Less loss allowance | −0.2 | −0.8 |
| **Net trade receivables** | **15.8** | **41.2** |
| Of gross invoices, past due | 0.0 | 10.0 |

The last row supplies information about part of the first row. Adding it again would overstate the claims. Of the £42,000, £10,000 is late and £32,000 is still within the agreed payment period. The allowance leaves the customers' bills intact. Asking for £41,200 in total would leave £800 of contractual claims uncollected.

Read the note across as well as down. The contractual amount grew by £26,000 and the deduction grew by £600. Their difference explains the £25,400 increase on the balance sheet.

Suppose someone tells you that the whole increase arose because customers stopped paying on time. Arrears grew by £10,000. The amount still within terms also grew, from £16,000 to £32,000. The note leaves open whether that £32,000 is one large bill or many smaller ones, and how many customers owe it.

Take two questions to the meeting. Who owes the overdue £10,000, and what have they paid so far? Who owes the other £32,000, and will it arrive before the supplier needs paying?

We'll follow the overdue bill first, back to a January delivery. Then we'll open the [February customer records](#two-missing-pumps-and-an-overdue-invoice) to identify the £32,000. Both investigations start with the same question. When did Harbour acquire a right to payment?

## What Accounting Tries to Represent

The overdue bill is invoice J17. On 15 January, North Works signs for 70 pumps. Harbour bought the pumps on credit, with payment to follow. No cash changes hands when they leave. A bank statement for 15 January could be blank. In the warehouse, however, 70 spaces have opened up. If we leave that delivery out of the accounts, we will give the next person who promises pumps to a customer a very misleading impression of what Harbour can supply.

### Who Needs These Numbers?

Consider three people looking at the same delivery. Harbour's owner wants to know whether the sales team obtained a price that justified taking the risk of waiting for payment. The supplier wants to know whether to let Harbour have another 120 pumps on credit. The warehouse manager wants to know how many units remain available for the next day's deliveries. Each has a reason to challenge the sales record, and each needs different evidence.

Begin with the owner's question. Harbour agreed to pay the supplier £200 per pump. It charges North Works £300. The price difference is £100 a pump, or £7,000 across the order. The sales manager may have done well even if another buyer offered £305. That buyer might have wanted free freight costing £10 a pump. Or the £305 buyer might have offered immediate payment, leaving Harbour free to buy more stock. You need the rejected offer, the cost of delivery, and the risk of collecting the agreed price before judging the decision.

This is one aspect of **stewardship**, holding people to account for the resources entrusted to them. The owner can ask what happened to the money subscribed on 1 January, what authority the sales manager had to offer credit, and how the business followed up a missed payment. An answer about future prospects alone would leave the decisions already taken unexplained. Equally, a list of properly authorised decisions leaves open whether the owner should invest more money.

Now put yourself in the supplier's position. A company with £50,800 of equity at the end of February asks you to dispatch another £24,000 of pumps today and wait a month for payment. On paper the owners have a substantial interest standing behind your claim. In practice you can't pay your own staff with that interest. Look at when the outstanding invoices fall due, other calls on the bank, and whether Harbour has access to further funding. Find out how promptly it has paid you so far. A supplier's own records can be more revealing on that last point than the customer's accounts.

A lender has a similar interest in cash, over a different interval. Harbour's loan principal falls due in December 2028. The lender may accept a temporary fall in the bank if collections regularly follow sales a month later. A pattern of replacing uncollected debts with fresh borrowing raises a different question about repayment. Two months give us enough to locate a risk and too little to establish a pattern. Ask for the payment history, the borrowing agreement, and a forecast that includes a late payment.

The warehouse manager faces a deadline before any of these financial questions can be resolved. Of the 120 pumps received, 70 have left, so 50 should remain. If 40 are already promised elsewhere, only ten are free for another order. Both figures can be correct at once. A reservation can limit what a manager can promise without transferring the pumps to anyone else. An asset figure of £10,000 at cost would be a poor substitute for a list of units, locations, and commitments.

**Financial accounting** supplies a common account of the business for readers who often cannot demand their own report. The [Conceptual Framework for Financial Reporting](https://www.ifrs.org/issued-standards/list-of-standards/conceptual-framework/) explains why the needs of existing and potential investors, lenders, and other creditors shape general purpose financial reporting. Decisions about providing resources and assessing how management has used them are closely connected. The framework develops concepts for those reports. A specific applicable standard takes priority when deciding the treatment of a transaction.

**Management accounting** draws on the same records to answer questions inside the business. The manager deciding today's order can combine actual costs with delivery schedules, alternative prices, and estimates of what would change if Harbour said no. A report of last month's actual profit and a forecast of the extra cash needed next Friday serve different purposes. Keep the assumed sales in the forecast separate from the completed sales in the accounts. Then you can go back next month and ask why the two differed.

Try designing a report for the credit decision. A sales total by employee could help assess the sales team, but gives the supplier little reason to advance £24,000. A list of open customer invoices with contractual due dates, disputes, recent receipts, and an independent bank reconciliation would give a better starting point. Add the calendar of wages and supplier payments. You still need a decision about how much delay you can tolerate. No general purpose statement selects that tolerance for you.

### Accrual Accounting and the Timing of a Sale {#when-an-event-belongs-in-the-accounts}

Before assigning any amount, establish the **reporting entity**, the boundary around the activities these accounts describe. Harbour Supply is a single company. Its owners have their own bank accounts. If an owner puts £40,000 into Harbour in exchange for newly issued shares, Harbour acquires £40,000 of cash. In the owner's records, a personal deposit has been exchanged for an investment. Adding both bank accounts to Harbour's report would blur the very transaction we need to see.

Work from zero on 1 January. First the company issues the shares. Then it draws £20,000 under its loan agreement. Pause after each transaction and ask who has supplied the resources and on what terms. The following balances exclude every later purchase.

| Harbour Supply, 1 January | Assets | Liabilities | Equity |
|:-------------------------|-------:|------------:|-------:|
| Before funding | £0 | £0 | £0 |
| After the shares | £40,000 | £0 | £40,000 |
| After the loan | £60,000 | £20,000 | £40,000 |

The £40,000 goes into **share capital**, the component of equity representing this issue in our simplified case. The ordinary shares carry no obligation for Harbour to return the subscription at a fixed date. The holder bears the risk that the residual interest will fall. The lender has a contractual claim to repayment. As soon as the loan arrives, the extra £20,000 of cash is matched by an extra £20,000 owed. Neither source of money contributes a pound of revenue.

We can now define **income** more precisely. An increase in assets or a decrease in liabilities that increases equity gives rise to income, apart from contributions by owners acting as owners. An **expense** arises from a decrease in assets or increase in liabilities that reduces equity, apart from distributions to owners in that capacity.

Look at the net effect of the event. Paying a supplier reduces an asset, the bank balance, but reduces a liability by the same amount. Equity is unchanged. Paying staff for work just performed, where no amount had previously been recorded as due, reduces cash and equity. Their work for that period has been consumed.

The words "acting as owners" matter. Suppose a shareholder also works in the warehouse at the same hourly rate as the rest of the team. Payment for those hours belongs with wages. A distribution on the same person's shares belongs with changes in equity. The bank may show the same payee for both. The employment record and the authority for the distribution establish what each payment was for.

The next boundary is time. A **reporting period** gathers performance and movements between two dates. A business rarely finishes all its transactions by midnight on the last day. At the end of January a customer has pumps it hasn't paid for, the pump supplier awaits part of its money, and a warehouse operator still owes two months of work. Stopping the calculation at the last bank entry leaves all three relationships unresolved.

Under **cash accounting**, a record of trading receipts and payments places money in the period in which it moves. Under **accrual accounting**, the financial effects of events belong in the periods in which those effects arise. To apply that distinction, ask which right or obligation has come into existence, changed, or ended. The money may arrive at the same time, earlier, or later. A cash record remains indispensable for payment decisions under either method.

Take North Works in isolation. An **invoice** is a bill stating what the supplier charges and on what terms. Invoice J17, dated 15 January, charges £21,000 for 70 pumps at £300 and gives the customer until 14 February to pay. Harbour had received these goods from its own supplier on credit, meaning it agreed to pay later. The supplier has no agreement to wait until North Works pays Harbour.

What does Harbour gain when North Works signs for the pumps? Under the contract North Works can now direct their use and keep the benefits. The customer can install them or resell them. Harbour can no longer send them to a different customer. In return, Harbour has an unconditional right to the agreed price. Only the passage of time stands between it and the due date. There is no further installation, inspection, or demonstration required to earn the price.

Here are the changes on delivery, before any estimate of losses on the debt. Read each line as a movement from the position immediately before delivery.

| Effect of J17 on 15 January | Change |
|:-----------------------------------|--------:|
| Goods held for sale, 70 at cost | −£14,000 |
| Amount owed by North Works | +£21,000 |
| Bank | £0 |
| Amount owed to the pump supplier | £0 |
| **Increase in net assets** | **£7,000** |

The income statement explains the gain. Harbour earned revenue of £21,000 by delivering the pumps. It gave up goods that had cost £14,000, so that amount becomes cost of sales. The £7,000 left is the gross profit on this order. The supplier's claim remains a separate obligation. Harbour could pay it tomorrow, pay it in instalments, or be late paying it. None of those possibilities puts the pumps back on Harbour's shelves.

The decision to include an item in the statements is **recognition**. Harbour recognises a trade receivable on delivery. Taking an item or part of it out when the right ends is **derecognition**. It derecognises the pumps sold at the same time. This explains why two things must happen even if a sales system makes it easy to record just the invoice. If we recorded £21,000 of revenue and left the pumps in stock, both assets and profit would be too high by £14,000.

Apply the [revenue model in IFRS 15](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-15-revenue-from-contracts-with-customers/) to the same delivery. Work through five decisions in order.

1. Identify the contract with the customer. Assume the agreement with North Works is enforceable and expected collection meets the contract test at the outset.
2. Identify what Harbour has promised to supply. North Works expects 70 pumps, with no installation or demonstration still to come.
3. Determine the price Harbour expects to be entitled to. The agreement sets £21,000 in total. Assume no returns, rebates, or significant financing element.
4. Allocate that price to the promises. Each identical pump carries £300.
5. Recognise revenue as the customer obtains control of the promised goods or services. All 70 pumps transfer together on delivery, so Harbour earns the whole £21,000 then.

The delivery signature matters because of these terms. Another contract could place transfer at dispatch or require substantive customer acceptance later.

Change one fact. Suppose the invoice was issued on 15 January, the lorry left on 31 January, and the signed delivery record shows arrival on 1 February. The buyer can reject a consignment that fails to arrive, Harbour bears the delivery risk, and the price becomes due only on successful delivery. Which January entries survive?

Under these terms the goods in transit still belong in Harbour's January inventory. There is no January sale or unconditional claim for this consignment. Relative to recognising it in January, leave £14,000 more in stock, £21,000 less in receivables, and £7,000 less in gross profit.

So far we have changed the delivery date and set payments aside. Suppose North Works had also sent £5,000 on 29 January as an advance against the order. Harbour would then have an obligation to supply goods or deal with the advance under the agreement. Calling it earned revenue would still be premature.

This is a **cut-off** problem, deciding which side of a period boundary the event belongs on. It also distinguishes a right from a piece of paper. An invoice can exist before a right to payment becomes unconditional. Conversely, if the customer took delivery in January under the original terms and a billing clerk raised the invoice on 1 February, the January close would need to capture the earned sale and the right already established. Waiting for the clerk would move profit between periods.

Return to the actual J17. On 29 January North Works sends £5,000 with a payment reference identifying the invoice. How much more would settle it in full?

Subtract £5,000 from £21,000. The remaining £16,000 is the customer's outstanding debt. Harbour has exchanged £5,000 of its claim for £5,000 of cash. There is no new gain in net assets and no second delivery.

Suppose someone calls the £5,000 another sale. The bank balance is right. The customer still appears to owe £21,000. Revenue for one delivery now reads £26,000. With just £14,000 of pumps issued, the gross profit looks like £12,000.

Check the change in assets. Add £5,000 at the bank to the £21,000 still shown as owed, then subtract £14,000 of pumps. The result agrees with the mistaken profit. Both measures overstate the gain by £5,000.

The payment reference resolves the error. Keep the money in the bank, remove the extra sale, and reduce North Works' debt.

Carry that corrected amount into February and try the next receipt on your own. North Works pays £6,000 on 20 February. How much February revenue comes from that payment, and how much of J17 is now late?

None of the £6,000 is new revenue. The remaining £10,000 was due on 14 February. J17 alone accounts for the entire overdue amount in the February note. We still need the customer records to identify the £32,000 within terms and the deliveries behind it.

Keep the same questions when the business changes. Beacon Software receives £1,200 on 1 January for twelve equal months of hosted access. Once the first month of access has been supplied, £100 has been earned and £1,100 of service remains due.

Quay Commercial receives £12,000 for a year of insurance cover. Under the even pattern of cover we'll use, a month of standing ready to meet insured events earns £1,000. A fire during that month can give rise to a further obligation to pay claims.

Counting the premium as revenue on receipt would hide the service still to provide. Looking only at the cheques Quay has written could hide the losses it already owes for. Keep both companies' money out of Harbour's books.

### Measurement and Judgement {#what-is-it-worth}

Recognition tells us which item to include. **Measurement** assigns it an amount. For J17 the signed agreement establishes £21,000 and the receipts account for £11,000. No judgement about the creditworthiness of North Works changes the arithmetic of the £10,000 still due. Yet a buyer of that debt might offer less than £10,000 for it. Even Harbour, which can pursue the claim in full, may have reason to expect a shortfall.

Suppose North Works sends an email disputing £1,000. Before estimating a loss, find out what the customer disputes.

- **Price or quantity.** Does the signed agreement actually price the pumps at £300? Did the customer receive all 70? A price entered wrongly calls for a correction to the original sale.
- **A change to the agreement.** Has Harbour agreed to reduce the price for a defect? Examine the customer contract to establish what Harbour is now entitled to charge.
- **Ability to pay.** Does the customer accept the full amount but lack the money to pay? A valid claim that the customer may fail to pay raises a credit risk question.

Posting every dispute to a single bad debt account would hide the cause.

Hold the price and quantity fixed and assume the customer accepts them. Imagine that evidence about comparable debts suggests nine out of ten such customers pay in full and one pays only £6,000 of a £10,000 debt. Across ten similar debts the loss would be £4,000. Spread over ten, that amounts to £400 per debt.

In percentage terms, one in ten means 10 out of every 100, written 10%. Weighting a £4,000 shortfall by that chance gives the same £400. This is an illustration of an **expected loss**, an average across possible outcomes. Neither outcome in the illustration involves a customer paying exactly £9,600.

That calculation leaves out when money arrives, whether the comparison group fits this customer, and what has changed since those earlier collections. Ten observations alone would give a fragile estimate of a loss rate. Harbour has only just started trading. It would need evidence such as comparable external experience, information about individual customers, and an assessment of present and prospective conditions. The £400 illustration does not replace the stipulated allowance for Harbour's two accounts.

Even a pump with an undisputed invoice has several possible values. One unit cost Harbour £200, could be replaced for, say, £215, and might sell for £320. Suppose it would cost £15 more to complete that sale. The amount Harbour expects to realise after those costs is £305. Which amount belongs in the balance sheet?

**Historical cost** starts from the transaction in which the resource was acquired. A **current value** uses conditions at the measurement date. Replacement cost asks what it would cost to obtain equivalent service capacity now. The amount recoverable from a sale asks a different question.

For inventory, [IAS 2](https://www.ifrs.org/issued-standards/list-of-standards/ias-2-inventories/) compares cost with **net realisable value**, the estimated ordinary selling price less the estimated costs of completion and costs necessary to make the sale. Use the lower of the two. Here that is £200. Recording £305 would anticipate a gain on a sale Harbour still has to make. If the expected proceeds after costs fell to £180, keeping £200 would instead ignore an expected loss.

Different lines on one balance sheet can therefore use different measurement methods. The equipment line reflects unallocated cost. The customer line allows for expected non-payment. Neither amount is a quotation from a buyer of the business. The recorded equity is the residue after applying those methods to the items recognised. A buyer might value Harbour's ability to win future orders, its location, or the skill of its staff very differently.

Consider a warehouse team that can load a lorry in half the time taken by a rival. The team is economically valuable. Harbour cannot generally direct the workers' future choices or prevent them from leaving and using their skills elsewhere. The fact that it paid for training does not by itself establish a controlled resource with a separately recognisable amount. [IAS 38 on intangible assets, paragraph 15 in the UK-adopted text](https://www.endorsement-board.uk/docs/2179/html/), addresses this distinction, including control over skilled staff. Compare the team's future efforts with the enforceable right to two more months of prepaid warehousing. Both matter to the manager. Only the latter gives Harbour the particular asset we have recorded.

How should a reviewer handle an uncertain number? Begin with **relevance**. Could the information change a decision? **Materiality** applies that question to the particular company and report. Omitting or obscuring a small supplier payment might matter greatly if it conceals a breach of a borrowing condition or a payment to a director. Equally, rounding individual pennies to the nearest pound can help a reader see the main movements. A universal monetary threshold misses the nature of the item and the circumstances of the user.

Next ask whether the explanation offers a **faithful representation** of what it claims to depict. A reviewer should be able to see the relevant facts, understand the basis for the estimate, and check that the method has been applied without error or bias. An uncertain estimate can meet that test even if the eventual collection differs. An amount copied exactly from a spreadsheet can fail it if the spreadsheet excludes every customer already in difficulty.

**Prudence** means care in making judgements under uncertainty. Giving a persuasive customer the benefit of every doubt could flatter profit. Choosing the largest imaginable loss this month could create a convenient profit next month when the estimate is reduced. Either practice introduces bias. Record the evidence available at the date, explain the range considered, and revisit the estimate as evidence changes. The [Conceptual Framework, chapters 2 and 4–6](https://www.ifrs.org/issued-standards/list-of-standards/conceptual-framework/), connects these qualities to the definitions, recognition, and measurement of items.

There is a practical test for the explanation you have written. Give a colleague the signed delivery, the contract, the two remittances, and the credit assessment. Can they reconstruct the £10,000 claim? Can they identify which part of the net figure depends on judgement and what evidence would change it? If the colleague can only repeat the total on the balance sheet, the next task is to recover the chain of records behind it.

## From Documents to the General Ledger

Try reconstructing January from the bank statement alone. You'll find money from a customer on 29 January and money paid to a supplier the following day. You won't find the delivery to North Works or the 120 pumps received earlier in the month. To construct the accounts we need two ways to organise the evidence. Keep events in sequence so that you can reconstruct a transaction, and collect their effects by subject so that you can answer questions such as "How much stock remains?" without reading every document again.

### Evidence of a Purchase and a Sale

Start with the purchase. An authorised buyer sends the pump supplier a **purchase order**, PO-J01. It specifies 120 pumps at £200 each. That is evidence of the terms the buyer approved. Harbour tracks the commitment to buy, but neither side has yet performed and this ordinary order gives rise to no entry in our financial records.

On 5 January the warehouse takes delivery. The receiver checks the type, condition, and quantity of the pumps and signs a **goods received note**, GR-J01. Under these terms Harbour now controls the goods and owes the supplier.

The supplier's invoice P01 asks for £24,000. Before releasing the bill for payment, perform a **three-way match**. Each document answers a different question.

1. **What did Harbour authorise?** Check the supplier, quantity, and price on purchase order PO-J01.
2. **What actually arrived?** Did the receiver count all 120 units and record them on GR-J01?
3. **What is the supplier charging?** Check that P01 names the same supplier and charges the agreed £200 for each pump received. Multiply 120 by £200 to confirm the £24,000 claim.

Suppose GR-J01 instead records 118 units and the driver confirms that two are to follow. At the agreed price the goods received support £23,600. Hold the £400 discrepancy for investigation. Under the assumed transfer on receipt, record the 118 received units and the corresponding amount owed. Ask for the missing delivery or a corrected bill.

Recording all 120 as received would put two extra pumps on the stock card. A count would then suggest a loss inside the warehouse. Paying the full £24,000 while recording 118 pumps correctly would instead leave £400 to recover from the supplier or apply to the later delivery. Waiting to record any goods until the paperwork agrees would leave real stock and a real debt out of the accounts.

In the original case all three documents agree. Give the purchase a stable reference, P01, and link both the receiving record and later payments to it. An invoice number on its own may recur across suppliers. In practice pair it with the supplier identity and keep an internal reference that never changes. If a bill arrives once as a scanned attachment and again through an electronic feed, check both against the same register. Two file names provide no evidence of two deliveries.

Now trace the opposite movement. The sales team accepts North Works' order after checking the agreed price and the authority to grant credit. The warehouse releases 70 pumps. D-J17 records the quantity and signed delivery on 15 January. J17 bills North Works.

A **remittance advice** from the customer specifies which bill a payment is intended to settle. R29 identifies J17, and bank item B006 confirms a £5,000 receipt. If the advice arrived first, it would justify looking for a receipt, with no assurance that any money had cleared.

Here is the January source register. All event dates and dates entered against the accounts, called **posting dates**, coincide in this version. The final column gives positive transaction amounts in pounds. The nature of the event determines whether money moves in, out, or at all. The register keeps only one row for each event even where it has several consequences.

| Date in January | Source | Evidence and terms | £ |
|:----------------|:-------|:----------------------------------------|--------:|
| 1 | S01 | Share subscription paid in | 40,000 |
| 1 | L01 | Loan drawn, principal due 31 December 2028 | 20,000 |
| 1 | E01 | Equipment acquired, paid for, and ready for use | 12,000 |
| 1 | W01 | Storage paid for January to March | 6,000 |
| 5 | P01 | Supplier invoice, PO-J01 and GR-J01, 120 at £200 | 24,000 |
| 15 | J17 | North Works, D-J17, 70 at £300, due 14 February | 21,000 |
| 22 | T22 | Till sales, D-T22, ten at £300, paid immediately | 3,000 |
| 29 | R29 | North Works part-payment of J17 | 5,000 |
| 30 | SPJ | Part-payment to pump supplier against P01 | 8,000 |
| 30 | PAYJ | January wages paid to employees | 2,000 |

There are two transactions for which the £ column alone conceals a second amount. For J17 the customer price is £21,000 but the goods leaving cost £14,000. For till record T22 ten pumps fetch £3,000 and cost £2,000. Keep quantity in the sales record and match it to the independent warehouse movement. The price comes from the sale terms and the cost comes from the stock record. Copying the selling price into both places would report zero gross profit and cause inventory to run out in pounds before it ran out in units.

The register also omits several things you'll have to supply at the close. It records when Harbour paid for storage and bought equipment. It cannot say how much service has since been used without a date and a method of allocation. There is no January payment for electricity. A look at the meter or the service period on the next bill will be needed. That is one reason a complete record of transactions entered during the month can still give an incomplete account of the month.

Use the document links in both directions. To test **occurrence**, start with reported revenue. Select J17 and trace it back to D-J17, the contract, and the customer. Check the signature, time of handover, agreed price, and goods released. If the signature is missing, seek a carrier's record, customer acceptance, or other evidence of actual delivery. An invoice generated by the sales team cannot independently corroborate that team's claim.

To test **completeness**, reverse the direction. Start with the warehouse's sequence of dispatches, investigate gaps and cancelled numbers, and follow each completed delivery into sales and the issue of stock.

Suppose D-T22 appears in the warehouse log but T22 never reaches the accounts. A search through every recorded sale could miss it. The warehouse trail identifies ten units, the till report supports £3,000, and the bank shows the deposit. Restore the sale and the £2,000 stock issue if both were omitted. Leaving out both would understate profit by £1,000. If the bank feed has already recorded one of those effects, inspect its other side before adding anything.

A **control** is an arrangement designed to prevent a failure, detect it, or help put it right. Suppose a message arrives just before Harbour releases SPJ. It asks for a change to the supplier's bank details. A perfect match of the order, receipt, and invoice would still allow £8,000 to reach the wrong bank. The documents verify the underlying purchase. They tell you little about who controls a newly supplied account.

Separate the work so that no one person can both redirect and release the payment unchecked.

1. The person maintaining the supplier record verifies the request with a known contact through details obtained independently of the message. The UK government's [guidance on payment diversion](https://stopthinkfraud.campaign.gov.uk/protecting-your-business/) explains the value of calling a previously verified number.
2. A second person approves the change. Keep the old value, new value, time, identity, authorisation, and evidence of the check.
3. The person releasing payment compares the proposed payee with the approved record and the matching evidence.
4. A reviewer with read access to the bank and the change history checks unusual amendments, especially those followed quickly by payment.

Suppose the director can override both approvals to meet an urgent delivery. Preventive checks then depend on whether anyone inspects overrides. Flag the payment to an independent reviewer who can obtain the bank record directly and escalate a discrepancy outside the payment team.

In a small business that could mean an owner outside the transaction or an external accountant reporting to the owners. If no independent reviewer is available, acknowledge the weakness. A log editable by the person under review, or collusion between that person and a colleague, defeats much of the protection.

If the supplier reports that the money hasn't arrived, stop further payments to the disputed details, seek confirmation from the bank, preserve the change history, and establish whether the supplier obligation remains. A payment to the wrong recipient can leave the company both out of pocket and still owing the supplier. Restoring the correct master record prevents a repeat. It does nothing on its own to recover the cash or correct the accounts. Keep those actions distinct.

### Double Entry, Debits, and Credits {#why-each-entry-has-two-sides}

We now have enough evidence to record the January events. Begin with the [accounting equation](https://www.accaglobal.com/gb/en/student/exam-support-resources/foundation-level-study-resources/fa1/technical-articles/accounting-equation.html). If cash increases by £40,000 for the share subscription, either another asset must fall or the other side of the equation must increase. In this case equity rises. If equipment costing £12,000 is bought for cash, one asset increases while another falls. A recording system needs a compact way to capture both types of change and a check that all their effects have been entered.

An **account** collects movements of one kind and their resulting balance. Bank, Inventory, and Loan are examples. A **debit** is an entry on the left of an account. A **credit** is an entry on the right.

To derive the convention, write assets on the left of the accounting equation and liabilities plus equity on the right. Put increases on the side where that class of account sits. Put decreases on the opposite side.

That gives a debit to Bank for the £40,000 received and a credit to Share capital for the £40,000 contributed. The loan is a debit to Bank and a credit to Loan. Equipment acquired for cash is a debit to Equipment and a credit to Bank. In each case the debits equal the credits. A debit can represent money received and a credit can represent money paid. The words alone say nothing about whether an event is welcome.

Why does the bank call money arriving in your account a credit? Consider its books. A deposit creates an amount the bank owes its customer. An increase in that liability belongs on the right in the bank's records. Harbour has acquired a claim on the bank, an asset that increases on the left in Harbour's records. The same deposit appears from opposite sides of a relationship.

What about revenue and expenses? We could add every sale directly to equity and subtract every cost. By the end of the month we would know the change in equity and have lost a useful explanation of it.

Instead, accumulate income and expenses in their own accounts until the period ends. Income adds to equity and therefore increases on the credit side. Expenses reduce equity and increase on the debit side. At the close we'll move their net effect into the equity account called **retained earnings**, the cumulative results kept in the business.

Here is the resulting convention for the ordinary accounts. The **normal balance** is the side on which a positive amount of that kind usually appears. Dr and Cr are the usual abbreviations for debit and credit.

| Kind of account | Debit, left | Credit, right | Normal balance |
|:----------------|:------------|:--------------|:---------------|
| Asset | Increase | Decrease | Dr |
| Liability | Decrease | Increase | Cr |
| Equity | Decrease | Increase | Cr |
| Income | Decrease | Increase | Cr |
| Expense | Increase | Decrease | Dr |

A balance on the unexpected side directs attention to a question. Suppose a customer sends £22,000 against a single £21,000 invoice. The extra £1,000 credit could mean a duplicate receipt, a genuine overpayment to refund, or an advance on another order. Check the bank and ask for allocation evidence. If it is money owed back to the customer, showing a liability makes the position clearer than burying it in other customers' positive debts.

There is also a deliberate exception to the usual direction. A **contra account** keeps a deduction separate from the amount it reduces. The loss allowance sits alongside receivables and has a credit balance. Increasing it reduces the net asset. Using a separate account preserves the full amount each customer owes. Accumulated depreciation will do the same for equipment, keeping the original cost visible while reducing the amount carried on the balance sheet.

Now record the purchase on credit. Harbour gains £24,000 of inventory, so debit Inventory. It owes the supplier £24,000, so credit Trade payables. **Trade payables** are amounts due to suppliers for purchases in the ordinary course of trading. No cash leaves and no expense arises from the purchase of saleable goods held for resale.

When £8,000 is paid, debit Trade payables to reduce the debt and credit Bank to reduce cash. Inventory stays at whatever quantity Harbour still holds. A payment to the supplier cannot tell you how many pumps have since gone out.

For a sale, ask separately what Harbour receives and what it gives up. J17 first creates a customer claim. Debit Gross receivables and credit Revenue £21,000. Now remove the goods. Debit Cost of sales and credit Inventory £14,000.

Harbour uses a **perpetual inventory system**, updating its stock record whenever goods move. The second pair follows the delivery immediately. A periodic system can instead derive the cost of goods leaving from opening stock, purchases, and closing stock. Without a separate record of units sold, that calculation alone can mix missing units with legitimate sales.

A **journal** keeps the entries for each event together, with the amount, date, and an explanation or reference. Here is J17 in full. An empty side carries no amount. Each row makes one posting, an entry against an individual account.

| 15 January, source and purpose | Account | Dr £ | Cr £ |
|:-------------------------------|:--------------------|-------:|-------:|
| J17, invoice | Gross receivables | 21,000 | |
| J17, invoice | Revenue | | 21,000 |
| J17, goods issued on D-J17 | Cost of sales | 14,000 | |
| J17, goods issued on D-J17 | Inventory | | 14,000 |
| **Total** | | **35,000** | **35,000** |

What does £35,000 measure? It is the total posted on each side of the journal. Harbour has neither sold £35,000 of goods nor received £35,000 of value from the customer. The first pair records the £21,000 exchange price, the second the £14,000 carrying cost released. Their difference measures gross profit. Adding the postings serves only to check the recording process.

![Invoice J17 and signed delivery D-J17 lead to receivables and revenue postings of £21,000 and cost of sales and inventory postings of £14,000. The individual delivery raises net assets and gross profit by £7,000; cash is unchanged.](figures/harbour-j17-trace.svg)

The table above gives both entries in full; the diagram follows their effects into individual accounts and the reports. It shows this delivery alone, not Harbour's complete totals.

**Double entry** requires the total debits and credits of an entry to agree. There can be several lines on either side. For example, on a separate £3,000 sale for which a customer pays £1,000 at delivery and owes £2,000, debit Bank £1,000 and Gross receivables £2,000, then credit Revenue £3,000. Record the related cost separately. Splitting the proceeds does not split a completed delivery into two periods of revenue.

For compactness we can show a pair of equal postings in one row. Read every amount below twice, once against the account in the debit column and once against the account in the credit column. Use the source register for the date and terms. These are all the January transactions before the month-end adjustments.

| Source | Debit | Credit | £ each side |
|:-------|:-------------------|:-------------------|------------:|
| S01 | Bank | Share capital | 40,000 |
| L01 | Bank | Loan | 20,000 |
| E01 | Equipment | Bank | 12,000 |
| W01 | Prepayments | Bank | 6,000 |
| P01 | Inventory | Trade payables | 24,000 |
| J17, invoice | Gross receivables | Revenue | 21,000 |
| J17, issue | Cost of sales | Inventory | 14,000 |
| T22, till | Bank | Revenue | 3,000 |
| T22, issue | Cost of sales | Inventory | 2,000 |
| R29 | Bank | Gross receivables | 5,000 |
| SPJ | Trade payables | Bank | 8,000 |
| PAYJ | Wages | Bank | 2,000 |

Two rows deserve another look. W01 debits Prepayments because all three months of warehouse service lie ahead at the moment of payment. PAYJ debits Wages because the employees have supplied January's work and the payment covers that work in full. If staff had been paid an advance against next month's work, the timing question would resemble W01. Identical outgoing bank movements can have quite different effects on current profit.

Try reproducing R29 without looking. North Works paid £5,000 towards J17. Which two accounts change? Which one takes the credit?

Cash is an asset that increases, so debit Bank £5,000. The claim is an asset that decreases, so credit Gross receivables £5,000. The bookkeeper in the earlier mistake debited Bank and credited Revenue. Both versions balance.

To correct the mistaken version already posted, debit Revenue £5,000 and credit Gross receivables £5,000. The debit cancels the extra income. The credit puts the reduction where it belongs. Touching the bank again would introduce a second error.

### From Individual Accounts to a Trial Balance

The journal follows events. The **general ledger** collects the same postings by account. A **chart of accounts** names the accounts available and identifies how they are classified.

You can build a ledger on paper by giving each account a page, writing each debit on the left of its page and each credit on the right of its own page, and keeping a reference back to the journal. In a computer system you can group the same records by account without copying them. The check is the same. Every line of the journal must reach the intended account once.

A **T-account** displays that page as two sides separated by a vertical stroke. Draw a T, put the account name across the top, and put the date, reference, and amount in the appropriate half. The rows below pair entries only to save space. A debit opposite a credit on the same row of this display need have no connection with it.

Start with January's Bank account. The entries on the left increase Harbour's deposit and those on the right reduce it.

| Bank, debit entries | Dr £ | Bank, credit entries | Cr £ |
|:--------------------|-----:|:---------------------|-----:|
| 1 Jan S01 | 40,000 | 1 Jan E01 | 12,000 |
| 1 Jan L01 | 20,000 | 1 Jan W01 | 6,000 |
| 22 Jan T22 | 3,000 | 30 Jan SPJ | 8,000 |
| 29 Jan R29 | 5,000 | 30 Jan PAYJ | 2,000 |
| **Debits** | **68,000** | **Credits** | **28,000** |

To find the **balance**, subtract the smaller side from the larger. There are £40,000 more debits than credits. Bank has a debit balance of £40,000.

On a traditional paper ledger you might write £40,000 on the credit side as "balance carried down" to draw a line under two equal totals. It then reappears below the line on the debit side as "balance brought down". Those two annotations carry the balance from one period to the next. Neither is another payment or receipt.

Try Inventory next. The £24,000 cost comes from P01. The two credits should agree with the cost attached to the warehouse issues.

| Inventory, debit entries | Dr £ | Inventory, credit entries | Cr £ |
|:-------------------------|-----:|:--------------------------|-----:|
| 5 Jan P01 | 24,000 | 15 Jan J17 | 14,000 |
| | | 22 Jan T22 | 2,000 |
| **Debits** | **24,000** | **Credits** | **16,000** |

The debit balance is £8,000. Divide by the common cost of £200 and you get 40 pumps. Compare that with a separate quantity calculation, 120 received less 70 delivered to North Works and ten sold at the till. The two agree. An actual count will be needed to find out whether there are 40 pumps to sell.

Now compare the customer and supplier accounts. Read the pairs below as separate T-accounts. The same £16,000 difference will land on opposite sides.

| Account | Debit entry | Dr £ | Credit entry | Cr £ |
|:-------------------|:------------|-----:|:-------------|-----:|
| Gross receivables | J17 | 21,000 | R29 | 5,000 |
| Trade payables | SPJ | 8,000 | P01 | 24,000 |

North Works owes Harbour £16,000. Harbour owes the pump supplier £16,000. Neither party has agreed to settle with the other. Cancelling these balances against each other would obscure a genuine funding risk. The supplier could require payment before North Works pays. The gross amounts and their due dates are useful even when their difference is zero.

In a larger business each of these totals may represent thousands of invoices. Keep the transaction detail by customer in a **subsidiary ledger**. Its open items are bills that still have an amount outstanding, together with the receipts allocated to each. In the general ledger a **control account** summarises that population.

At January close one open item, J17, must account for the entire gross receivables balance. The supplier ledger must likewise support the Trade payables control account. In an integrated system the records can be different views of the same postings. Adding the individual customer amounts to the control account again would double the reported asset.

Write down the balances of the other accounts by finding each name in the journal. Revenue takes credits of £21,000 and £3,000. Cost of sales takes debits of £14,000 and £2,000. Each of the remaining accounts has a single posting. The result is a **trial balance**, a list of the balance on each account at a specified point. We have yet to enter the January adjustments, so this one is **unadjusted**.

| Harbour Supply, 31 January, unadjusted | Debit £ | Credit £ |
|:---------------------------------------|--------:|---------:|
| Bank | 40,000 | |
| Gross receivables | 16,000 | |
| Inventory | 8,000 | |
| Prepayments | 6,000 | |
| Equipment | 12,000 | |
| Trade payables | | 16,000 |
| Loan | | 20,000 |
| Share capital | | 40,000 |
| Revenue | | 24,000 |
| Cost of sales | 16,000 | |
| Wages | 2,000 | |
| **Total** | **100,000** | **100,000** |

Why should the columns agree after we have discarded all the individual movements? Every journal pair started with equal amounts. Taking the balance of one account removes equal amounts from its two sides. With Bank, for example, replacing £68,000 of debits and £28,000 of credits by a single £40,000 debit removes £28,000 from both totals. Repeat that operation for every account. The remaining debits and credits must still be equal. The total on either side of the trial balance is neither total assets nor a measure of sales.

Test the limit of that reasoning. In a separate exercise, an export of these records retains the £5,000 debit to Bank on R29 but loses its credit to Gross receivables. Predict which trial balance column changes before reading on. The error concerns a credit. Does the credit column necessarily fall?

Gross receivables previously had £21,000 of debits less £5,000 of credits. It now has a debit balance of £21,000. The debit column of the unadjusted trial balance rises to £105,000 while credits remain £100,000. The excess is £5,000.

The direction of the difference is useful, but it does not identify a particular missing line. Two unrelated errors could add to the same difference. Compare row counts, source references, and the individual lines of the export with the intact journal.

**If the destination rejected the import**, check that the rejected attempt posted nothing. Regenerate the file from the intact journal, test the paired amounts by reference, and import the complete batch once. A correction in the original books would damage a valid entry. If you rerun this failure after the adjustments, the starting trial balance totals will differ but the gap will still be £5,000.

**If the import has already posted**, look for an entry in **Suspense**, an account for unresolved amounts. Suppose an older import process put a temporary credit of £5,000 there. The destination now balances, and Gross receivables remains wrong. Inspect R29, the bank evidence, the unallocated receipt, and the temporary credit. Once the intended destination is confirmed, use the following repair in that system.

| Approved repair of R29 | Debit £ | Credit £ |
|:-------------------------|--------:|---------:|
| Suspense | 5,000 | |
| Gross receivables, allocated to North Works on J17 | | 5,000 |

The debit cancels the temporary credit. The customer credit leaves £16,000 due. Check that Suspense is zero, the customer detail agrees with the control account, and there is exactly one bank debit for this receipt.

Use only the repair appropriate to the state you found. Importing the complete receipt after clearing suspense would duplicate both sides. The [Association of Chartered Certified Accountants' account of suspense and error correction](https://www.accaglobal.com/gb/en/student/exam-support-resources/foundation-level-study-resources/ffa/ffa-technical-articles/suspense-accounts-error-correction.html) develops this distinction between an unresolved posting and an error that already balances.

Try a harder test with the mistaken sale described earlier. Change the credit on R29 from Gross receivables to Revenue. Which totals change, and what would expose the mistake?

The debit column rises by £5,000 because the customer's debt is too high. The credit column rises by £5,000 because revenue is too high. The trial balance now shows £105,000 on each side. Suspense is empty. The only evidence that one delivery has somehow acquired two revenue entries is the trail back to North Works, the warehouse, and the remittance. That is why the next stage begins outside the ledger.

## Closing January

The unadjusted records suggest a profit of £6,000. Revenue of £24,000 has met £16,000 of costs for pumps and £2,000 of wages. The first set of extracts reported £2,900. Try to explain the £3,100 difference without assuming the extracts are right. Start by checking the events already recorded. Then look for the economic effects that the transaction register could not capture on its own. Only after both tasks can you decide whether the result deserves approval.

### Reconciling Bank, Customers, and Suppliers

A **reconciliation** compares two accounts of the same thing, explains every difference, and identifies what must change. The two sides need the same boundary. A bank statement for one account cannot verify the combined money in three accounts. A statement that ends on the morning of 30 January cannot tell you whether the afternoon payroll cleared. Record the account identity, date, and closing point before looking for differences.

Obtain the bank statement independently of the person who entered the payments. Here is the full statement for Harbour's only account, with the bank's own identifiers. The signs show money flowing into or out of Harbour's account. Start from zero and check the running balance as you go.

| Bank item | Date | Matched reference | Movement £ | Balance £ |
|:----------|:------|:------------------|-----------:|----------:|
| B001 | 1 Jan | S01 | +40,000 | 40,000 |
| B002 | 1 Jan | L01 | +20,000 | 60,000 |
| B003 | 1 Jan | E01 | −12,000 | 48,000 |
| B004 | 1 Jan | W01 | −6,000 | 42,000 |
| B005 | 22 Jan | T22 | +3,000 | 45,000 |
| B006 | 29 Jan | R29 | +5,000 | 50,000 |
| B007 | 30 Jan | SPJ | −8,000 | 42,000 |
| B008 | 30 Jan | PAYJ | −2,000 | 40,000 |

Match in both directions. For each bank item locate the posting, compare amount and payee or payer, and identify the supporting transaction. For each Bank posting find the corresponding item or a reason why it has yet to clear.

Here all eight items match. The bank independently reports £40,000, agreeing with the ledger. An equal number of entries would give weaker evidence. A £2,000 receipt and a £2,000 payment both omitted from the books would leave the closing balance untouched.

Go beyond the bank match for PAYJ. Obtain the list of employees, approved hours and rates, and the authorised payroll total. In this case wages of £2,000 cover all January work and agree with the amount transferred. We omit deductions and employer charges. The statement proves that £2,000 left Harbour's bank account. It cannot establish that the employees existed, that they worked the hours claimed, or that the transfer went to the intended accounts. Those questions belong with personnel records, supervisors, and the payment approval.

Now change the evidence in a separate reconciliation exercise. Keep the receipt R29 in the books on 29 January, but suppose the bank includes B006 on its statement only on 1 February. Assume Harbour already had control of a valid deposit at January close and has dated evidence of lodgement. The January statement then ends at £35,000. Should you record another payment of £5,000 to bring the ledger down to that amount?

Check the subsequent bank record. It shows the same £5,000, same customer, and same reference on 1 February. The statement and the books have captured the same receipt at different times. Record the **deposit in transit** on the reconciliation, keeping it distinct from a journal entry. The reconciliation works from the statement towards the books.

| Timing exercise at 31 January | £ |
|:----------------------------------------------------|-------:|
| Balance on the January statement | 35,000 |
| Add confirmed deposit R29 appearing on 1 February | 5,000 |
| **Statement adjusted for timing** | **40,000** |
| Bank balance in the ledger | 40,000 |
| **Unexplained difference** | **0** |

Mark the item as cleared when the next statement arrives. Keep the 31 January reconciliation with the evidence that resolved it. A payment recorded under a valid settlement policy before it appears as an outgoing bank item works in the other direction. To move from the statement to the books, subtract the payment still in transit. Follow it through to clearance and investigate if it goes stale.

The assumption about control matters. An email promising payment on 29 January with the money first sent on 1 February would leave a customer debt outstanding at the January close. In that case the January bank entry would be premature. Check the payment method, the enforceable rights, and the settlement evidence before treating a gap as a timing item.

Even a legitimate deposit in transit can be unavailable for an immediate outgoing payment. A reconciliation of recorded cash and a check of funds available to spend answer different questions.

Try the opposite kind of difference. Restore the original eight items and suppose the bank also charged a £30 account fee on 31 January, confirmed by its tariff and statement. The bank ends at £39,970. The ledger remains at £40,000. Can you leave the £30 on the reconciliation until February?

There is no matching fee in the books and no reason for the bank to reverse it next month. Debit a bank charges expense £30 and credit Bank £30. In that variant January profit also falls by £30. A reconciliation that carries a real fee forward indefinitely as a timing item hides an expense.

If the bank appears to have taken the fee twice, request evidence and raise the discrepancy with the bank. Establish whether the second debit is valid or recoverable before choosing an accounting treatment. If the company's own ledger contains the duplicate instead, reverse the duplicate with a reference to the original. The size and sign of a difference narrow the search. They do not authorise a journal.

We now return to the original £40,000, with all eight items cleared and no fee.

Reconcile customers separately. For North Works, the January invoice list shows J17 for £21,000. Trace £5,000 from B006 through R29 to the allocation against J17. The internal list of outstanding bills now totals £16,000, equal to Gross receivables. North Works independently confirms £16,000 at 31 January. That last check adds evidence even if the subsidiary ledger and the control account are generated from the same data. The expected loss deducted in the financial statements is Harbour's judgement. A customer confirmation usually addresses the contractual amount.

For the supplier, start with the statement the supplier sends Harbour. Its books record a sale to Harbour, so the supplier calls Harbour a debtor. Harbour calls the supplier a creditor. Translate both statements into a common question, "How much does Harbour still owe?" That avoids confusion over which side each party calls a debit.

Here is the January comparison in pounds, expressed as increases and decreases in the amount Harbour owes.

| P01 and its settlement | Harbour's supplier ledger | Supplier's statement |
|:------------------------------|--------------------------:|---------------------:|
| Opening amount due | 0 | 0 |
| Invoice P01 on 5 January | +24,000 | +24,000 |
| Payment SPJ on 30 January | −8,000 | −8,000 |
| **Due at 31 January** | **16,000** | **16,000** |

What if the supplier's statement still showed £24,000? Match the £8,000 to B007, confirm its destination, and ask the supplier for its unallocated receipts and next statement. If the money reached the supplier under a different reference, send the remittance details so the supplier can allocate it correctly. There is no second £8,000 payment to make.

If B007 went to an unrelated account after a suspicious amendment, the supplier's statement may be accurate. Escalate that difference immediately.

A missing bill can produce a different pattern. Suppose a second consignment arrived on 31 January and the invoice reached Harbour on 3 February. The supplier statement, like Harbour's ledger, might omit it. Inspect the last receiving records before month end and the first invoices afterwards. Under transfer on receipt, record the goods and an amount due for goods received but not yet invoiced in January. Link the February invoice to that amount so it doesn't create a second purchase. An outside statement is useful corroboration, but two parties can both have incomplete records.

Complete the warehouse check too. COUNT-JAN is a signed count of 40 pumps on 31 January. The team records the last receipt GR-J01 and the last issue D-T22, holds movements during the count, and checks for goods belonging to others.

Trace selected stock records to actual units to test existence, and walk the storage area back to the sheets to find omissions. Reconcile 120 received less 80 issued to 40 counted. At £200 each, the count supports £8,000 of inventory. It cannot establish whether those units will realise at least their cost. That requires sales and condition evidence.

### Adjusting Entries for January {#what-has-been-used-or-incurred}

The reconciliations establish that cash, outstanding invoices, and physical units agree with the available records. Profit still reads £6,000. To see what's missing, ask how the business managed to sell 80 pumps without incurring a penny for storage, equipment use, power, borrowing, or credit risk. The answer is in the boundary we drew at 31 January. Some payments covered several months. Others had yet to fall due.

An **adjusting entry** brings an existing balance or an unrecorded effect up to the amount justified at the reporting date. Work from the balance you need at the end of the month.

1. Calculate what should remain on the balance sheet at the closing date.
2. Find what the ledger already shows for that account.
3. Post the difference in the direction that takes the existing balance to the required one. Identify the other account affected.

In January many balances start at zero. In February the second step can make the difference between charging one month's expense and charging two.

Begin with W01. Harbour paid £6,000 on 1 January for three equal months of storage. The operator chooses where and how to store the pumps and can move them between suitable spaces. Harbour buys a service and controls no identified warehouse asset. The pumps are ready for sale before storage. On those facts the recurring service is a period expense as it is supplied.

[IAS 2, paragraph 16 in the UK-adopted text](https://www.endorsement-board.uk/docs/2184/html/), distinguishes storage necessary before a further stage of production. That exception could matter to a producer whose goods must mature before processing.

One of three equal months has elapsed. The service supplied costs £6,000 divided by three, or £2,000. What does Harbour still have?

The right to February and March storage worth £4,000 at the contracted rate. The unadjusted Prepayments account holds £6,000. Credit Prepayments £2,000 to reduce the asset and debit Storage £2,000 to recognise what Harbour has consumed. No bank entry belongs in that pair. The bank movement is already in W01.

Imagine instead expensing the whole £6,000 on payment. January's storage cost would be £4,000 too high and the right to two months of service would disappear. Leave the prepayment untouched and the opposite problem arises. January's cost is £2,000 too low. In each case all three months together could eventually show the right £6,000 total while comparisons between individual months become meaningless.

Equipment also supplies service across periods, but the **asset register** tracks a physical item Harbour will keep using. E01 identifies the supplier invoice, cost, date ready for use, expected useful life, expected value at the end of use, and the method for allocating cost. A register in practice would also identify the item by serial number, location, and responsible person. Match the invoice and payment to one asset, inspect it, and check when it was capable of operating.

**Depreciation** allocates the depreciable amount of that asset over its useful life. Begin with cost of £12,000. Harbour expects no proceeds net of disposal costs at the end of use, so its **residual value** is zero. It expects equal service over 60 months. The **straight-line method** spreads £12,000 evenly across those months, giving £200 each month.

The item was ready on 1 January, so a full month's charge belongs in January. The available-for-use date matters under [IAS 16, paragraphs 50–55](https://www.ifrs.org/issued-standards/list-of-standards/ias-16-property-plant-and-equipment/). An invoice dated a month before installation would require a different start date.

Debit Depreciation £200 and credit Accumulated depreciation £200. The latter is the separate deduction alongside Equipment. The **carrying amount**, the amount left in the balance sheet after deductions, is now £12,000 less £200, or £11,800. The equipment invoice stays at £12,000 in the register. A reader can see both the original outlay and how much has been charged to date.

The executable ledger uses `event_date` on E01 and W01 as the available-for-use and storage service start dates, respectively. These coincide with acquisition or payment in this case. It assumes whole months beginning on the first day and whole-pound monthly allocations.

For a changed case, move the equipment acquisition, availability, and payment to 1 February. January then has £52,000 in the bank and no equipment or depreciation. February ends with £12,000 equipment cost, £200 accumulated depreciation, and £11,800 carrying amount. Storage follows its own dated term. If the acquisition and availability dates differ, a separate availability date and an appropriate partial-month convention are needed.

Return to the original purchase on 1 January. Suppose a dealer offers £12,100 for the equipment at the end of that month. Can Harbour erase January's depreciation?

No. Under our cost method we allocate the cost over the periods expected to benefit. The offer addresses a different question about current sale proceeds. Conversely, if the machine breaks down, a simple £200 allocation may leave too high an amount on the books and Harbour must investigate recoverability. Paying for the equipment, consuming a month's service, and revising its value each require their own evidence.

The electricity bill runs in the other direction. Harbour used power before paying. U-JAN, supported by the reading and the applicable tariff, puts January use at £600. The service is complete. There is no future service to record and there has been no payment. Debit Utilities £600 and credit Utilities due £600.

An **accrued expense** is a cost already incurred for which the corresponding amount remains unpaid. An accrual based on a reading may be an estimate before the final bill arrives. Document the calculation and compare it with the eventual charge.

On 2 February the matching bill is paid. Which account should take the debit when Bank is credited?

A debit to Utilities due removes the £600 liability and a credit to Bank records the payment. Another debit to Utilities would charge the cost twice and leave the January debt outstanding.

Some systems reverse selected accruals at the start of the next month and then record a bill in full as an expense. For £600 the reversal would credit Utilities £600 and debit Utilities due £600. A matching £600 bill charged to Utilities would offset that credit. Harbour uses direct settlement against the liability throughout. Combining both procedures would undo a valid January charge.

Interest behaves similarly. L01 requires £100 each month on an unchanged £20,000 loan, payable the following month. Divide £100 by £20,000 to get 0.005. Multiply by 100 to express that fraction as 0.5%, the monthly rate on the outstanding sum in this example. The contract specifies equal monthly charges regardless of the number of days in the month. We assume no fees or discounts and no repayment of principal before maturity.

Confirm the £100 on statement I-JAN. Debit Interest £100 and credit Interest due £100. The loan account remains £20,000. A review of only the loan principal would miss the £100 already owed for using the money. A review of only the cash payments would show no interest cost in the first month of borrowing. Keep the principal, interest expense, and amount awaiting settlement in separate accounts so you can explain each.

On 2 February Harbour settles both January bills. The February register calls the £600 payment for power UPF and the £100 interest payment IPF. The full ledger programs link these payments to U-JAN and I-JAN in `examples/close_inputs.csv`. A settlement must name an existing bill of the appropriate kind and payee, after the close at which it was accrued. Total part-payments must fit the amount billed.

For example, a £250 payment against U-JAN leaves £350 of the opening bill outstanding. Add February's £700 to obtain £1,050 Utilities due. A payment referring to U-FEB on 2 February fails the date check, even if the total of all journal debits and credits agrees.

Finally, North Works owes £16,000 on an invoice that is still within terms. Is the expected loss necessarily zero?

A customer can become insolvent before the due date. Credit risk begins before a missed payment.

In this case the credit review ALLOW-JAN stipulates a closing loss allowance of £200. North Works is the only customer with a balance due and the opening allowance is zero. Debit Credit loss £200 and credit Loss allowance £200. The control account still reports £16,000. Deduct the allowance to report £15,800 in the balance sheet.

For the ordinary short-term trade receivables in this example, the simplified approach in [IFRS 9, paragraphs 5.5.15 and 5.5.17 in the UK-adopted text](https://www.endorsement-board.uk/docs/2157/html/), concerns expected credit losses over the life of the claim. Measurement considers possible outcomes weighted by their probabilities, the time value of money, and reasonable and supportable information about the past, present, and future available without undue cost or effort. A late receipt can have a cost even if the customer ultimately pays the full nominal sum.

We stipulate the estimates so that you can practise accounting for a change in allowance. They do not establish the adequacy of an IFRS 9 loss model.

Bring these calculations together in the journal below. The dates on W01 and E01 identify the original advance and equipment, while the purpose distinguishes these adjustments from the initial payments. Post all five pairs against 31 January.

| Source and purpose | Debit | Credit | £ each side |
|:-------------------|:-------------|:--------------------------|------------:|
| W01, month used | Storage | Prepayments | 2,000 |
| E01, month used | Depreciation | Accumulated depreciation | 200 |
| U-JAN, power | Utilities | Utilities due | 600 |
| I-JAN, borrowing | Interest | Interest due | 100 |
| ALLOW-JAN, expected loss | Credit loss | Loss allowance | 200 |

Add the debits to expenses. They total £3,100. Subtract them from the unadjusted £6,000 and the result is £2,900.

Now check the other sides independently. Prepayments and the net amounts for equipment and receivables fall by £2,400 in total. Liabilities increase by £700. Net assets fall by £3,100. Both explanations agree without a penny moving in Bank.

### Signing Off the Close

Take the unadjusted trial balance and enter each adjustment against its named accounts. For instance, Prepayments starts at £6,000 debit and takes a £2,000 credit, leaving £4,000 debit. Accumulated depreciation starts at zero and takes a £200 credit. Leave Equipment at £12,000. Reporting the £11,800 net amount in the trial balance as well as a separate deduction would count the depreciation twice.

The following **adjusted trial balance** is the state after adjustment and before the period's income and expenses are cleared. The final column shows how the balances feed the reports. The expense accounts below the revenue line are deducted in arriving at profit.

| Harbour Supply, 31 January | Debit £ | Credit £ | Use in statements |
|:---------------------------|--------:|---------:|:----------------------|
| Bank | 40,000 | | Cash |
| Gross receivables | 16,000 | | Customer claims |
| Loss allowance | | 200 | Deduct from claims |
| Inventory | 8,000 | | Goods held |
| Prepayments | 4,000 | | Future service |
| Equipment | 12,000 | | Equipment cost |
| Accumulated depreciation | | 200 | Deduct from cost |
| Trade payables | | 16,000 | Suppliers |
| Utilities due | | 600 | Unpaid power |
| Interest due | | 100 | Unpaid interest |
| Loan | | 20,000 | Borrowing |
| Share capital | | 40,000 | Owner contribution |
| Revenue | | 24,000 | Sales |
| Cost of sales | 16,000 | | Pumps delivered |
| Wages | 2,000 | | Staff |
| Storage | 2,000 | | Warehouse |
| Utilities | 600 | | Power |
| Depreciation | 200 | | Equipment use |
| Credit loss | 200 | | Collection risk |
| Interest | 100 | | Finance cost |
| **Total** | **101,100** | **101,100** | |

The debit total rose by £1,100 although we added £3,100 of expense debits. Where did the other £2,000 go?

The credit to Prepayments reduced an existing debit balance by £2,000. The remaining credits created or increased credit balances. This is another way to check that you have grouped by account before adding the columns.

Construct the income statement from the bottom part of this table. Sales of £24,000 less the £16,000 cost of pumps leave £8,000. Wages, storage, utilities, depreciation, and credit loss together cost £5,000, leaving £3,000 operating profit. Deduct the £100 interest to get £2,900. There is no tax or other comprehensive income, so that amount is both the increase in retained earnings and January's total comprehensive income.

Construct the balance sheet from the top part. Add £40,000 in Bank, £15,800 of net receivables, £8,000 of inventory, £4,000 of prepayments, and £11,800 of net equipment. You should obtain £79,600.

Deduct supplier debt of £16,000, the two accrued bills totalling £700, and £20,000 of borrowing. The residual £42,900 agrees with £40,000 of share capital plus £2,900 of retained earnings. Before the closing entries, the period's profit is still held in the income and expense accounts, so include it once in the calculation of equity.

The trial balance alone won't reconstruct the month's cash flows. A closing Bank balance of £40,000 could have resulted from many combinations of receipts and payments. Return to the individual bank entries and classify them by purpose.

- **Operations.** Customers paid £3,000 at the till and £5,000 against J17. The pump supplier received £8,000, employees £2,000, and the warehouse operator £6,000. The £8,000 received less £16,000 paid gives an £8,000 outflow.
- **Investing.** The £12,000 equipment purchase consumed cash.
- **Financing.** The shares and loan supplied £60,000. Interest incurred has yet to generate any payment.

The £60,000 raised less £20,000 used leaves £40,000 in the bank. You can now account for every pound of the increase from zero.

An independent reviewer can now ask whether every line describes the right period and whether any entry lacks authority. A close needs named responsibility for the work, evidence of review, and a way to resolve exceptions. Here is one possible division of work for Harbour. The roles describe who does each job, even if a small business has to obtain some of the review from outside.

| Person responsible | Evidence handed on | Review before release |
|:--------------------|:-----------------------|:----------------------------|
| Warehouse supervisor | Count sheets, movement log, cut-off records | Controller checks last and first deliveries and unresolved differences |
| Credit manager | Open invoices, receipts, disputes, loss assessment | Controller compares confirmations, subsequent cash, and assumptions |
| Purchases clerk | Unpaid invoices and unmatched receipts | Buyer confirms quantities, controller challenges missing bills |
| Bookkeeper | Bank tie, asset register, accruals, adjusting journals | Independent reviewer inspects statement, schedules, and approvals |
| Financial controller | Adjusted trial balance and linked statements | Director reviews exceptions, late journals, and changes since the prior version |

The **financial controller** here is the person responsible for the integrity of the accounts. Suppose the controller asks the bookkeeper to halve the allowance after seeing the result. The request would raise profit by £100. Require the revised credit evidence and approval from someone independent of the change. Make both versions visible. A tidy pack in which all figures agree can still conceal an unsupported change.

Now preserve the adjusted balances and the period's statements. The **closing entries** transfer the period's income and expenses into retained earnings and leave their individual accounts ready to measure a new period. Adjustments changed the reported result. Closing entries reorganise that result within the records. They should leave total equity unchanged.

Start with Revenue, which carries a credit of £24,000. Debit it £24,000 and credit Retained earnings £24,000. The expenses carry debit balances. Credit each for its own balance and debit Retained earnings for the same amount. The following pairs form the January closing batch, CLOSE-2026-01.

| Debit | Credit | £ each side |
|:------------------|:------------------|------------:|
| Revenue | Retained earnings | 24,000 |
| Retained earnings | Cost of sales | 16,000 |
| Retained earnings | Wages | 2,000 |
| Retained earnings | Storage | 2,000 |
| Retained earnings | Utilities | 600 |
| Retained earnings | Depreciation | 200 |
| Retained earnings | Credit loss | 200 |
| Retained earnings | Interest | 100 |

Check the Retained earnings account as a T-account. The credit side holds £24,000. The debit side totals £21,100. The £2,900 credit balance is exactly the profit calculated before closing. Revenue, Cost of sales, and all the other expense accounts now show zero. The £40,000 Bank balance is untouched.

Some systems produce monthly reports by filtering dates and perform a formal transfer only at year end. This teaching ledger closes each month explicitly so that you can see which balances survive.

Lock the reviewed period against ordinary posting and preserve the reports, supporting records, and approval history together.

If a valid January document turns up before approval, log the reason, have an authorised person reopen the period, withdraw the superseded close, and post a linked correction. Regenerate the reconciliations, statements, and closing batch from the corrected records. Verify that only one effective closing batch remains and that February's opening balances agree. A silent edit after review leaves readers holding incompatible versions.

Errors discovered after formal financial statements have been issued raise a different reporting question. For example, [IAS 8](https://www.ifrs.org/issued-standards/list-of-standards/ias-8-basis-of-preparation-of-financial-statements/) distinguishes errors involving available information from changes in estimates based on new information. A material prior-period error generally calls for retrospective correction, subject to practicability. A changed estimate affects the period of change and any affected future periods. The authority to reopen an internal ledger does not settle how published comparatives should be presented.

One last test before leaving January. If you extract the balances after closing and get zero sales, how would you recover the £24,000?

Retrieve the preserved adjusted trial balance, or select the January revenue postings excluding the formal closing batch. Do not book a second sale to make a post-close report look familiar. The history is still there. We have simply changed what the balances are ready to measure.

## Reopening the Books and Explaining February

The first close began with an empty ledger. February is harder. Cash arrives for work done last month. Bills get paid for costs already charged. A credit estimate changes even though neither customer has been released from a penny of debt. If we treat February as another blank sheet, we'll have no way to tell these events from new sales, new expenses, or a fresh borrowing. The opening balances supply that missing information.

### Opening Balances and February Transactions {#which-balances-survive}

Imagine the business opening on 1 February. Go to the warehouse. The same 40 pumps are there. Check the customer list. North Works still owes £16,000. The warehouse operator owes two months of storage. Each of these items existed an instant before the month changed. Each belongs in the opening records. The same holds for debts Harbour owes and the owners' accumulated interest.

Here is the January **post-closing trial balance**, also the February opening trial balance. The individual assets, their deductions, the liabilities, and the equity accounts are **continuing accounts**. The income and expense accounts, which measure a period, are often called **temporary accounts**. Their opening balances are zero and are omitted here.

| Harbour Supply, opening 1 February | Debit £ | Credit £ |
|:-----------------------------------|--------:|---------:|
| Bank | 40,000 | |
| Gross receivables | 16,000 | |
| Loss allowance | | 200 |
| Inventory | 8,000 | |
| Prepayments | 4,000 | |
| Equipment | 12,000 | |
| Accumulated depreciation | | 200 |
| Trade payables | | 16,000 |
| Utilities due | | 600 |
| Interest due | | 100 |
| Loan | | 20,000 |
| Share capital | | 40,000 |
| Retained earnings | | 2,900 |
| **Total** | **80,000** | **80,000** |

Why £80,000 on each side when January's balance sheet shows only £79,600 of assets?

Find the two credit balances attached to assets. Deduct £200 of loss allowance and £200 of accumulated depreciation from the gross debit balances. The difference is entirely one of display. If the opening file contained £15,800 of receivables and an additional £200 loss allowance, the file would have lost £200 in the transfer.

Before processing anything new, match these opening balances account by account with the reviewed January close. Check the detail as well. A total of £16,000 due from customers is useful only if it still identifies J17, North Works, and the 14 February due date. A conversion that preserves balances but resets every invoice date to 1 February can make overdue accounts appear current. The trial balance will still agree.

The February register adds the following events. Again, the posting date equals the event date. A payment reference identifies what is being settled even when that bill belongs to January.

| Date in February | Source | Evidence and link | £ |
|:-----------------|:-------|:-----------------------------------------|-------:|
| 2 | UPF | Utility bill U-JAN paid | 600 |
| 2 | IPF | Interest I-JAN paid | 100 |
| 5 | P02 | PO-F01, GR-F01, invoice for 120 pumps at £200 | 24,000 |
| 17 | T17 | Till sales, D-T17, 20 pumps at £320 | 6,400 |
| 20 | R20 | North Works remittance against J17 | 6,000 |
| 24 | F24 | East Works, D-F24, 100 at £320, due 26 March | 32,000 |
| 26 | SPF1 | Pump supplier, balance of P01 | 16,000 |
| 26 | SPF2 | Pump supplier, part of P02 | 10,000 |
| 27 | PAYF | Wages for February paid | 2,500 |

Try the first two payments before looking at the journal. Both require credits to Bank. Which accounts take the debits?

The January close already charged the expenses and left credits of £600 and £100 in Utilities due and Interest due. Debit those accounts to bring each balance to zero. If both payments were charged to expenses again, February profit would be £700 too low after recording February's own costs. The two old liabilities would still be waiting for payment in the books.

Look at the supplier next. P02 adds £24,000 to the £16,000 already due. The supplier is owed £40,000 before the two payments on 26 February. Apply the first £16,000 to P01 to settle it in full. Apply £10,000 to P02, leaving £14,000. Confirm both the zero on P01 and the balance on P02 with the supplier. Allocating both payments to a single running total could make it look as though an old invoice had been ignored.

F24 answers the question left open by the [receivables note](#following-a-number-into-the-notes). One customer owes the entire £32,000 still within terms. East Works takes delivery of 100 pumps on 24 February, confirmed by D-F24. Under the agreed terms Harbour can now bill £32,000 and expect payment on 26 March. It has given up goods that cost £20,000.

Before writing any entries, compare that with R20. In one case a delivery creates a claim. In the other a receipt reduces a claim. Their dates place both events in February, but only one contributes to February's sales.

Here is the journal before the February adjustments. The two issue amounts use the warehouse cost of £200 per unit throughout.

| Source | Debit | Credit | £ each side |
|:-------|:-------------------|:-------------------|------------:|
| UPF | Utilities due | Bank | 600 |
| IPF | Interest due | Bank | 100 |
| P02 | Inventory | Trade payables | 24,000 |
| T17, till | Bank | Revenue | 6,400 |
| T17, issue | Cost of sales | Inventory | 4,000 |
| R20 | Bank | Gross receivables | 6,000 |
| F24, invoice | Gross receivables | Revenue | 32,000 |
| F24, issue | Cost of sales | Inventory | 20,000 |
| SPF1 | Trade payables | Bank | 16,000 |
| SPF2 | Trade payables | Bank | 10,000 |
| PAYF | Wages | Bank | 2,500 |

Now reconstruct the bank balance from the statement, keeping the bank's own identifiers. The first line carries the opening balance across the boundary. All subsequent lines have a matching journal reference.

| Bank item | Date | Matched reference | Movement £ | Balance £ |
|:----------|:------|:------------------|-----------:|----------:|
| Opening | 1 Feb | January close | | 40,000 |
| B009 | 2 Feb | UPF | −600 | 39,400 |
| B010 | 2 Feb | IPF | −100 | 39,300 |
| B011 | 17 Feb | T17 | +6,400 | 45,700 |
| B012 | 20 Feb | R20 | +6,000 | 51,700 |
| B013 | 26 Feb | SPF1 | −16,000 | 35,700 |
| B014 | 26 Feb | SPF2 | −10,000 | 25,700 |
| B015 | 27 Feb | PAYF | −2,500 | 23,200 |

The bank reaches £51,700 on 20 February. Four days later the company's largest sale leaves that balance untouched. Then £26,000 goes to the pump supplier in a single day. Month-end totals conceal that sequence. A manager considering a large order on 24 February could see an unusually comfortable bank balance at precisely the moment the company needed to protect the next two days' payments.

Post the journal to the opening accounts. As a check on the process, Gross receivables takes its £16,000 opening debit, a £6,000 credit, and a £32,000 debit, leaving £42,000 debit. Inventory begins at £8,000, rises by £24,000, and falls by £4,000 and £20,000. It appears to be back at £8,000. Leave the January allowance and accumulated depreciation in place for now.

Here is the resulting trial balance before checking the physical count or updating the monthly estimates. Cleared accounts with zero balances are omitted.

| Harbour Supply, 28 February, unadjusted | Debit £ | Credit £ |
|:----------------------------------------|--------:|---------:|
| Bank | 23,200 | |
| Gross receivables | 42,000 | |
| Loss allowance | | 200 |
| Inventory | 8,000 | |
| Prepayments | 4,000 | |
| Equipment | 12,000 | |
| Accumulated depreciation | | 200 |
| Trade payables | | 14,000 |
| Loan | | 20,000 |
| Share capital | | 40,000 |
| Retained earnings | | 2,900 |
| Revenue | | 38,400 |
| Cost of sales | 24,000 | |
| Wages | 2,500 | |
| **Total** | **115,700** | **115,700** |

The temporary accounts suggest a profit of £11,900. The carried-forward £2,900 is a separate credit to equity. Including it in February's income would produce a peculiar measure combining two months of profit with only one month's revenue. To measure both months, combine both income statements or compare the closing retained earnings with the opening amount after allowing for distributions and other transfers.

### Two Missing Pumps and an Overdue Invoice

The trial balance says Harbour has £8,000 of pumps and customers owe £42,000. The warehouse team can challenge the first amount with a count. For the second, even agreement with every customer leaves a question open. How much will Harbour collect?

#### Checking the Stock Count

The stock record gives you a prediction to test. Prepare a **stock card**, a running quantity and cost record for one product. The common £200 cost makes every quantity independently convertible to pounds. In the table, positive movements are goods received and negative movements are goods that have left or are found missing.

| Warehouse record | Movement in pumps | Pumps left | Cost left £ |
|:--------------------------|------------------:|-----------:|------------:|
| COUNT-JAN, opening | | 40 | 8,000 |
| GR-F01, 5 February | +120 | 160 | 32,000 |
| D-T17, 17 February | −20 | 140 | 28,000 |
| D-F24, 24 February | −100 | 40 | 8,000 |
| COUNT-FEB, 28 February | −2 | 38 | 7,600 |

The last row comes from counting 38 pumps, independently of the expected 40. Resist the temptation to post a loss as soon as a difference appears. Test three possible explanations first.

- **A counting error.** Ask a second person to count without showing them the expected figure. Check other bays, goods segregated for repair, units on a lorry, goods held for a customer, and movements during the count.
- **A timing difference.** Read the last dispatch records in February and the first in March against the contractual transfer terms. Who controlled the goods at midnight on 28 February?
- **A recording error.** Check that GR-F01 recorded what actually arrived. Ask whether two units have been issued twice in one record or missed in another.

Suppose two pumps had been delivered to a customer on 28 February for £320 each on credit, and both the invoice and the warehouse issue had been missed. The count would still show 38. Under Harbour's terms the remedy would be a £640 receivable and sale together with £400 cost of sales and a reduction of inventory. The gross gain would be £240 before credit risk.

Charging a £400 shortage instead would put the right amount in inventory while understating profit by £640 compared with the correctly recorded sale. A correct count alone cannot tell you the other side of the entry.

Return to COUNT-FEB. The recount confirms 38 units. The investigation finds no missing delivery, goods held elsewhere, or cut-off error. Harbour has two fewer pumps than the records support and no claim on a customer for them. Debit Shortage £400 and credit Inventory £400. Record the unresolved cause for follow-up. Neither the count nor the journal establishes theft, damage, or who was responsible. A claim against a carrier would need its own evidence.

The remaining 38 are saleable for more than £200 each after costs of sale. Keep them at £7,600. If two damaged pumps were still present but could be sold for only £150 each after costs, those two units would remain on the card. Their value would fall by £50 each. A count loss and a loss in value can affect the same balance sheet line through different mechanisms. Here only the shortage occurs.

Cross-check the cost. The opening pumps cost £8,000 and purchases added £24,000, giving £32,000 available. Subtract closing stock of £7,600. Of the £24,400 that has left the asset, £24,000 belongs to the 120 pumps sold and £400 to the shortage.

Calling all £24,400 the cost of the 120 pumps delivered would imply a unit cost above £200 and conceal the physical discrepancy. The company can disclose both parts even when it chooses to combine them in a reported subtotal.

#### Matching Receipts to Invoices

Now turn to North Works. An **ageing** groups outstanding debts by time since their due dates. Some reports use time since invoice instead. Check the heading. A 40-day-old invoice on 60-day terms is still current. For these accounts, count the days after the agreed due date, using zero while the debt is within terms.

Start with the individual invoices and allocate only the receipts linked to each one. The following records show the original price, all receipts by 28 February, and what remains. Neither till sales nor the loss allowance enters the schedule.

| Customer and bill | Billed £ | Paid £ | Open £ | Due | Days late |
|:------------------|---------:|-------:|-------:|:-------|----------:|
| North Works J17 | 21,000 | 11,000 | 10,000 | 14 Feb | 14 |
| East Works F24 | 32,000 | 0 | 32,000 | 26 Mar | 0 |
| **Total** | **53,000** | **11,000** | **42,000** | | |

![Timeline of J17 and F24 deliveries, due dates and receipts: J17 has £10,000 overdue and F24 has £32,000 not yet due at the February close.](figures/harbour-debt-ageing.svg)

On the timeline, compare the position of 28 February with the two due dates. The table gives the exact amounts outstanding on that day.

Read J17 from left to right. R29 contributed £5,000 and R20 contributed £6,000, leaving £10,000. The second payment arrived six days after the due date. It reduced the outstanding balance without resetting the terms for the rest. The £10,000 is 14 days late on 28 February. F24 has been open for four days but has 26 days still to run. Asking East Works to explain a missed February payment would misread the contract.

Test the control account with a plausible mistake. Suppose R20 had been put against F24. The total would still be £42,000, made up of £16,000 against North Works and £26,000 against East Works.

Both short examples, `listing_ledger.R` and `listing_ledger.py`, accept this error. They allocate receipts by invoice reference and check the £42,000 total. The full ledgers also check the payer and the dates. R20 names North Works and predates the East Works delivery by four days. Either check would expose the mistake. Both customer confirmations would disagree too.

Move the £6,000 credit from East Works to North Works in the customer records, preserving the original bank receipt and the unchanged control total. This removes £6,000 of apparent arrears.

There is a second mistake with a different signature. Suppose an automatic bank feed and a manual entry both record R20 correctly against J17. Both debit Bank and credit Gross receivables £6,000. Keep the actual bank statement fixed. What would the trial balance, customer list, and bank comparison each tell you?

Work forward from the correct figures. Bank gains an extra £6,000 debit, reaching £29,200. Gross receivables loses £6,000 of debit balance, falling to £36,000. North Works appears to owe only £4,000. East Works still owes £32,000.

The customer list agrees with the control account if the duplicate flowed into both. The trial balance still agrees, even in its column totals, because one debit balance has increased by exactly the amount another has fallen. Hold the allowance fixed while diagnosing the error. Profit and total assets are unchanged.

The independent bank shows exactly one B012 for £6,000. The books show two entries adding £12,000 for the same remittance. North Works confirms £10,000 still due. This is different from the deposit in transit. Waiting for another statement will not make a single receipt settle twice.

Identify the duplicate by its import batch, posting time, and reference. Retain the genuine receipt. Post an approved reversal linked specifically to the duplicate, debiting Gross receivables against J17 and crediting Bank £6,000.

Reperform the checks before releasing the figures. Reading across each row below shows which of them could detect the error. The allowance stays at its intended February closing value for this comparison.

| At 28 February | Duplicate left in £ | After reversal £ |
|:--------------------------------------|-------------------:|-----------------:|
| Bank in books | 29,200 | 23,200 |
| Independent bank | 23,200 | 23,200 |
| North Works in customer ledger | 4,000 | 10,000 |
| North Works confirmation | 10,000 | 10,000 |
| Gross receivables | 36,000 | 42,000 |
| Net receivables after £800 allowance | 35,200 | 41,200 |
| Bank plus net receivables | 64,400 | 64,400 |

Even the sum of bank and net receivables cannot expose this error. But imagine relying on the bank figure to authorise the £8,000 stock purchase. Look ahead to the [March payment dates](#cash-capacity-and-investment). Assume no further receipts before the purchase.

- On 2 March Harbour must pay £14,000 to its supplier, £700 for power, and £100 for interest. Those £14,800 of debts already exist on 28 February.
- On 4 March another £2,500 goes to staff for March work. This is a commitment in the cash forecast. February's wages have already been paid.

Together these payments require £17,300. Deduct that from the incorrect £29,200 and the books suggest £11,900 will remain. Deduct it from the confirmed £23,200 and only £5,900 remains. The £8,000 purchase is £2,100 short. Retest any payment authority based on the false balance and check whether the same import processed other receipts twice.

Try a third situation. This time move the actual R20 receipt and its bank evidence to 1 March. What would you expect at 28 February?

Reverse the original £6,000 February collection in the comparison. Bank is £17,200 and gross receivables are £48,000, including £16,000 still due from North Works. The revised bank and revised books agree. You would need a new dated confirmation of the customer's balance in that scenario.

February sales still stand at £38,400. With the allowance fixed, February profit also stands. In a real review the changed payment history would prompt another look at credit risk. Distinguish this changed history from correcting an extra entry for cash that did arrive in February.

#### Estimating Losses on Customer Debts

Return to the actual case. How much of £42,000 should Harbour expect to collect? The ageing gives grounds to investigate J17, but no certain answer. A slow administrative process, a dispute about goods, and financial difficulty have different implications for the amount and timing of collection. Ask the credit manager to inspect correspondence, subsequent receipts, any repayment plan, and evidence about both customers' capacity to pay. A large invoice within terms can still carry risk.

The credit review ALLOW-FEB stipulates a required closing allowance of £800. Before posting it, inspect the existing credit balance of £200 from January. No debt has been written off. If the allowance must move from £200 to £800, the increase is £600. Debit Credit loss £600 and credit Loss allowance £600. The following schedule carries the estimate forward while keeping the contractual claims visible.

| Harbour Supply, £ | January | February |
|:----------------------------------------|--------:|---------:|
| Opening loss allowance | 0 | 200 |
| Credit loss expense this month | 200 | 600 |
| Allowance used against write-offs | 0 | 0 |
| **Closing loss allowance** | **200** | **800** |
| Gross trade receivables | 16,000 | 42,000 |
| **Net trade receivables** | **15,800** | **41,200** |

Suppose the full £800 target is posted as February's expense. The opening £200 survives, so the allowance reaches £1,000. Net receivables become £41,000 and profit falls from £7,900 to £7,700. The journal balances and the customer confirmations still agree with gross claims.

Check the closing estimate against the credit review, then debit Loss allowance £200 and credit Credit loss £200 to remove the excess. This repair changes profit. Both cash and the amount to collect from customers stay the same.

An allowance is different from a **write-off**. Under [IFRS 9, paragraph 5.4.4 in the UK-adopted text](https://www.endorsement-board.uk/docs/2157/html/), a write-off reduces the gross recorded amount when there is no reasonable expectation of recovering all or part of it.

Consider a separate case in which £300 of J17 has become irrecoverable and was already fully provided for within the £800. Debit Loss allowance £300 and credit Gross receivables £300. The gross claim recorded falls to £41,700 and the remaining allowance to £500. Net receivables remain £41,200 if no other estimate changes. A second expense for the same £300 would double the loss.

Check separately what rights of enforcement remain and what further collection action is appropriate. Neither a late date alone nor a general allowance establishes that a particular balance should be written off.

Return to the full £42,000 of gross claims with no write-offs. A useful note from Harbour's credit manager would read, "North Works owes £10,000 on J17, due 14 February. R20 cleared on 20 February. Obtain confirmation of the remaining payment date and any dispute before the 5 March order decision. Without further cleared funds, the £8,000 stock purchase falls £2,100 short after commitments. East Works owes £32,000 due 26 March." The note names the next action and explains its consequence without treating a promised payment as available cash.


**Optional calculation.** The following equivalent programs allocate the source receipts to the credit invoices shown above. Run them from the `primer_accounting` directory with the accompanying `examples/events.csv`; use `examples/listing_ledger.R` for R or `examples/listing_ledger.py` for Python. They should report J17 outstanding £10,000 and F24 £32,000. The total check alone does not detect a payment assigned to the wrong customer, as the counterexample above explains. If you're working by hand, continue with [the February statements](#connecting-profit-equity-and-cash).

\Needspace{8\baselineskip}

**R:**

```r
library(dplyr)

events <- read.csv("examples/events.csv") |>
  mutate(across(c(posting_date, due_date), as.Date))
close <- as.Date("2026-02-28")
posted <- events |> filter(posting_date <= close)

# Start from credit invoices; attach what each customer has paid against them.
invoices <- posted |>
  filter(event_type == "credit_sale") |>
  select(invoice = source_id, party, due_date, billed = amount)
paid <- posted |>
  filter(event_type == "receipt") |>
  summarise(paid = sum(amount), .by = settles)

open_items <- invoices |>
  left_join(paid, by = join_by(invoice == settles), relationship = "one-to-one") |>
  mutate(
    paid = coalesce(paid, 0),
    outstanding = billed - paid,
    days_overdue = pmax(as.integer(close - due_date), 0)
  )

cat("Customer ledger at 28 February 2026 (£)\n")
print(open_items)

# Check the original fixture after reporting the result.
stopifnot(sum(open_items$outstanding) == 42000)
```

**Python:**

```python
import pandas as pd

events = pd.read_csv("examples/events.csv", parse_dates=["posting_date", "due_date"])
close = pd.Timestamp("2026-02-28")
posted = events.loc[events["posting_date"] <= close]

# Start with delivered credit invoices; allocate receipts by invoice ID.
invoices = posted.loc[posted["event_type"] == "credit_sale",
                      ["source_id", "party", "due_date", "amount"]]
receipts = posted.loc[posted["event_type"] == "receipt"]
paid = receipts.groupby("settles")["amount"].sum().rename("paid")

invoices = invoices.rename(columns={"source_id": "invoice", "amount": "billed"})
open_items = invoices.merge(
    paid, left_on="invoice", right_index=True, how="left", validate="one_to_one",
)
open_items["paid"] = open_items["paid"].fillna(0).astype(int)
open_items["outstanding"] = open_items["billed"] - open_items["paid"]
open_items["days_overdue"] = (close - open_items["due_date"]).dt.days.clip(lower=0)

print("Customer ledger at 28 February 2026 (£)")
print(open_items.to_string(index=False))

# Check the original fixture after reporting the result.
assert open_items["outstanding"].sum() == 42000
```


### Connecting Profit, Equity, and Cash

The count and customer reviews have identified £1,000 of February costs, comprising £400 of missing pumps and a £600 increase in the expected loss. Four more adjustments remain. This time predict the closing balances as well as the charges. The movements will explain why £7,900 of profit accompanied a fall of £16,800 in the bank.

#### From Adjustments to Monthly Performance

February consumes the second £2,000 of the storage advance, leaving only March's £2,000 prepaid. The equipment has now supplied two months of service, so accumulated depreciation must reach £400. The new charge is £200.

The power and interest liabilities returned to zero on 2 February. February's own bill U-FEB supports £700 of power use and I-FEB supports £100 of interest. Both costs are now due for settlement in March.

Post the following pairs at 28 February. The last two implement the count and credit decisions already worked through. Include them once.

| Source and purpose | Debit | Credit | £ each side |
|:-------------------|:-------------|:--------------------------|------------:|
| W01, month used | Storage | Prepayments | 2,000 |
| E01, month used | Depreciation | Accumulated depreciation | 200 |
| U-FEB, power | Utilities | Utilities due | 700 |
| I-FEB, borrowing | Interest | Interest due | 100 |
| COUNT-FEB, shortage | Shortage | Inventory | 400 |
| ALLOW-FEB, increase | Credit loss | Loss allowance | 600 |

The expenses add to £4,000. Subtract them from the £11,900 unadjusted profit to obtain £7,900.

As in January, some credits reduce existing debit balances. Of the £4,000, £2,000 reduces Prepayments and £400 reduces Inventory. That leaves £1,600 added to each trial balance column, taking the total from £115,700 to £117,300.

Here are the adjusted balances before clearing February's temporary accounts. The £2,900 in Retained earnings still belongs to January.

| Harbour Supply, 28 February, adjusted | Debit £ | Credit £ |
|:--------------------------------------|--------:|---------:|
| Bank | 23,200 | |
| Gross receivables | 42,000 | |
| Loss allowance | | 800 |
| Inventory | 7,600 | |
| Prepayments | 2,000 | |
| Equipment | 12,000 | |
| Accumulated depreciation | | 400 |
| Trade payables | | 14,000 |
| Utilities due | | 700 |
| Interest due | | 100 |
| Loan | | 20,000 |
| Share capital | | 40,000 |
| Retained earnings | | 2,900 |
| Revenue | | 38,400 |
| Cost of sales | 24,000 | |
| Shortage | 400 | |
| Wages | 2,500 | |
| Storage | 2,000 | |
| Utilities | 700 | |
| Depreciation | 200 | |
| Credit loss | 600 | |
| Interest | 100 | |
| **Total** | **117,300** | **117,300** |

To turn these balances into comparative accounts, select the same classes and apply the same conventions to each month. Convert the figures to £000 only after computing the totals in pounds. For example, £600 becomes 0.6. A credit to Revenue appears as positive income, while debit balances on expense accounts appear as deductions. Signs in a performance statement show the contribution to profit. The debit and credit columns had a different purpose.

Here is Harbour Supply's statement of profit or loss and other comprehensive income, with a final column covering both months from the start of trading. Read down the February column before comparing across the rows.

| Harbour Supply, 2026, £000 | January | February | Two months |
|:-------------------------------|--------:|---------:|-----------:|
| Revenue | 24.0 | 38.4 | 62.4 |
| Cost of pumps sold | −16.0 | −24.0 | −40.0 |
| **Gross profit before shortages** | **8.0** | **14.4** | **22.4** |
| Shortage | 0.0 | −0.4 | −0.4 |
| Wages | −2.0 | −2.5 | −4.5 |
| Storage | −2.0 | −2.0 | −4.0 |
| Utilities | −0.6 | −0.7 | −1.3 |
| Depreciation | −0.2 | −0.2 | −0.4 |
| Credit loss | −0.2 | −0.6 | −0.8 |
| **Operating profit** | **3.0** | **8.0** | **11.0** |
| Interest | −0.1 | −0.1 | −0.2 |
| **Profit before tax** | **2.9** | **7.9** | **10.8** |
| Income tax, excluded | 0.0 | 0.0 | 0.0 |
| **Profit for the period** | **2.9** | **7.9** | **10.8** |
| Other comprehensive income | 0.0 | 0.0 | 0.0 |
| **Total comprehensive income** | **2.9** | **7.9** | **10.8** |

February profit rose from £2,900 to £7,900. Explain the £5,000 improvement in two steps.

1. **Gross profit rose £6,400.** The extra 40 pumps would have added £4,000 at January's £100 gross profit per pump. Charging £20 more on all 120 February sales added another £2,400.
2. **Other costs rose £1,400.** The shortage cost £400, wages rose £500, utilities rose £100, and the credit loss charge rose £400. Together these used £1,400 of the £6,400 gain.

This comparison starts with January's actual result. The [budget comparison](#from-budget-to-actual-results) will ask how much of the gain management had already expected.

Now transfer February's result to retained earnings. As before, each pair in CLOSE-2026-02 clears the balance on the named income or expense account. Check that the figures below agree with the February column before the change of units to thousands.

| Debit | Credit | £ each side |
|:------------------|:------------------|------------:|
| Revenue | Retained earnings | 38,400 |
| Retained earnings | Cost of sales | 24,000 |
| Retained earnings | Shortage | 400 |
| Retained earnings | Wages | 2,500 |
| Retained earnings | Storage | 2,000 |
| Retained earnings | Utilities | 700 |
| Retained earnings | Depreciation | 200 |
| Retained earnings | Credit loss | 600 |
| Retained earnings | Interest | 100 |

The credits to expenses total £30,500. Retained earnings receives a £38,400 credit and £30,500 of debits, a net credit of £7,900. Add it to the £2,900 opening credit to obtain £10,800.

The post-closing trial balance now has £86,800 on each side. Reconstruct the debit side from Bank, Gross receivables, Inventory, Prepayments, and Equipment at cost. As a check on the credit side, the two deductions from assets total £1,200, liabilities total £34,800, and owners' interests total £50,800.

#### What Belongs to the Owners?

The statement of changes in equity is easiest to read as a running account of the origins of the owners' interest. Start before the shares were issued. Move down the table, adding only rows describing changes and using the bold rows to check the balances reached. No amount has been paid to owners in the two months.

| Harbour Supply, 2026, £000 | Share capital | Retained earnings | Total equity |
|:-------------------------------|--------------:|------------------:|-------------:|
| Opening 1 January | 0.0 | 0.0 | 0.0 |
| Shares issued for cash | 40.0 | 0.0 | 40.0 |
| January profit | 0.0 | 2.9 | 2.9 |
| **At 31 January** | **40.0** | **2.9** | **42.9** |
| February profit | 0.0 | 7.9 | 7.9 |
| **At 28 February** | **40.0** | **10.8** | **50.8** |

A shareholder might ask where to find the £10,800 of retained earnings in the bank. Follow the balance sheet instead. The money supplied by the owners and the results retained in the business have helped finance all its resources. Customers still owe much of the sales price. Part of the equipment will supply service for years. Some resources are financed by credit from suppliers and the lender. The company has made no separate deposit equal to the profits earned.

Here is the complete comparative balance sheet for the teaching case. **Current assets** here are cash and resources expected to be collected, sold, or consumed in the near operating cycle. That cycle runs from acquiring pumps to collecting the sale proceeds. **Current liabilities** here are obligations due in the short term.

The equipment provides service over several years and the company has the right to defer repayment of the loan principal until December 2028, so both sit outside those short-term groups. For real accounts check the operating cycle, twelve-month tests, and rights at the reporting date in [IAS 1, paragraphs 66 and 69](https://www.ifrs.org/issued-standards/list-of-standards/ias-1-presentation-of-financial-statements/).

| Harbour Supply, £000 | 31 January 2026 | 28 February 2026 |
|:----------------------------------------|----------------:|-----------------:|
| Bank | 40.0 | 23.2 |
| Trade receivables, net | 15.8 | 41.2 |
| Inventory | 8.0 | 7.6 |
| Prepayments | 4.0 | 2.0 |
| **Current assets** | **67.8** | **74.0** |
| Equipment, net | 11.8 | 11.6 |
| **Total assets** | **79.6** | **85.6** |
| Trade payables | 16.0 | 14.0 |
| Utilities due | 0.6 | 0.7 |
| Interest due | 0.1 | 0.1 |
| **Current liabilities** | **16.7** | **14.8** |
| Loan, non-current | 20.0 | 20.0 |
| **Total liabilities** | **36.7** | **34.8** |
| Share capital | 40.0 | 40.0 |
| Retained earnings | 2.9 | 10.8 |
| **Total equity** | **42.9** | **50.8** |
| **Liabilities and equity** | **79.6** | **85.6** |

Tie this presentation back to the notes. Equipment cost remains £12,000 at both dates. Deduct accumulated depreciation of £200 and £400 respectively. The £42,000 gross trade claims at February close carry an £800 allowance. Inventory comprises 38 units at £200 and the £2,000 prepayment covers March.

The £14,000 supplier liability is entirely P02. The other £800 of current obligations consists of U-FEB and I-FEB. Someone planning payments can now find which documents to open.

Check the change in equity a second way. Assets increased by £6,000. Liabilities fell by £1,900. A fall in liabilities increases the remainder, so the two movements together explain a £7,900 rise in net assets. That equals February profit under the original assumptions. To see why the equality cannot be used indiscriminately, change one assumption at a time.

**A dividend paid in February.** Suppose a £1,000 dividend was properly authorised and paid to shareholders on 28 February. Assume all conditions for the distribution have been met. We are testing the accounts, without drawing a conclusion about the legal amount available for distribution.

Debit Retained earnings £1,000 and credit Bank £1,000 for the combined effect. If approval created an obligation before payment, show a dividend payable for the interval and clear it on settlement.

Bank would be £22,200, retained earnings £9,800, and equity £49,800. Profit would still be £7,900. The payment goes to owners in their capacity as owners. This variant classifies the dividend paid as financing cash flow, so financing would use £1,100 including interest. Comparing closing and opening equity without adding back the distribution would suggest only £6,900 of earnings, missing £1,000. Restore the original figures before trying the next change.

**A revaluation at the reporting date.** Suppose instead that Harbour applies a revaluation policy to the whole relevant class of equipment, consisting here of one item. A reliable valuation at 28 February gives a fair value of £13,000 after the month's use.

For this asset, [fair value under IFRS 13](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-13-fair-value-measurement/) concerns the price obtainable in an orderly sale between market participants at the measurement date. Assume no earlier revaluation decrease and continue to ignore tax. The increase over the £11,600 carrying amount is £1,400.

Under the revaluation model in [IAS 16, paragraphs 31–40](https://www.ifrs.org/issued-standards/list-of-standards/ias-16-property-plant-and-equipment/), this increase goes through OCI and accumulates in a component of equity called the **revaluation surplus**.

One way to implement the change is to clear the £400 of accumulated depreciation against equipment cost, debiting Accumulated depreciation and crediting Equipment £400. The net asset is still £11,600. Then debit Equipment £1,400 and recognise the corresponding gain in OCI, carrying it to the revaluation surplus in equity. Both steps leave cash untouched.

February profit remains £7,900. Add £1,400 of OCI to reach total comprehensive income of £9,300. Closing equity is £40,000 of capital, £10,800 of retained earnings, and £1,400 of revaluation surplus, or £52,200. Assets rise to £87,000 and liabilities stay at £34,800. Calling all the £9,300 change in equity trading profit would credit the sales team with a change in equipment value.

The surplus is one example of a **reserve**, a separately identified component of equity. Its label helps trace the source of the movement. It says nothing on its own about money set aside or available to distribute. A previous downward revaluation charged to profit could change where an upward movement goes. Future depreciation would also use the revised amount over the remaining life. Check the policy and the history of the asset before generalising this result.

Return to the original cost basis with zero OCI and no dividend. We can now state the general link used in these examples. Start with opening equity, add profit or subtract loss, include other comprehensive income, add owner contributions, and deduct distributions. Transfers between reserves may change the columns of the statement without changing the total. Before applying the link to a published report, check whether the opening figures themselves have been restated.

#### Direct Cash Flow From Bank Records {#cash-from-the-bank-records}

The **direct method** of presenting operating cash flow adds the main classes of customer receipts and subtracts the main classes of operating payments. Use the bank records and their supporting references. A cash sale contributes immediately. A sale on credit contributes only when money arrives. For investing and financing, identify the purpose of each transaction independently of the period in which any associated expense appears.

Begin with February. Customers supplied £6,400 at the till and £6,000 against J17. Subtract the £26,000 paid to the pump supplier, £2,500 paid to staff, and £600 paid for January's power. The result is £12,400 received less £29,100 paid, a net operating outflow of £16,700. Nothing was paid for February storage during February. The £6,000 advance already appeared in January's bank movements.

Here is the direct comparison over both months. The two-month column starts with the balance before trading and finishes with the balance after February. The flows between those points add across the months.

| Harbour Supply, 2026, £000 | January | February | Two months |
|:----------------------------------|--------:|---------:|-----------:|
| Till receipts | 3.0 | 6.4 | 9.4 |
| Collections on credit sales | 5.0 | 6.0 | 11.0 |
| Payments to pump supplier | −8.0 | −26.0 | −34.0 |
| Wages paid | −2.0 | −2.5 | −4.5 |
| Storage paid in advance | −6.0 | 0.0 | −6.0 |
| Power paid | 0.0 | −0.6 | −0.6 |
| **Operating cash flow** | **−8.0** | **−16.7** | **−24.7** |
| Equipment purchased | −12.0 | 0.0 | −12.0 |
| **Investing cash flow** | **−12.0** | **0.0** | **−12.0** |
| Ordinary shares issued | 40.0 | 0.0 | 40.0 |
| Loan drawn | 20.0 | 0.0 | 20.0 |
| Interest paid | 0.0 | −0.1 | −0.1 |
| **Financing cash flow** | **60.0** | **−0.1** | **59.9** |
| **Net change in cash** | **40.0** | **−16.8** | **23.2** |
| Cash at start | 0.0 | 40.0 | 0.0 |
| **Cash at end** | **40.0** | **23.2** | **23.2** |

The £100 of interest in February is the settlement of January's charge. The £100 in February's income statement is the new charge. Equal numbers make it easy to confuse them. Trace the payment through IPF to I-JAN, then trace the outstanding balance to I-FEB.

Increase February's contractual charge to £150 in a separate thought experiment. February profit falls £50, interest due rises £50, and February's cash payment remains £100. The amount paid is governed by the opening bill.

[IAS 7, paragraphs 18–20 and 31–34](https://www.ifrs.org/issued-standards/list-of-standards/ias-7-statement-of-cash-flows/), provides the background to the two methods and to the consistent treatment of interest used here before IFRS 18. Harbour classifies interest paid as a financing flow. In published accounts the starting and ending amounts may include **cash equivalents**, short-term investments readily convertible into known cash amounts with insignificant risk of changes in value. Read the company's reconciliation to the balance sheet before assuming that every reported cash amount is a single unrestricted bank deposit.

#### Indirect Cash Flow From the Income Statement {#cash-from-the-income-statement}

The **indirect method** asks the same operating question from the other end. Start with profit and undo the effects of timing, non-cash charges, and items belonging elsewhere in the cash flow statement. You can derive every sign from a pair of accounts. The most useful check is to turn each part of the income statement into the corresponding receipt or payment and then compare it with the bank.

Start with sales. In February Harbour earned £38,400. Add the £16,000 customers already owed at the start. That gives £54,400 potentially available to collect from sales brought forward and new sales, including till transactions. Customers still owe £42,000 at the end. The missing £12,400 has been received.

Equivalently, deduct the increase in gross customer claims, £26,000, from £38,400 of revenue. This shortcut works here because there were no write-offs, returns, currency movements, or other changes to those claims.

When we start from operating profit, we have already deducted a £600 credit loss expense. There are two ways to allow for it.

- **Use gross receivables.** Deduct the £26,000 increase in contractual claims and reverse the £600 non-cash charge. The net deduction is £25,400.
- **Use net receivables.** The balance rose from £15,800 to £41,200. Deduct that £25,400 increase directly. The allowance has already reduced the increase by £600.

We'll use the second method. Adding back the £600 as well would count the change in allowance twice.

Next reconstruct cash paid for pumps. The income statement contains £24,000 of costs for units sold and £400 of shortage. Together they removed £24,400 from stock. Stock fell by £400, from £8,000 to £7,600. This means Harbour acquired £400 less stock than it used or lost, so purchases were £24,000.

Add £16,000 owed at the start and subtract £14,000 owed at the end. The payment to the supplier is £26,000.

Translate that calculation into adjustments to profit. Add £400 for the reduction in inventory. Subtract £2,000 for the reduction in supplier credit. Starting with £24,400 of expense already deducted, the effect is minus £24,400 plus £400 less £2,000, or minus £26,000.

The inventory movement has already offset the shortage for cash purposes. An extra £400 addition for missing goods would overstate cash. The loss is economically real even though no separate cheque was written for it.

Finish the calculation by asking how much cash went out in February for each remaining charge.

- **Storage.** The £2,000 expense used up £2,000 of prepayment. Add back the decrease in that asset to reach zero paid.
- **Power.** The expense reduced February profit by £700. The unpaid balance rose from £600 to £700, so add back the £100 increase. The cash effect is minus £700 plus £100, an outflow of £600.
- **Wages.** The £2,500 expense required exactly £2,500 of cash. No adjustment is needed.
- **Depreciation.** Add back £200. This charge allocates a past investing outlay. The actual equipment purchase remains in investing cash flow in January.

These trading balances are often discussed as **working capital**. Here we mean operating assets such as customer debts, inventory, and prepayments, less operating liabilities such as trade payables and accrued power. We leave out the bank itself and financing balances.

The broader balance sheet definition of net working capital, current assets less current liabilities, can include both cash and items that this operating calculation excludes. State the definition before using a change in working capital to explain cash.

An increase in an operating asset usually ties up money in these calculations. An increase in an operating liability usually means some cost has yet to be paid. The reason is visible in the examples. Uncollected revenue increased profit ahead of cash. Using supplier credit allowed goods to arrive ahead of the cash outlay. A decrease reverses the sign. Check for changes with some other cause before borrowing this rule for a complex company.

Here is the indirect calculation. In each column start from profit before tax and add back the finance charge to reach operating profit. From there the rows are signed adjustments to that operating figure. The January opening trading balances were all zero.

| Harbour Supply, 2026, £000 | January | February | Two months |
|:--------------------------------------|--------:|---------:|-----------:|
| Profit before tax | 2.9 | 7.9 | 10.8 |
| Add interest expense | +0.1 | +0.1 | +0.2 |
| **Operating profit** | **3.0** | **8.0** | **11.0** |
| Add depreciation | +0.2 | +0.2 | +0.4 |
| Deduct rise in net receivables | −15.8 | −25.4 | −41.2 |
| Inventory decrease or (increase) | −8.0 | +0.4 | −7.6 |
| Prepayment decrease or (increase) | −4.0 | +2.0 | −2.0 |
| Trade payables increase or (decrease) | +16.0 | −2.0 | +14.0 |
| Add increase in utilities due | +0.6 | +0.1 | +0.7 |
| **Operating cash flow** | **−8.0** | **−16.7** | **−24.7** |

Trace January's £3,000 operating profit to its £8,000 operating outflow. After adding £200 of depreciation, deduct £15,800 for claims still outstanding after expected losses, £8,000 for stock held, and £4,000 for future storage. That takes the calculation to minus £24,600. Add the £16,000 of supplier financing outstanding and £600 of unpaid power. The result is minus £8,000. The large supplier balance explains how Harbour could afford the initial stock purchase without paying for it in full.

Now follow February in pounds. £8,000 plus £200 of depreciation gives £8,200. Deduct £25,400 for the increase in net receivables and the result is already minus £17,200.

Add £400 for inventory and £2,000 for prepayments, subtract £2,000 for payables, and add £100 for utilities due. The result is minus £16,700, agreeing with the direct method. The change in customer debts dominates the calculation. The earlier ageing tells us how much of that closing balance is even due for collection.

Interest due is outside the trading adjustments. We started from a figure before interest and put the £100 actually paid in financing. There is no investing movement in February. Add the £100 financing payment to the £16,700 operating outflow to explain the £16,800 fall in the bank.

Why leave interest due out of the calculation? Try adding the increase in that liability to operating cash. In February the balance stays at £100, so the mistake would be invisible. In January it rose from zero to £100. Adding £100 would reduce the apparent operating outflow to £7,900 even though the bank shows £8,000 went out. Starting from operating profit already excludes the interest charge.

Test the calculation by deliberately adding back both the £600 credit loss and the £400 shortage after using the net movements above. Operating cash flow becomes minus £15,700. The resulting closing bank amount is £24,200 after interest. There is no unexplained £1,000 receipt to find. The adjustment method has counted the same effects twice. Rebuild the customer and inventory movements separately before changing any cash record.


![Waterfall from February operating profit of £8,000 to operating cash outflow of £16,700, then to the £16,800 fall in bank cash.](figures/harbour-cash-bridge.svg)

Find the step where the running total first falls below zero. The £25,400 increase in net receivables more than absorbs operating profit and the depreciation adjustment together. You can trace the same amounts in the indirect calculation and check the final outflow against the bank records.


**Optional calculation.** The next equivalent programs rebuild both closes from the accompanying source records and reconcile February operating cash. Run `Rscript examples/listing_bridge.R` or `python examples/listing_bridge.py` from the primer directory. Each listing uses the corresponding complete `examples/bridge` and `examples/ledger` modules and comma-separated value (CSV) files. Both approaches should produce an operating outflow of £16,700. A balance changing for an acquisition or foreign currency translation would require additional analysis. To continue by hand, return to [the order decision](#the-decision-the-accounts-support).

Read the records with `inputs()`. The `close_case` loop posts each month, reconciles the bank and invoice balances, and transfers the result to retained earnings. `statements` then compares the two closes. Subtract January from February to get the movements. An increase in an operating asset uses cash, while an increase in an operating liability preserves it. A decrease reverses the sign. Use net receivables and inventory so the allowance and shortage enter once.

\Needspace{8\baselineskip}

**R:**

```r
source("examples/bridge.R")

# Rebuild the comparative statements from the dated source records.
records <- inputs()
closes <- close_case(records)
comparison <- statements(closes)
summary <- comparison$summary

january <- summary |> filter(month == "2026-01")
february <- summary |> filter(month == "2026-02")

# Subtract increases in operating assets and add increases in liabilities.
# Add back depreciation because it used no cash.
operating_cash <- with(february, operating_profit + depreciation -
  (net_receivables - january$net_receivables) -
  (inventory - january$inventory) -
  (prepayments - january$prepayments) +
  (payables - january$payables) +
  (utilities_due - january$utilities_due))

cat("February indirect operating cash (£)", operating_cash, "\n")
cat("February direct operating cash (£)", february$operating_cash, "\n")

# Check the original fixture after reporting the result.
stopifnot(operating_cash == february$operating_cash, operating_cash == -16700)
```

**Python:**

```python
from bridge import statements
from ledger import close_case, inputs

# Rebuild the comparative statements from the source records.
records = inputs()
closes = close_case(records)
summary, bridge = statements(closes)

change = summary.loc["2026-02"] - summary.loc["2026-01"]
february = summary.loc["2026-02"]

# Subtract increases in operating assets and add increases in liabilities.
# Net receivables and inventory already reflect the closing estimates.
operating_cash = (
    february["operating_profit"] + february["depreciation"]
    - change["net_receivables"] - change["inventory"] - change["prepayments"]
    + change["payables"] + change["utilities_due"]
)

print(f"February indirect operating cash (£): {operating_cash:,.0f}")
print(f"February direct operating cash (£): {february['operating_cash']:,.0f}")

# Check the original fixture after reporting the result.
assert operating_cash == february["operating_cash"] == -16700
```


#### The Decision the Accounts Support

Put the statements beside the original question. Harbour has £23,200 at 28 February. The supplier needs £14,000 on 2 March and power and interest require another £800 that day. This leaves £8,400. Payroll of £2,500 on 4 March reduces it to £5,900.

All 38 existing pumps are committed elsewhere. An order requiring 40 newly purchased pumps at £200 each would need £8,000 on 6 March, before the new customer pays. With no credit facility or other receipts, Harbour is £2,100 short.

Which fact would change the answer?

A larger reported profit alone would do nothing. A confirmed £10,000 settlement of J17 clearing before the decision would leave £15,900 before the purchase and £7,900 afterwards. The invoice falling due on 26 March cannot fund a payment on 6 March under its existing terms. Use a promised collection date to test a scenario. Revise the amount available to spend when the money clears.

You can now follow the argument backwards. The £2,100 shortfall rests on a dated calendar. The starting cash comes from the independently reconciled bank. The supplier payment comes from P02 after two February settlements were allocated to their proper bills. The possible £10,000 receipt comes from one January delivery after two part-payments. The £7,900 profit comes from a different set of movements, including a large February delivery to East Works. No single line of the accounts supplies that explanation.

There are still judgements to test before trusting the apparent improvement. What if the remaining pumps can sell only at a loss, the equipment will wear out sooner than expected, or a customer has a valid claim against Harbour? Each possibility can alter a reported amount without a corresponding payment today. We can now vary those assumptions one at a time against a set of accounts whose underlying movements we understand.

## Judgements Behind the Headline Figures

Harbour counted 38 pumps and recorded £7,600 of stock. Which part can you check by visiting the warehouse? You could count boxes, open a sample, check serial numbers, and look for damage. To defend £7,600 you would also need evidence of ownership, cost, and what the company can still realise from selling the goods. The count settles only part of the question.

The same distinction runs through the balance sheet. A bank statement helps establish what Harbour paid for its equipment. It tells you very little about how much service the equipment has left. A solicitor's letter may establish an obligation even though nobody has sent a bill. In the following separate variations, start with the corrected February accounts each time. None of the changes carries into the next variation or into Harbour's March order decision.

### Stock, Equipment, and Intangibles

Suppose four of the 38 pumps have damaged casings. A dealer offers £185 each, subject to replacement packaging costing £8 and delivery costing Harbour £7 per pump. This is the best evidence available of the price in the ordinary course of business and the costs necessary to complete the sale. How much should Harbour carry for those four pumps?

Start with what a sale would leave. From £185 take away £8 and £7. The result, £170 per pump, is the **net realisable value** on these assumptions. Compare it with the £200 cost. Carrying each at £200 would postpone a loss of £30 already apparent at the reporting date.

Under [IAS 2, paragraphs 9–18 and 28–34](https://www.ifrs.org/issued-standards/list-of-standards/ias-2-inventories/), measure these goods at the lower of cost and net realisable value. Debit an inventory write-down expense £120 and credit inventory £120, directly or through an allowance against inventory.

You can check the result two ways. The 34 sound pumps at £200 give £6,800 and the four damaged pumps at £170 give £680. Together they amount to £7,480, the original £7,600 less £120. February profit before tax falls from £7,900 to £7,780.

Compare this with the shortage already in the accounts. The shortage changed the quantity by two. This adjustment leaves all 38 on the count sheet. Ordering replacements for six missing pumps would compound the mistake.

Why not offset the loss against the profit expected on the other 34 pumps? Harbour still has to make those sales. An expected gain on sound stock does nothing to help it recover the cost of the damaged goods. IAS 2 normally applies this test item by item, allowing appropriate groups of similar or related items in some circumstances. Nor is the £170 the dealer's offer alone. If the dealer collected the pumps and supplied the packaging, the calculation would change.

Try carrying the estimate into the next month. Before any sale, a shortage of spare parts lifts the net amount obtainable to £210 per damaged pump. Assume the new evidence justifies a reversal.

Starting at £170, add back £30 each, stopping at £200. The reversal reduces inventory expense by £120. Crediting a further £40 gain would carry the pumps above original cost. If the pumps had already been sold, there would be no inventory left to remeasure.

Now consider what entered the £200 cost in the first place. A buyer who pays £195 plus £5 inbound carriage to bring a pump to the warehouse has spent £200 to get the saleable item there. Harbour's separate three-month storage contract keeps already saleable pumps on a shelf. Its cost passes through expense as the service is consumed.

In a production process that requires storage before another production stage, ask again what brings the goods to their present condition. Treating every warehouse invoice alike can move expense into stock and lift reported profit merely because goods remain unsold.

Equipment poses a different problem. Harbour bought it for use over many sales. The register starts at £12,000 when it is ready for use, subtracts January and February depreciation of £200 each, and reports a **carrying amount** of £11,600. That is the asset's recorded amount after those charges. Nobody has offered to buy it for £11,600.

Consider three invoices received by the workshop manager.

- An ordinary £300 service restores normal operation. Charge the service consumed to expense.
- A replacement motor costing £2,400 will support future production, meets the recognition conditions, and can be measured reliably. The old motor is included in the register at a remaining £500. Add £2,400 for the new component, remove the old £500 carrying amount, and recognise a £500 disposal loss if there are no proceeds. Depreciate the new motor over its own useful life when available for use.
- An invoice for training operators costs £900. The course may benefit Harbour for years, but Harbour cannot generally control the resulting skills as an identifiable asset. Expense the training when received.

Calling the second payment **capital expenditure** means that the cost enters an asset account. It still reaches profit through subsequent use, impairment, or disposal. To test a manager's claim that maintenance should be capitalised, request the work order, the component replaced, evidence of future benefits, and the old register entry. Adding the new motor and retaining the old one leaves equipment £500 too high. [IAS 16, paragraphs 7–14, 43–62, and 67–72](https://www.ifrs.org/issued-standards/list-of-standards/ias-16-property-plant-and-equipment/) explains the recognition, component, and removal decisions.

How would you respond if a new engineering report at the end of February cut the remaining useful life of the original equipment to 40 months? Assume no residual proceeds and no separate impairment.

From March spread £11,600 over 40 months, giving £290 a month. The old forecast implied 58 months at £200. Charging £290 over the new period uses up exactly the amount left. Recalculating all previous depreciation as though the new information had always been available would distort the historical comparison.

To decide what to do with a revised figure, ask what changed and when the evidence became available.

- **Estimate.** A shorter useful life based on new operating experience is a change in estimate. Include its effect in the period of revision and future periods as applicable.
- **Error.** A clerk who ignored a signed original cost of £12,000 and entered £21,000 made an error. For a material prior-period error in published IFRS accounts, [IAS 8, paragraphs 32–49](https://www.ifrs.org/issued-standards/list-of-standards/ias-8-basis-of-preparation-of-financial-statements/) generally requires retrospective correction, subject to practicability. Changing the life to absorb the extra £9,000 would conceal the error.
- **Policy.** A new basis for measuring a class of assets raises a change in accounting policy. Check the relevant standard's transition rules before deciding how to present the comparative.

A shorter life can also be evidence of a separate loss of value. Suppose a technology change destroys demand for a product made on one dedicated machine. Can the business recover the £11,600 it still carries?

It can sell the machine or use it. Suppose fair value less costs of disposal is £8,700 and the present value of the future cash flows from use and final disposal, its **value in use**, is £9,400. The more valuable route supports £9,400. On the cost basis record an **impairment** loss of £2,200, then depreciate the reduced amount over the remaining life. If the disposal amount alone were £12,000, it would already support £11,600.

That example assumes independent cash flows. A conveyor feeding a packing line rarely earns revenue by itself. Under [IAS 36, paragraphs 9–22 and 59–66](https://www.ifrs.org/issued-standards/list-of-standards/ias-36-impairment-of-assets/), find the smallest group that generates cash inflows largely independent of other assets, a **cash-generating unit**, when you cannot determine recovery for the asset individually.

Combining every weak depot with a thriving neighbour can hide a loss. Separating a conveyor from the only line it serves can make useful equipment look worthless. Challenge both the boundary and the forecast. We will work out how to convert later cash into a present value in the vehicle lease below and again in the order decision.

An asset need not have a casing or serial number. Suppose Harbour acquires a separately identifiable software licence that it controls, ready for use on 1 January for £3,600. Assume an expected three years of even use, no residual value, and no impairment. Debit the licence asset and credit bank £3,600. Charge £100 a month, leaving £3,400 at the end of February. The periodic charge for this finite-life **intangible asset** is called amortisation.

If the supplier merely lets Harbour access its own hosted application for three years, first identify what Harbour controls. A prepayment for future access can be the appropriate asset even if the purchase order calls it "software".

What if Harbour pays its own staff to develop software? Time sheets establish expenditure. They cannot establish that the project works or that Harbour can complete it. [IAS 38, paragraphs 8–17, 51–71, and 88–108](https://www.ifrs.org/issued-standards/list-of-standards/ias-38-intangible-assets/) charges research to expense. For development, establish technical feasibility, the intention and ability to complete and use or sell the asset, probable future benefits, adequate resources, and reliable measurement of attributable cost.

If the team spends £8,000 investigating possibilities and then £5,000 on qualifying development after it can demonstrate all those conditions, only the latter £5,000 enters the asset here. Later success cannot recover previously expensed research into the balance sheet. A label such as "innovation spend" tells you very little about the evidence available at each date.

### Borrowing and Leasing {#borrowing-leasing-and-tax}

Harbour's lender advanced £20,000. The principal falls due in December 2028. At £100 interest a month it costs Harbour £5 each month for every £1,000 borrowed. The February bank payment clears January's interest, February's own £100 remains payable, and the lender still has a £20,000 claim for principal. A bank feed labelled "loan repayment" cannot tell you how to split the entry.

Try a payment of £2,100 instead, on terms allowing an early reduction of principal. Suppose the lender confirms £100 accrued interest and £2,000 principal. Debit interest payable £100, debit the loan liability £2,000, and credit bank £2,100. The loan is now £18,000. Expensing the entire payment would leave the loan at £20,000 and repeat the accrued interest charge. Rebuild the next interest calculation using the actual reduction date and agreement.

Principal can differ from the liability's carrying amount. A borrower receives £9,800 net of an eligible £200 transaction fee on a simple one-year £10,000 borrowing, and pays £10,500 at maturity. With only these two flows, the cost is £700 over £9,800, or about 7.14% for the year. The stated £500 interest alone would suggest 5% on the face amount.

At **amortised cost**, an effective interest calculation takes the opening £9,800 up to £10,500 before settlement. It spreads applicable fees through the financing cost. Check the instrument's classification and terms before extending this treatment to a different borrowing. See [IFRS 9, paragraphs 4.2.1, 5.1.1, and Appendix A](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-9-financial-instruments/).

A lease can give Harbour the use of equipment without requiring the whole purchase price today. Compare two contracts. Harbour's warehouse operator can choose where to store the pumps and how to run its facilities. Harbour buys a service.

In the second contract Harbour takes an identified vehicle for two years. The supplier has no substantive substitution right. Harbour gets substantially all the economic benefits of use and decides which routes and consignments to carry throughout the period. Safety restrictions protect the vehicle. They leave those decisions with Harbour. These facts give Harbour control of the use of an identified asset under [IFRS 16, paragraphs 5–9 and B9–B31](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-16-leases/).

The vehicle comes with two payments of £5,500 at successive year ends. Assume a discount rate of 10% a year, no initial payment, incentive, direct cost, restoration obligation, ownership transfer, or purchase option. The vehicle lasts much longer than the contract. How much is the promise worth today?

If you set aside £5,000 and could earn 10% over a year, you would have £5,500 in time for the first payment. Reverse the growth calculation by dividing £5,500 by 1.10. For the second payment divide by 1.10 twice, getting £4,545.45. Together the amounts give a **present value** of £9,545.45. Discounting expresses payments on different dates in money of one date.

The rate in a real lease depends on the contract and the applicable rules. Under IFRS 16 use the rate implicit in the lease if readily determinable, otherwise the lessee's incremental borrowing rate.

At commencement debit a right-of-use asset and credit the lease liability for about £9,545.45 each. The asset represents Harbour's right to use the vehicle for two years. The liability measures the unpaid promise. Now roll forward the liability. The passage of time brings each payment closer, so each year add interest on the outstanding amount before deducting the payment.

| Year | Opening debt | Interest | Payment | Closing debt |
|---|---:|---:|---:|---:|
| First | £9,545.45 | £954.55 | £5,500 | £5,000 |
| Second | £5,000 | £500 | £5,500 | £0 |

In year one debit interest expense £954.55 and credit the liability. Paying £5,500 then reduces the liability by the whole payment, leaving a net reduction of £4,545.45 from commencement.

Depreciate the asset by about £4,772.73 in the first year and the remaining £4,772.72 in the second, allocating the rounding penny. The first year's income statement bears about £5,727.28. The second bears £5,272.72. The two years together still cost £11,000.

Paying in advance, extending the term, or adding a service component could change the schedule. Short-term and low-value exemptions need separate assessment. See IFRS 16, paragraphs 18–38. Keep this schedule for the comparison with US reporting.

### VAT and Income Tax

How much of a customer's payment belongs to Harbour? Start with a sale in which the money includes someone else's tax. For this isolated example assume a business registered for **value added tax** (VAT), a stipulated 20% rate on both transactions, valid invoices, full input recovery, and both transactions in the same tax period. Ignore payment-based tax schemes. The example uses the mechanism described in [HM Revenue & Customs' VAT Notice 700, section 4](https://www.gov.uk/guidance/vat-guide-notice-700). It makes no claim about the rate due on any particular supply.

The supplier charges £200 plus £40 VAT. Harbour charges the customer £300 plus £60 VAT. Follow the invoices before settling either one.

| Event | Debit | Credit |
|---|---|---|
| Buy one pump | Stock £200 and recoverable VAT £40 | Supplier £240 |
| Deliver it | Customer £360 | Revenue £300 and output VAT £60 |
| Release its cost | Cost of sales £200 | Stock £200 |

Harbour can recover the £40 **input tax** and owes £60 **output tax**. This leaves £20 payable to the tax authority. On full settlement £360 comes in, £240 goes to the supplier, and £20 goes to the authority. The £100 left agrees with £300 revenue less £200 expense.

Recording the two gross invoices as revenue and cost would suggest a £120 margin and hide the £20 claim. If the input tax were irrecoverable, revisit the cost of the asset. A recoverable balance would then have no support.

Income tax raises a different timing problem. Assume for this illustration an enacted 25% income tax rate both now and when timing differences reverse. Start with £5,000 profit before equipment depreciation and tax. A year's accounting depreciation is £2,400, leaving £2,600 accounting profit.

Suppose the tax calculation instead allows a £4,000 deduction this year and eventually allows exactly the £12,000 cost. The taxable profit is £1,000 and **current tax** is £250. Assume no other tax differences.

Why doesn't the tax charge stop at £250? Look at the future deductions. The equipment has £9,600 left in the accounts and £8,000 still available to deduct for tax. Recovering £9,600 through use with only £8,000 of deductions will expose another £1,600 to tax relative to the future book charges. This difference between carrying amount and **tax base** is a taxable temporary difference. Here it produces a **deferred tax liability** of £400.

With zero opening balances and all the effects in profit, debit tax expense £650, credit current tax payable £250, and credit deferred tax liability £400. Profit after tax is £1,950. If Harbour pays £100 to the authority now, current tax payable falls to £150. Deferred tax remains £400. The payment settles part of a bill. It has no role in determining the year's total expense.

Check the reversal. Suppose next year's deductions fall to £800 while book depreciation remains £2,400 and operating performance repeats. The accounts now carry £7,200 and the tax base is also £7,200. Current tax rises to £1,050 on £4,200 taxable profit.

Release the £400 liability through a tax credit. The year's tax expense is again £650. Over two years both current tax assessments sum to £1,300. The timing advantage has run out.

[IAS 12, paragraphs 5–12, 15, 24, 46–53, and 58–61A](https://www.ifrs.org/issued-standards/list-of-standards/ias-12-income-taxes/) sets conditions and exceptions, including a future taxable profit test for many deferred tax assets. A potential deduction that a business cannot use deserves particular attention.

### Obligations and Events After the Close

Suppose Harbour sold 120 pumps with a contractual promise to fix manufacturing defects. Treat this as assurance that the goods meet specification, with no additional service sold. The rights of buyers already exist. Nobody has yet made a claim. Would you wait for the first repair invoice?

First ask whether past sales have created a present obligation. Next ask whether settling obligations of this kind will probably require resources and whether a reliable estimate can be made. For a large class of similar warranties consider the class together. A low chance of a claim on any one pump can coexist with a high chance of some claims across the class. Assume those tests are met and prompt settlement makes discounting immaterial. A **provision** records the obligation despite uncertainty over its amount or timing.

For a simple estimate, let 90% of pumps need no repair, 8% need a £50 repair, and 2% need £300 of work. Across many similar pumps that gives £4 of minor repairs and £6 of major repairs per pump on average. For 120 sales the expected cost is £1,200.

Debit warranty expense and credit a provision £1,200. A £50 repair paid later against that estimate reduces both bank and provision, leaving £1,150 before further review. Expensing it again would charge the same repair twice.

Challenge the estimate with actual returns by model, batch, and age. If one faulty batch supplies most of this year's sales, last year's average may be a poor guide. A plan to advertise next year is different. Harbour can cancel an uncommitted campaign. A budget and a wish to smooth profit cannot create a present obligation.

Under [IAS 37, paragraphs 14–30, 36–52, and 84–92](https://www.ifrs.org/issued-standards/list-of-standards/ias-37-provisions-contingent-liabilities-and-contingent-assets/), distinguish a recognised provision from a possible obligation, or a present obligation that fails the outflow or measurement tests. A **contingent liability** generally calls for disclosure unless the possibility of outflow is remote.

For example, take a disputed allegation of property damage that legal advisers regard as possible but less than probable. Explain its nature and the estimated financial effect where practicable. Reassess as evidence arrives.

Which evidence belongs in February? Suppose the accounts will be authorised for issue on 20 March. On 6 March an engineer finds corrosion in a sealed batch and establishes that it was already present on 28 February. On 8 March a separate consignment is destroyed when a roof collapses in a new storm. Both reports reach the accountant in March. Only one describes a condition that existed at the reporting date.

Use the engineer's evidence in estimating the February write-down or warranty obligation, taking care to distinguish unsold units from units already sold. Account for the new storm damage in March. For a material non-adjusting event disclose its nature and estimated financial effect, or explain why that estimate cannot be made.

[IAS 10, paragraphs 3–10 and 14–22](https://www.ifrs.org/issued-standards/list-of-standards/ias-10-events-after-the-reporting-period/) makes the distinction turn on the condition illuminated by the event. A customer entering insolvency after the close may confirm that a debt was impaired at the close. Ask what caused the failure and when the financial distress arose.

There is a larger question if the storm destroys the only site and the lender withdraws support. The **going concern** basis assumes the company will continue operating. Estimates of recovery through years of use make little sense if management intends liquidation or cessation, or has no realistic alternative. That conclusion after the reporting date changes the basis of preparation itself. Where continuation remains appropriate but material uncertainties cast significant doubt on it, examine the disclosure of those uncertainties.

Under the pre-transition [IAS 1, paragraphs 25–26](https://www.ifrs.org/issued-standards/list-of-standards/ias-1-presentation-of-financial-statements/), management considers available information about the future covering at least twelve months from the reporting date. Local requirements can extend the assessment.

Ask for dated cash forecasts, loan conditions, available facilities, and evidence supporting proposed remedies. Try the forecast with collections delayed and without unsigned finance. Harbour can turn down an optional order. A company that cannot meet existing wages or renew a necessary facility faces a different problem. A sizeable equity balance cannot settle those payments by itself.

## Diagnosing the Business

Imagine a lender asks for one page explaining why Harbour needs money when February was so profitable. You could send a list of ratios. A more useful answer connects the price of a pump, the amount tied up in customers' hands, and the dates the bank must meet payments. Start each calculation with a question. Write down what belongs above and below the division sign, the period, and the source of each amount. A familiar name such as "return on capital" can conceal a different calculation in the lender's agreement.

### Margins and Returns

For every £100 of sales, how much remains after deducting the cost of the pumps delivered? In January £8,000 remained from £24,000 sales. Divide £8,000 by £24,000 to get one third. Multiplying by 100 expresses the fraction as a percentage, about 33.3%. In February £14,400 remained from £38,400, or 37.5%.

The second month left about £4.17 more per £100 of sales. We call that an improvement of about 4.17 **percentage points**. Relative to the original one third, the improvement was 12.5%. A percentage change and a change in percentage points answer different questions.

You can recover the same margins from a single pump. January's price of £300 less its £200 cost leaves £100, one third of the price. February's £320 less £200 leaves £120.

A buyer might describe the latter as a **mark-up** of 60%, dividing £120 by cost of £200. Apply a 37.5% mark-up to £200 and you would quote only £275. Ask whether the proportion is of cost or of the selling price before turning a target margin into a quotation.

Putting every line over sales gives a **common-size income statement**. It lets you see whether expenses rose as quickly as sales. These percentages use the same classification in both months, with shortage below gross profit.

| Share of each month's sales | January | February |
|---|---:|---:|
| Sales | 100.00% | 100.00% |
| Cost of pumps sold | 66.67% | 62.50% |
| Gross profit | 33.33% | 37.50% |
| Shortage | 0.00% | 1.04% |
| Other operating expenses | 20.83% | 15.63% |
| Operating profit | 12.50% | 20.83% |
| Interest | 0.42% | 0.26% |
| Profit before tax | 12.08% | 20.57% |

Why did operating margin increase by more than gross margin? Other operating expenses rose from £5,000 to £6,000. Sales rose 60%, from £24,000 to £38,400, while those expenses rose 20%.

For example, each month used £2,000 of storage. Over 80 units sold that represents £25 per pump. Over 120 it represents £16.67. There was no reduction in the storage bill. Whether Harbour can repeat this gain depends on whether the same warehouse space can handle another increase in volume.

Move the £400 shortage into cost of sales for a comparison with another distributor whose policy puts stock losses there. February gross profit becomes £14,000 and the margin becomes 36.46%. Operating profit remains £8,000. If the other company earns a 37% gross margin, the apparent ranking has just reversed. Check expense classification before concluding that one purchasing team secures better terms.

A business can earn handsome margins and require an enormous amount of capital to earn them. To measure that second feature, define **capital employed** here as owners' equity plus interest-bearing loan principal, including cash in the resources financed and treating accrued interest as a current liability.

At 31 January that gives £42,900 + £20,000 = £62,900. At 28 February it gives £50,800 + £20,000 = £70,800. Both amounts also equal assets less current liabilities. February's simple average is £66,850.

Why average? February profit covers a whole month. The balance sheet captures a single moment. The midpoint of the two balances is an approximation to the amount in use during that month. It performs poorly if a large investment or withdrawal occurs very near one end. Daily or weekly balances would improve the estimate. Averaging a start-up's zero opening balance with its January close would give especially misleading results when most of the finance arrived on the first day.

With the February average, sales of £38,400 amount to 0.574 times capital employed. This is **capital turnover** for the month. Combine it with operating margin. For each pound employed Harbour generated about 57.4p of sales, and each pound of sales left about 20.8p of operating profit. Together those fractions yield about 12.0p of operating profit for each pound employed.

Check directly by dividing £8,000 by £66,850, giving a monthly **return on capital employed** of 11.97%. In the two-stage calculation the sales figure cancels. Splitting the return shows where to look for an explanation.

Suppose the same £8,000 required another £20,000 tied up throughout the month in customers' debts, financed by extra share capital. The margin stays at 20.83%, yet £8,000 divided by £86,850 is only 9.21%. A proposal to attract customers with longer terms therefore deserves a return calculation alongside the margin forecast. The capital has another possible use.

For the owners, subtract interest first. With tax absent from the case, £7,900 divided by average equity of £46,850 gives a monthly **return on equity** of 16.86%. Borrowing lets the owners finance less of the business themselves. Here the operating return earned on total capital exceeds the loan cost.

To see the reverse, suppose operating profit shrinks to £50 with the same £100 interest due. A positive operating result would leave a £50 loss for the owners. Compare like periods and definitions. Multiplying an exceptional second month by twelve would assume a pace of trading and collection we have no evidence Harbour can sustain.

### Working Capital and Liquidity

Harbour's **working capital**, defined here as current assets less current liabilities, rose from £51,100 to £59,200. The bank fell £16,800. How can the business have more short-term resources left over and less money?

Take the balance sheet apart in thousands of pounds. Treat all bank funds as available, include the loan principal only among longer-term obligations, and keep the interest due in current liabilities.

| Amount in £000 | 31 January | 28 February |
|---|---:|---:|
| Bank | 40.0 | 23.2 |
| Receivables after allowance | 15.8 | 41.2 |
| Stock and prepaid service | 12.0 | 9.6 |
| Current assets | 67.8 | 74.0 |
| Suppliers, utilities, and interest due | 16.7 | 14.8 |
| Working capital | 51.1 | 59.2 |

Try three ways of measuring the cover for current liabilities. Keep the denominator fixed in each month and change what you count as available.

- The **current ratio** includes all current assets. It rises from 67.8 divided by 16.7, or 4.06, to 74 divided by 14.8, or 5.00.
- The **quick ratio** here includes only the bank and net trade receivables. It too rises, from 55.8 divided by 16.7, or 3.34, to 64.4 divided by 14.8, or 4.35.
- The **bank balance alone** divided by current liabilities falls from 2.40 to 1.57.

Why does the direction change? Both of the first two ratios count the largest unpaid invoice, due on 26 March, against a supplier payment due on 2 March. The third leaves that invoice out. All three omit the next payroll for work yet to be done.

To find the use of cash within trading, set aside the bank and the financing balances. Stock plus net customer debts less supplier debts rose from £7,800 to £34,800. The £27,000 increase absorbed cash relative to operating profit. Using up £2,000 of prepaid storage and owing another £100 for utilities reduced that absorption to £24,900 across the operating balances.

Add £200 non-cash depreciation to £8,000 operating profit and deduct £24,900. You recover the £16,700 operating outflow. A report that calls both the £8,100 increase in total working capital and the £24,900 increase in these operating balances "the change in working capital" needs a definition beside each figure.

Now put a time scale on the trade balances. Suppose a shop sells £1,000 on credit each day at a steady pace and every buyer pays exactly ten days later. It will normally carry about ten days' sales, £10,000, in customer debts. Reverse that relationship to get a rough estimate of **collection days**. Divide a representative customer balance by average credit sales per day. The result is a number of days' worth of business tied up, sensitive to how steady the flow is.

For February take the simple average of opening and closing gross customer balances, £16,000 and £42,000, giving £29,000. Use gross amounts to follow invoicing and settlement before estimated losses. Credit sales of £32,000 over 28 days give about £1,143 per day. The result is 25.4 days.

Including £6,400 of till sales in the denominator would give 21.1 days. Cash buyers never entered the credit ledger. Attracting more of them could make that second calculation look better without collecting a penny from the late payer.

Apply the same reasoning to goods and suppliers. Use cost for both sides of the stock comparison. Use credit purchases for the supplier calculation because the supplier funds purchases, including units still unsold. These February averages are in pounds and the flow column covers 28 days.

| Time measure | Average balance | Matching flow | Days |
|---|---:|---:|---:|
| Collection | £29,000 | £32,000 credit sales | 25.4 |
| Stock held | £7,800 | £24,000 cost sold | 9.1 |
| Supplier credit | £15,000 | £24,000 credit purchases | 17.5 |

For stock, £7,800 is the average of £8,000 and £7,600. Divide by £24,000 and multiply by 28. For suppliers repeat with the midpoint of £16,000 and £14,000. Purchases happen to equal cost of units sold here.

If Harbour bought another 50 pumps on credit before the close, purchases would rise £10,000 with no change in cost of sales. Recalculate both the average supplier balance and the purchase flow. The resulting £20,000 average divided by £34,000 and multiplied by 28 gives 16.5 days. Using unchanged cost of sales would give 23.3 days and suggest the opposite movement.

Add 9.1 days in stock to 25.4 days waiting for customers and deduct 17.5 days financed by suppliers. The resulting **cash conversion cycle** is about 17 days. In a stable operation the cycle gives a first indication of how long the business must finance the gap between paying suppliers and collecting from customers. Longer customer terms extend it. Longer supplier terms can shorten it, provided the supplier agrees. Quietly paying late can cost access to stock.

Try to find an actual 25-day collection in Harbour's records.

All February credit sales occurred in one delivery on 24 February. F24 has had only four days outstanding at month end. J17 is fourteen days past its due date even though the approximate collection measure sits below 30 days. The midpoint ignores both dates. Neither the 17-day cycle nor the 25.4-day collection estimate predicts when the next transfer will clear.

With access to the ledger, list the outstanding parts of each invoice by due date, match subsequent bank receipts, and keep unpaid amounts in view. Computing an average from paid invoices alone silently removes the slowest open debts.

For a public company without invoice access, seek the ageing note, the allowance movement, payment terms, changes in business mix, and a longer series of observations. If credit sales or credit purchases are unavailable, label any substitute and explain its bias. A ratio to one decimal place cannot compensate for a missing denominator.

### Debt, Earnings Quality, and Warning Signs

**Liquidity** asks whether payments can be made when due. **Solvency** asks about the business's ability to sustain its obligations more broadly. Harbour's owners have £50,800 recorded equity and the loan principal is £20,000. On a loan-to-equity basis borrowing is 39.4% of equity. Define gearing instead as borrowing divided by borrowing plus equity and it becomes 28.2%. Both figures describe the same financing. Neither incorporates the precise dates on which Harbour can turn stock and debtors into cash.

Subtract the £23,200 bank balance from the loan and this narrow definition of **net debt** gives minus £3,200, often described as net cash of £3,200. The lender still expects £20,000 in December 2028. The supplier still expects £14,000 in March. Check whether a published net debt measure includes lease liabilities, excludes restricted cash, or counts short-term investments. A subsidiary's bank balance may also be unavailable to the parent that owes the loan.

Divide £8,000 operating profit by £100 interest expense and **interest cover** is 80 times for February. Even January gave 30 times. A loan agreement may test an altogether different figure. A **covenant** is a promise in that agreement, often with a defined calculation, date, and consequence for breach. Never infer compliance from a ratio sharing its name.

Try an invented covenant requiring unrestricted bank funds of at least £6,000 at the end of each business day from 1 March. The corrected February close shows £17,200 above the threshold. On 2 March Harbour pays £14,800. It has £8,400 left. On 4 March it pays £2,500 wages, leaving £5,900.

Under these invented terms the business would fall £100 short before taking any new order. Management would need to address that constraint immediately. Remove the invented covenant before deciding the actual case. There is no such minimum stipulated there.

For reported debt, a breach can also affect classification. Under pre-transition IAS 1, paragraphs 69–76ZA, examine the right at the reporting date to defer settlement for at least twelve months. A condition the borrower must satisfy on or before that date can affect the right even if the lender tests it later. A condition required only afterwards can instead trigger disclosure of the risk of early repayment. Check the exact agreement, waiver date, and applicable edition. A refinancing conversation alone gives little evidence of a right.

Does negative operating cash mean Harbour's profit is unreliable? A genuine sale near month end can create a large, fully collectible debt without immediate cash. Recording a sale before control passes can produce much the same pattern. The second case overstates revenue. To judge the **quality of earnings**, ask how well the reported result reflects activity that really occurred, can be collected, and can recur.

A disputed invoice presents a further choice. Suppose the customer accepted the pumps and owes the agreed price, but its finances have deteriorated. An extra £500 of expected credit loss would increase expense and the allowance by £500. Net receivables and profit would fall by £500. Revenue and the contractual debt would stay unchanged. Understating that allowance would therefore inflate profit without changing revenue.

Now suppose instead that the sales team promised a £500 price concession on those pumps and the customer was entitled to it at delivery. On these facts Harbour earned £500 less in the first place. Reduce revenue and the gross receivable by £500, then assess collection risk on the revised amount.

Check the correspondence and agreed terms before deciding whether the problem is the price earned or the ability to collect it. See [IFRS 15, paragraphs 47–59](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-15-revenue-from-contracts-with-customers/) and [IFRS 9, section 5.5](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-9-financial-instruments/).

Test F24 first. Match the signed delivery, customer acceptance terms, absence of a side agreement allowing return, and any March credit notes. A **credit note** is a document adjusting an earlier invoice, for example after an agreed return or price concession. Check the underlying agreement rather than assuming it is a bad debt.

If the customer confirms delivery on 24 February and pays £32,000 on 26 March, the February cash shortfall has a substantial timing explanation. A suspicion based simply on February's unpaid balance would have been a false alarm.

If delivery actually occurred on 2 March and title and control passed then, unwind February revenue of £32,000 and restore the £20,000 cost of 100 pumps to inventory, subject to ownership and count reconciliation. The gross profit difference is £12,000 before reconsidering the allowance. Subtract £12,000 from the reported £7,900 and February shows a £4,100 loss before any change in the allowance.

A correction of that size must also explain where the pumps were on 28 February. Goods in transit under Harbour's control could be absent from the warehouse yet still belong to Harbour. Ask for the carrier's log and trace the serial numbers. If they were on the warehouse floor, the original count is now suspect as well. Following the proposed correction back into the physical records gives you a way to challenge your own explanation.

The immediate credit decision concerns J17. Confirm the £10,000 still owed, resolve any dispute, obtain a payment date, and check cleared funds before relying on them. Keep F24 on its own timetable. The evidence supports a concentrated exposure and a cash timing risk. No evidence so far establishes deliberate manipulation or a final loss of £10,000. That distinction determines how much money we can commit next.

## Management Accounts and the Next Order

Two customers want Harbour's only available delivery shift. The finance manager has to give an answer on 5 March. The sales manager favours the bigger order, the dispatcher points to the price per hour, and the credit manager wants to see the bank first. Each has a defensible calculation. You need to decide which calculation bears on which part of the decision.

**Management accounts** bring financial records together with forecasts and operating information for decisions inside the business. The same £7,900 February profit can start a review of performance against plan, a pricing decision, or a request for temporary finance. Changing the question changes which costs belong in the calculation. Keep a reconciliation to the books so that a decision about March cannot quietly rewrite February.

### Contribution, Break-Even, and Cost Allocation {#which-costs-change}

Start with an extra pump at February's £320 selling price. Harbour buys it for £200, leaving £120 gross profit. Suppose power costs £100 a month plus £5 for each pump sold over the range of activity under consideration. Selling one more pump uses £5 more power. That leaves **contribution** of £115 towards the costs unchanged by that extra sale and, once those are covered, towards profit.

Test the description of power against the ledger. At 120 units the model predicts £100 plus £600, exactly February's £700. At 80 units it predicts £500. January's bill was £600. One successful prediction cannot establish a general cost law. Ask about the tariff, operating hours, heating load, and start-up use. For the February plan and the March offers use the stipulated model within its stated range. A long-term quotation deserves better evidence.

A **variable cost** changes with activity under the model. A **fixed cost** stays unchanged over the stated range and time. The power bill combines both. Storage has already been paid for the three months. Using one more free shelf in March adds no payment. Exceeding the warehouse's capacity might require hiring an entire second unit. The expense would rise in a step. Calling it fixed without specifying capacity and period would invite a bad quotation.

There is a second distinction. A **direct cost** can be traced economically to the thing being costed, such as a delivery. A carrier's single £400 quotation for a particular order is direct to that order even if it stays at £400 whether the lorry carries 35 or 40 pumps. A depot power bill can vary with activity and still be indirect to individual customers if nobody meters their usage. Tracing and behaviour answer different questions.

Try a monthly planning calculation. Hold wages at £2,400, storage at £2,000, depreciation at £200, the power base at £100, interest at £100, and the planned credit loss at £200. Assume no shortage. That gives £5,000 to cover for zero profit before tax. Holding the loss estimate constant is a planning assumption over a limited range. Customer quality and the size of the unpaid book can change it.

At £320 per pump, 43 pumps contribute £4,945, leaving a £55 loss. At 44 the contribution is £5,060 and profit is £60. Dividing £5,000 by £115 gives about 43.48. Round up because Harbour sells whole pumps. This **break-even** calculation identifies the first whole quantity that covers the specified costs. It says nothing about whether the customers have paid.

At the budget price of £310, repeat with £105 contribution. Now 48 pumps are needed. The £10 reduction in price has moved the threshold by four pumps even before considering whether lower prices win more business.

Suppose a customer asks for a price at which Harbour can earn £1,300 before tax on a month of 60 identical sales and no other work.

Add the target to £5,000. Spread £6,300 over 60 pumps, requiring £105 contribution each. Add £205 of variable costs to recover a price of £310. If only 50 sell at that price, profit falls to £250. Ask whether the order is firm before committing to the facilities needed to fulfil it.

For longer-term decisions the manager also wants to know whether the customer supports a reasonable share of the delivery operation. Assume an independent sample week with two routes, ten stops, 200 miles, and £1,000 common delivery costs. The town route serves eight stops over 40 miles. The rural route serves two over 160 miles. Each stop serves one order. How much cost would you charge to each order?

**Allocation** assigns a shared cost using a chosen measure of activity, often called a cost driver. First assume each stop takes equal handling work and assign £100 per stop. Then assume distance drives all the cost and assign £5 per mile. Check that each method assigns exactly £1,000.

| Cost assigned | Town | Rural |
|---|---:|---:|
| By stops, whole route | £800 | £200 |
| By stops, per order | £100 | £100 |
| By distance, whole route | £200 | £800 |
| By distance, per order | £25 | £400 |

A rural order contributing £250 before common delivery costs looks £150 profitable on one basis and £150 loss-making on the other. The driver changed. No lorry moved.

If £600 relates to handling and £400 to distance, assign £60 per stop and £2 per mile. The two rural stops use £120 of handling and the 160 miles use £320. Divide the resulting £440 by the two orders to get £220 each. Its £30 reported surplus is a better description only if the split reflects how Harbour consumes resources. Verify handling time and vehicle records.

Should Harbour drop a rural order charged £400? Ask which costs would disappear. If the vehicle still travels the route for the other customer and dropping this stop saves only £35, losing £250 contribution to save £35 makes the business £215 worse off. The remaining allocation moves to other orders.

If dropping the whole route at contract renewal releases a vehicle and a shift, repeat the comparison over that longer horizon. A persistent shortfall against a plausible share of full cost matters when deciding which capacity to retain.

The same issue appears in **absorption costing**, which includes a share of production overhead in the cost of output. Imagine a small manufacturer with £6,000 fixed factory overhead for normal capacity of 300 units and £150 direct and variable production cost per unit. The normal fixed charge is £20 a unit. With unusually low output of 200 units, each carries £170, and £2,000 fixed overhead remains for immediate expense.

Loading £30 on each unit merely because the factory was idle would put idle capacity into closing inventory. If 50 units remain unsold, that choice alone would raise stock by £500. [IAS 2, paragraphs 12–16](https://www.ifrs.org/issued-standards/list-of-standards/ias-2-inventories/) uses normal capacity for this allocation and reduces the per-unit allocation in abnormally high production.

Harbour buys finished pumps. Its delivery routes serve customers. Allocating delivery cost for a management review gives no authority to add it to unsold pumps in the financial accounts.

### From Budget to Actual Results

Harbour expected February profit before tax of £5,500 and earned £7,900. The manager credits careful control of expenses. What would the team have spent if it had met its cost targets at the actual volume?

A **budget** records the original plan. A **flexible budget** asks what the same assumptions would have predicted for the amount of business actually done. Keep the approved plan intact so that the effect of winning more work remains visible.

The original plan was 100 pumps at £310 with a £200 unit cost. At £105 contribution each that is £10,500, less £5,000 of costs held constant, leaving £5,500.

Harbour actually sold 120 pumps. First change only that number. The extra 20 bring £6,200 of sales at the planned price, consume £4,000 of pumps, and require £100 more power. Profit should rise by £2,100 to £7,600 on volume alone.

Build the middle column yourself before looking at the last one. Every line is in pounds. Expenses appear as positive amounts to deduct. The credit loss remains the planned £200 until the actual debtor evidence enters the comparison.

| February amount | Plan, 100 | Plan, 120 | Actual, 120 |
|---|---:|---:|---:|
| Sales | 31,000 | 37,200 | 38,400 |
| Cost of pumps sold | 20,000 | 24,000 | 24,000 |
| Gross profit | 11,000 | 13,200 | 14,400 |
| Wages | 2,400 | 2,400 | 2,500 |
| Storage | 2,000 | 2,000 | 2,000 |
| Utilities | 600 | 700 | 700 |
| Depreciation | 200 | 200 | 200 |
| Credit loss | 200 | 200 | 600 |
| Shortage | 0 | 0 | 400 |
| Interest | 100 | 100 | 100 |
| Expenses below gross profit | 5,500 | 5,600 | 6,500 |
| Profit before tax | 5,500 | 7,600 | 7,900 |

A **variance** measures a difference from the chosen comparison. Call a variance favourable if it raises profit and adverse if it lowers profit. A £100 increase in a cost and a £100 increase in revenue then carry opposite signs. Keep that convention when adding the effects.

At the actual 120 units the sales team obtained £10 more per pump than planned, adding £1,200. Buying cost per pump matched plan. Utilities exceeded the original budget by £100 but exactly matched the amount expected at 120 units. Deducting that £100 again as waste would count the extra activity twice.

Wages exceeded the flexible budget by £100, credit loss expense by £400, and the shortage by £400. Together the adverse differences total £900. The net improvement at the same volume was only £300.

Start again at £5,500. Add £2,100 for volume and £1,200 for price. Deduct £900 for the other changes. The result is the book profit of £7,900. Of the £2,400 improvement, £2,100 came from selling more at budgeted economics. Higher prices more than covered adverse expenses. The bridge gives little support to a claim of general expense savings.

![Waterfall from a £5,500 original budget through the volume, price and cost differences to £7,900 actual profit.](figures/harbour-budget-bridge.svg)

Follow the first rise from £5,500 to £7,600 on the chart. That takes you from the first budget column to the second. Everything to the right explains the much smaller move from £7,600 to £7,900 at the same volume.

Notice the order in which we made the substitutions. We valued the extra 20 units at the old price and applied the price difference to all 120. Applying £10 to only the original 100 units would lose £200 unless the volume calculation used the new price on the extra 20. Both orders can reconcile the total. Label the convention so two teams do not each claim the £200 interaction.

A **standard cost** is the cost expected for a specified amount of work at an agreed rate and usage. A further split can separate paying more for each input from using more inputs.

Suppose in a separate week 100 deliveries should require 50 paid hours at £16. Actual time sheets show 55 hours at £17, a total of £935 against £800.

At the old rate the five extra hours cost £80. Applying the £1 rate increase to all 55 actual hours adds £55. Together they explain £135. If a trainee took longer while the depot covered for an absent driver, a rate or efficiency label alone assigns no blame.

Return to Harbour's £100 excess wages. Request hours, rates, overtime authorisation, and shift coverage before attributing it. Ask whether a changed customer mix altered credit risk, whether the overdue debtor disputed delivery, and whether the shortage relates to dispatch or handling. A favourable price difference could be connected to an adverse loss estimate if high-risk customers accepted higher prices in exchange for credit. Test that link customer by customer. The totals alone cannot establish it.

### Cash and Capacity for the Next Order {#cash-capacity-and-investment}

Now decide what to promise on 5 March. Ignore the hypothetical covenant and specialist variations. The corrected bank at 28 February is £23,200. On 2 March pay suppliers £14,000 and the outstanding £700 utilities and £100 interest. That leaves £8,400. On 4 March pay committed payroll of £2,500. Harbour has £5,900 to spend.

There is no credit facility. Assume no other cash flows through 17 March except the specified orders and any J17 receipt. F24 falls due on 26 March.

Before comparing prices, check what the two orders would require.

- **Stock.** All 38 pumps on the shelf are reserved for earlier commitments. Neither prospective customer accepts partial supply. Harbour must buy every extra pump for cash on 6 March.
- **Capacity.** One eight-hour crew shift is available for delivery on 9 March. Harbour cannot sell any spare hours.
- **Settlement.** Both customers agree to pay on 16 March. Pay the additional power and freight on 17 March. Assume full collection on time unless we change that assumption.

Existing payroll, warehouse service, and base utility charges are committed whichever order Harbour accepts.

Work out what accepting each offer changes compared with declining both. A **relevant cost** here is a future cost that differs between feasible alternatives. Past warehouse payments are sunk, meaning irrecoverable for this decision. The committed shift still has value if accepting one customer displaces another.

| Order details | A | B |
|---|---:|---:|
| Pumps | 40 | 20 |
| Selling price each | £320 | £390 |
| Hours | 8 | 5 |
| Customer proceeds | £12,800 | £7,800 |
| New stock at £200 each | £8,000 | £4,000 |
| Extra power at £5 each | £200 | £100 |
| Freight | £400 | £100 |
| Contribution from the order | £4,200 | £3,600 |
| Contribution per hour | £525 | £720 |

A earns £4,200 after all the specified extra costs. B earns £3,600. If the shift could be filled with divisible work at the same rates, £720 per scarce hour looks attractive. But accepting B leaves three hours and no customer for them. The dispatcher cannot put three eighths of A into the gap. If both orders are affordable, taking B sacrifices £600.

The **opportunity cost** of using the whole shift for A is the £3,600 from the best feasible alternative, B. Comparing £4,200 with that forgone amount gives the same £600 advantage. Deducting the forgone contribution again from the difference would double count it.

Affordability needs a second calculation. Assume J17 remains unpaid. Carry forward each balance in pounds after the event named in that row. A negative figure shows how much funding the proposal would require. The bank will not provide that funding.

| Date and event | Decline both | Take A | Take B |
|---|---:|---:|---:|
| 5 March, available | 5,900 | 5,900 | 5,900 |
| 6 March, buy stock | 5,900 | −2,100 | 1,900 |
| 9 March, deliver | 5,900 | −2,100 | 1,900 |
| 16 March, customer pays | 5,900 | 10,700 | 9,700 |
| 17 March, power and freight | 5,900 | 10,100 | 9,500 |

A fails on 6 March. The later figures in that column are projections conditional on getting past the shortfall. No amount of profit on 9 March enables a payment three days earlier. B fits within available cash and improves the final balance by £3,600. Choose **B with no further collection on J17** under these assumptions.

Reconcile the final improvement to contribution. Every extra cash flow has settled by 17 March here. A credit customer paying later would break that equality at the cut-off.

What would change your answer?

If the full £10,000 J17 clears before committing on 5 March, add it to each balance. A now leaves £7,900 immediately after purchase. On 17 March it leaves £20,100 against £19,500 for B. Choose **A after timely collection**, provided the other assumptions hold. The collection increases the funds available to both choices. It creates none of A's £600 advantage.

A partial collection can be enough. With £2,100 cleared before acceptance, £5,900 plus £2,100 pays exactly £8,000 on 6 March. That leaves no margin for an unexpected payment. The planned receipt on 16 March must reach the bank before the £600 of power and freight falls due on 17 March. If the customer might pay after 17 March, add the £600 to the £2,100 purchase shortfall. Now Harbour needs £2,700 to clear on J17 before committing if it wants to withstand that delay.

Change only the carrier quote for A from £400 to £1,200 after J17 clears. The extra £800 cuts A's contribution to £3,400. B wins by £200.

To find the switching price for freight, take A's £12,800 proceeds, deduct £8,000 stock and £200 power, then reserve £3,600 to match B. That leaves £1,000 for freight. At exactly £1,000 the contributions tie at £3,600.

With the full J17 collection, both options are feasible and each leaves £19,500 on 17 March. The full decision programs return both A and B at this point. Contribution and the stipulated funding and capacity limits leave the choice open. B needs less stock funding and fewer crew hours, so choose it if preserving those resources matters to Harbour. You can now give the buyer a negotiation limit with a reason for it.

Stress timing separately. With J17 still unpaid, B's customer misses 16 March. The £1,900 left after buying stock must cover £200 on 17 March, leaving £1,700. This case survives to that date. Check the next payroll, supplier dates, and actual receipt before extending the conclusion.

If A's customer paid late after timely J17 collection, £7,900 less £600 would leave £7,300 on 17 March. Mixing an assumed receipt from one case with the cost of another produces an imaginary cushion.

The dates also help expose a bookkeeping error. If the duplicate £6,000 bank receipt had survived review, Harbour would start the decision with £11,900 instead of £5,900. A would appear to leave £3,900 after purchase. The bank would still refuse a payment exceeding available funds by £2,100. An independently reconciled bank balance has changed a commercial decision.

![Offer A contributes £4,200 and offer B £3,600, but A initially falls £2,100 short of the cash needed for stock. The dated cash paths show how collection changes the decision.](figures/harbour-order-cash.svg)

Use the contribution panel to see why the sales manager prefers A. Then follow the bank balance through 6 March, before either customer pays. The dated calendar gives the amounts at each step.

**Optional calculation.** The following programs apply the 6 March funding and crew-capacity tests to the source records. With J17 unpaid, A lacks purchase funds and B passes. If you're working by hand, continue with [the proposed machine investment](#investing-in-a-handling-machine).

Use the CSV files and the ledger and bridge modules. From the primer directory, run `Rscript examples/listing_decision.R` for R. For Python, run `python examples/listing_decision.py`. The full `decision` scripts also check later payments and the option of declining both orders.

The same records, closes, and statements give the February bank balance. Add the signed commitments through 6 March before testing either purchase. The contribution calculation measures the gain from the order. The cash and crew tests decide whether Harbour can take it. Even a positive contribution cannot fund the purchase before the customer pays.

\Needspace{8\baselineskip}

**R:**

```r
source("examples/bridge.R")

records <- inputs()
closes <- close_case(records)
comparison <- statements(closes)
summary <- comparison$summary

february <- summary |> filter(month == "2026-02")
stopifnot(nrow(february) == 1)
cash <- february$cash
commitments <- read_table("march_commitments", "date") |>
  filter(date <= as.Date("2026-03-06"))
available <- cash + sum(commitments$amount)

# Contribution measures the gain. Cash and crew determine feasibility.
# Later receipts and outlays belong to the full dated cash calendar.
offers <- read_table("offers") |>
  mutate(
    purchase = units * unit_cost,
    contribution = units * (price - unit_cost - unit_power) - freight,
    cash_after_purchase = available - purchase,
    passes_screen = cash_after_purchase >= 0 & crew_hours <= 8
  )
screened <- offers |> filter(passes_screen)

cat("6 March purchase funding and capacity screen, J17 unpaid (£, hours)\n")
offers |>
  select(offer, contribution, cash_after_purchase, crew_hours, passes_screen) |>
  print()
cat("Check subsequent dated payments and the decline option before choosing.\n")

# Check the original fixture after reporting the result.
stopifnot(identical(screened$offer, "B"))
```

**Python:**

```python
from bridge import statements
from ledger import close_case, inputs, read

records = inputs()
closes = close_case(records)
summary, bridge = statements(closes)

cash = summary.loc["2026-02", "cash"]
commitments = read("march_commitments", ["date"])
due = commitments.loc[commitments["date"] <= "2026-03-06"]
available = cash + due["amount"].sum()

# Contribution measures the gain. Cash and crew determine feasibility.
# Later receipts and outlays belong to the full dated cash calendar.
offers = read("offers")
offers = offers.assign(
    purchase=lambda offer: offer["units"] * offer["unit_cost"],
    contribution=lambda offer: (
        offer["units"] * (offer["price"] - offer["unit_cost"] - offer["unit_power"])
        - offer["freight"]
    ),
    cash_after_purchase=lambda offer: available - offer["purchase"],
    passes_screen=lambda offer: (
        (offer["cash_after_purchase"] >= 0) & (offer["crew_hours"] <= 8)
    ),
)
screened = offers.loc[offers["passes_screen"]]

print("6 March purchase funding and capacity screen, J17 unpaid (£, hours)")
print(offers[["offer", "contribution", "cash_after_purchase", "crew_hours",
              "passes_screen"]].to_string(index=False))
print("Check subsequent dated payments and the decline option before choosing.")

# Check the original fixture after reporting the result.
assert screened["offer"].tolist() == ["B"]
```


### Investing in a Handling Machine

For either order, Harbour expects to collect the proceeds within days. What changes if the cash takes years to come back? Suppose after this decision Harbour considers a separate £6,000 handling machine. Compare buying today with continuing the existing process. Assume incremental cash savings net of maintenance of £3,600 at the end of each of the next two years, no residual value, no tax, and a required annual return of 10% reflecting the assumed risk and alternative use of funds.

Use cash saved by avoiding payments. Do not count an allocated wage saving if the same staff stay on the payroll at the same cost.

Over two years Harbour expects £7,200 back. Does that beat the alternative use of £6,000?

Discount the first £3,600 by dividing by 1.10 to get £3,272.73 today. Discount the second twice to get £2,975.21. Their combined £6,247.93, calculated before rounding, exceeds the price by £247.93. This excess is the **net present value** under the assumptions. Depreciation would spread the purchase through accounting profit. Deducting depreciation as well as £6,000 here would count the purchase twice.

Suppose commissioning delays only the first saving until the end of year two, when both savings arrive together. £7,200 divided by 1.10 twice gives £5,950.41. Net present value becomes minus £49.59. The same total saving now fails the required return.

To challenge a positive estimate, ask who guarantees the installation date, what happens to maintenance costs, and whether cash released at the end of the project was omitted. A different risk or a different alternative use for funds can justify a different rate.

Even the positive case needs £6,000 today. At the £5,900 balance before the orders it could not be funded unaided. Put the investment in its own dated cash forecast alongside commitments, then consider delay or confirmed finance and re-evaluate the terms. A project can be worth doing on the stated return test and still be impossible to start on the proposed date.

### Acting on the Management Accounts {#who-can-act}

A useful management pack gives the person able to change an outcome the evidence and deadline to do so. Start with the reconciliation to February's £7,900 profit, the £16,700 operating outflow, and the dated forecast. Then put a question beside each exception. A number without a decision can absorb a surprising amount of meeting time.

For Harbour, a one-page action table could use the following lines. Each owner must bring evidence back to the next review.

| Observation | Owner and action | Check |
|---|---|---|
| J17 overdue by £10,000 | Credit manager to resolve any dispute before 5 March | Bank confirmation and remaining debt |
| A needs another £2,100 | Finance manager to test cleared funds before acceptance | Forecast minimum after purchase |
| A's freight could reverse the choice | Buyer to secure a firm quote | Compare with £1,000 switching price |
| Two pumps missing | Warehouse lead to reconcile serial numbers | Independent recount and dispatch records |
| Price gain of £1,200 | Sales lead to review terms and delivery quality | Signed deliveries, returns, and subsequent receipts |

Measure delivery reliability as well. If 19 of 20 orders due this week arrived complete by the promised date, the result is 95%. Count the orders due, including failed dispatches. Using only the 19 dispatched orders as the denominator would report 100% and conceal the missed commitment. Freeze the original promised dates and record agreed changes separately. Otherwise moving the due date after a delay can improve the measure without improving service.

Now give the sales team a bonus based on invoiced margin alone. An employee could issue a £3,200 invoice on 28 February for ten £200 pumps due to leave on 2 March. If both the sale and the cost were posted early, the dashboard would claim an extra £1,200 margin. If only the invoice were posted, the distortion would be even larger. Neither case establishes a February delivery.

Trace invoice to signed delivery and dispatch back to invoice around the cut-off. Have someone outside sales approve exceptions. Compare subsequent returns and overdue balances for the same orders.

A delivery measure can also be manipulated by refusing difficult customers. A collection target can encourage rejecting profitable credit sales. Review changes in the population alongside the headline rate. Hold the warehouse lead accountable for controls they can operate, and investigate commercial terms with whoever approved them. Reviewing a variance and assigning responsibility are separate decisions.

For 5 March the decision note can now be short.

> At the quoted £400 freight and stated settlement dates, choose A if at least £2,100 of J17 has cleared before acceptance on 5 March. Otherwise choose B. At £1,000 freight the contributions tie if both offers are feasible. Above £1,000 choose B. Finance must confirm funds, retest any change in payment dates before acceptance, and check commitments after 17 March.

The conditions tell the next decision-maker when the recommendation expires.

Keep the £2,100 shortfall beside you for the [February approval decision](#which-february-results-must-change). You'll get a fresh bank record for J17 and have to decide whether it changes the recommendation. That exercise supplies the figures for two other businesses as well.

To see how those businesses built their accounts, follow [Beacon's hosted software](#when-customers-pay-before-delivery), [Quay's insurance cover](#selling-insurance-cover), or both before you review the three companies together. Both collect money before they finish earning it. What takes the place of Harbour's signed delivery when the customer buys access or protection?

## Selling Hosted Software in Advance {#when-customers-pay-before-delivery}

Beacon Software's customer pays £1,200 on 1 January for twelve months of hosted software. At the end of February the bank can confirm the whole receipt, the sales team can point to a signed annual contract, and the customer still expects ten months of access. Which amount belongs in the income statement? Try answering by asking what the customer could still demand if Beacon shut the service down tomorrow.

### A Year of Hosted Software

Beacon supplies **software as a service** (SaaS). The application runs under Beacon's control. The customer uses it remotely while Beacon keeps it available. There is no separate licence to take away, no distinct set-up work, no right to a refund, and no obligation on either party to renew. The agreed price is fixed.

Assume an enforceable contract with commercial substance, identifiable rights and payment terms, and probable collection. Ignore tax and financing effects. Beacon starts with £5,000 cash from its owners and pays £30 each month for hosting capacity.

A useful way to investigate a revenue number is to reconstruct the decisions in [IFRS 15, paragraphs 9–38, 47–65, and 73–86](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-15-revenue-from-contracts-with-customers/). Begin with the agreement and ask which promises the customer can hold the supplier to. Identify distinct goods or services, determine the consideration expected in return, allocate that price among the promises, and recognise revenue as the customer obtains control. The work lies in deciding what has actually been promised and how the customer receives it.

For Harbour, a buyer could take a pump on delivery and use it without Harbour. For Beacon, the buyer gains nothing from an access code if the application stops working the next morning. A substantially similar series of periods of access transfers in the same pattern and meets the conditions for one performance obligation here. The customer receives and consumes the benefits as Beacon stands ready to provide access.

The customer might take a holiday in July. If the application remained available under the agreement, that holiday would not cost Beacon a month's revenue.

Use twelve equal monthly service units because the example stipulates equal value and even transfer. With no other promise competing for the price, each unit earns £1,200 divided by 12, or £100. A service whose effort, stand-ready obligation, or output varies significantly would need a measure of progress faithful to that transfer. Counting calendar months is a conclusion about these facts.

On 1 January Beacon bills and collects the full fee immediately. Debit bank £1,200 and credit a **contract liability** £1,200. The credit represents what Beacon must still provide in exchange for consideration received. There is no unpaid invoice after collection.

At the end of January debit the liability £100 and credit service revenue £100. Debit hosting expense and credit bank £30. Repeat the two monthly entries in February. There is no second customer receipt.

The following schedule uses pounds. The first row is just after collection, before any service. Revenue and hosting cost accumulate from the start of the contract. The final rows assume service continues without interruption and there are no other transactions.

| Date | Revenue to date | Hosting to date | Service still owed | Bank |
|---|---:|---:|---:|---:|
| 1 January | 0 | 0 | 1,200 | 6,200 |
| 31 January | 100 | 30 | 1,100 | 6,170 |
| 28 February | 200 | 60 | 1,000 | 6,140 |
| 31 March | 300 | 90 | 900 | 6,110 |
| 30 June | 600 | 180 | 600 | 6,020 |
| 31 December | 1,200 | 360 | 0 | 5,840 |

Choose any row and add revenue to the remaining obligation. You recover the price. Subtract hosting costs from revenue and add the £5,000 owner contribution. You recover equity. At 28 February this gives £5,140, which together with £1,000 still owed explains £6,140 in the bank.

In February alone Beacon earned £100 and spent £30 on hosting. Its £70 monthly profit raised equity from £5,070 to £5,140, taking cumulative profit to £140. Meanwhile the bank fell £30. The £100 difference between February profit and the bank movement equals the reduction in the liability as another month of access passed.

**Optional calculation.** Both programs build the monthly cash receipt, service revenue, and closing liability schedule from `examples/service_contracts.csv`. Run `Rscript examples/listing_service.R` or `python examples/listing_service.py` from the primer directory. The February row should leave £1,000 of service owed, as the table above shows.

Try receiving the fee on 31 December 2025 instead, with access still available from 1 January 2026. Take the £5,000 opening cash and equity immediately before December's receipt, with no other opening balances. Hosting is committed from January, so December has no hosting or revenue.

At 31 December cash is £6,200 and the contract liability is £1,200. Use those balances at 1 January and release £100 as January service takes place. The receipt belongs to the previous reporting year, while the revenue remains in 2026.

Now vary the price. The programs accept amounts to the nearest penny, allocate them in integer pence, then report pounds.

- **£1,206.** Divide 120,600 pence by twelve. Each month earns 10,050 pence, or £100.50.
- **£1,206.01.** The division leaves one spare penny. Assign it to the earliest service month, giving £100.51 in January and £100.50 in each of the other eleven months. The twelve amounts sum to £1,206.01 and the December 2026 liability is exactly zero.

Try both changes together. Copy the `examples` directory and edit Beacon's row in the copy of `examples/service_contracts.csv`. Set `receipt_date` to `2025-12-31` and `amount` to `1206.01`. Leave the January start date alone. Run either listing from the copied directory's parent as before.

Look for thirteen rows, including the advance receipt. Subtract January's £100.51 and February's £100.50 from £1,206.01. The £1,005 left at the end of February pays for ten months at £100.50. Both listings check these amounts for the worked case, and the full `contracts` scripts exercise both changed fees and the earlier receipt date. The extra penny affects the monthly accounting release without changing the contractual pattern of equal service units.

If you're working by hand, return to the £1,200 contract and [check how much revenue Beacon recorded](#checking-the-revenue-entry-and-the-service-promises).

\Needspace{8\baselineskip}

**R:**

```r
library(dplyr)

contracts <- read.csv("examples/service_contracts.csv") |>
  mutate(across(c(receipt_date, start_date), as.Date))
beacon <- contracts |> filter(company == "Beacon")
stopifnot(nrow(beacon) == 1)
receipt_month <- as.Date(format(beacon$receipt_date, "%Y-%m-01"))
service_months <- seq.Date(beacon$start_date, by = "month",
                           length.out = beacon$months)
months <- seq.Date(min(receipt_month, min(service_months)),
                   max(service_months), by = "month")

# Split the price in pence; the earliest service months receive any spare pennies.
price <- round(beacon$amount * 100)
service <- tibble(
  month = service_months,
  revenue = price %/% beacon$months +
    (seq_along(service_months) <= price %% beacon$months)
)
schedule_pence <- tibble(month = months) |>
  left_join(service, by = "month", relationship = "one-to-one") |>
  mutate(
    cash_receipt = if_else(month == receipt_month, price, 0),
    revenue = coalesce(revenue, 0),
    remaining_service = cumsum(cash_receipt - revenue)
  )

# The receipt belongs to its calendar month; the liability is a closing balance.
schedule <- schedule_pence |> mutate(across(-month, ~ .x / 100))
cat("Beacon subscription schedule (£)\n")
print(mutate(schedule, across(-month, ~ sprintf("%.2f", .x))), n = Inf)

# Check the original pence amounts, independent of display rounding.
stopifnot(nrow(schedule_pence) == length(months),
          sum(schedule_pence$cash_receipt) == price, sum(schedule_pence$revenue) == price,
          last(schedule_pence$remaining_service) == 0)

# Check the worked January-start cases in pence, without fixing other inputs.
if (beacon$start_date == as.Date("2026-01-01") && beacon$months == 12) {
  february <- filter(schedule_pence, month == as.Date("2026-02-01"))
  stopifnot(nrow(february) == 1)
  if (price == 120000 && beacon$receipt_date == as.Date("2026-01-01")) {
    stopifnot(nrow(schedule_pence) == 12, february$remaining_service == 100000)
  }
  if (price == 120601 && beacon$receipt_date == as.Date("2025-12-31")) {
    stopifnot(nrow(schedule_pence) == 13, first(schedule_pence$cash_receipt) == 120601,
              all(schedule_pence$revenue == c(0, 10051, rep(10050, 11))),
              february$remaining_service == 100500)
  }
}
```

**Python:**

```python
import pandas as pd

contracts = pd.read_csv("examples/service_contracts.csv",
                        parse_dates=["receipt_date", "start_date"])
beacon = contracts.set_index("company", verify_integrity=True).loc["Beacon"]
receipt_month = beacon["receipt_date"].to_period("M").to_timestamp()
service_months = pd.date_range(
    beacon["start_date"], periods=int(beacon["months"]), freq="MS",
)
months = pd.date_range(
    min(receipt_month, service_months.min()), service_months.max(), freq="MS",
)

# Split the price in pence; the earliest service months receive any spare pennies.
price = round(beacon["amount"] * 100)
base, spare = divmod(price, len(service_months))
earned = pd.Series(base, index=service_months)
earned.iloc[:spare] += 1
schedule_pence = pd.DataFrame(index=months.rename("month"))
schedule_pence["cash_receipt"] = (months == receipt_month) * price
schedule_pence["revenue"] = earned.reindex(months, fill_value=0)
movement = schedule_pence["cash_receipt"] - schedule_pence["revenue"]
schedule_pence["remaining_service"] = movement.cumsum()

# The receipt belongs to its calendar month; the liability is a closing balance.
schedule = schedule_pence / 100
print("Beacon subscription schedule (£)")
print(schedule.to_string(float_format="{:.2f}".format))

# Check the original pence amounts, independent of display rounding.
assert len(schedule_pence) == len(months)
assert schedule_pence["cash_receipt"].sum() == schedule_pence["revenue"].sum() == price
assert schedule_pence["remaining_service"].iloc[-1] == 0

# Check the worked January-start cases in pence, without fixing other inputs.
if beacon["start_date"] == pd.Timestamp("2026-01-01") and beacon["months"] == 12:
    february = schedule_pence.loc["2026-02-01", "remaining_service"]
    if price == 120000 and beacon["receipt_date"] == pd.Timestamp("2026-01-01"):
        assert len(schedule_pence) == 12 and february == 100000
    if price == 120601 and beacon["receipt_date"] == pd.Timestamp("2025-12-31"):
        assert len(schedule_pence) == 13
        assert schedule_pence["cash_receipt"].iloc[0] == 120601
        assert schedule_pence["revenue"].tolist() == [0, 10051] + [10050] * 11
        assert february == 100500
```


### Checking the Revenue Entry and the Service Promises

Return to the original £1,200 received on 1 January for access beginning that day. Suppose Beacon credited the whole receipt to revenue and made no monthly releases. Hosting still costs £30 each month. The first two months would show £1,140 profit in total. With both periods still open, how would you correct each month?

1. **31 January.** Beacon has earned £100. Debit revenue £1,100 and credit the contract liability £1,100 to put the eleven unearned months back into the obligation.
2. **28 February.** Beacon has supplied another month. Debit the contract liability £100 and credit revenue £100. Ten months worth £1,000 remain.

Across both entries the net correction is a £1,000 debit to revenue and a £1,000 credit to the liability. Profit returns to £140 for the two months, £70 in each. Posting the whole correction in February would recover the cumulative answer but leave January's spike and a spurious February loss.

Try changing the promises. Alongside the year of access, Beacon agrees to deliver a distinct one-off support session tailored to a customer's existing data. The customer can benefit separately from the session, and Beacon does not integrate it into or significantly modify the hosted product. Access alone normally sells for £1,200 and the session alone for £300. The package price is £1,350. Assume there is no evidence that the discount belongs to one item alone.

The separate prices total £1,500. Access accounts for four fifths of that and the session one fifth. Allocate £1,080 and £270 of the package price respectively. Each of the twelve months now earns £90.

Suppose the support session happens on 10 March. At February close Beacon has earned £180 and still owes £1,170 of service measured at allocated prices, made up of £900 access and £270 support. March earns £360, including the completed session.

An invoice describing the session as "free" would not remove a distinct promise from this analysis. Conversely, an internal set-up task that transfers nothing to the customer would not justify immediate revenue just because the invoice assigns it a fee.

### Service, Cash, and Renewal

Return to the single £1,200 contract. A new copy of the signed terms states that the twelve months begin on 1 February. The provisioning record confirms the customer could first access the system that day. Hosting still cost £30 in January. Does Beacon need to change the cash book, the service schedule, or both?

Keep the receipt. Move every service month forward one month. The revised contract ends on 31 January 2027. January 2026 now contains an expense of £30 and no service revenue. February earns £100 and incurs another £30. At 28 February the two months together have earned £40 profit. The £6,140 bank balance now supports £1,100 still owed and £5,040 equity.

To correct a premature January release while that period is open, debit January revenue £100 and credit the liability £100. Leave February's £100 release alone. At 31 December one month, £100, remains for the following year.

The evidence matters. A log showing the customer's first *use* on 1 February would be inconclusive if the customer had been able to log in throughout January. Seek the contractual start date and a record demonstrating availability.

Also check the financing terms. We stipulate no significant financing component in both versions. Under IFRS 15, paragraphs 60–65, the one-year practical expedient depends on the expected interval between payment and transfer at contract inception. In the revised schedule the final service extends beyond a year from the advance. The twelve-month description of the service alone cannot justify that shortcut.

A sales dashboard now reports £100 **monthly recurring revenue** (MRR) at 28 February under both schedules. Define this company measure as the monthly equivalent of contracted recurring access active on the measurement date, excluding one-off work. Both contracts have one active subscription at £100 a month. The measure cannot distinguish £200 already earned from £100 already earned. Nor can it tell you whether Beacon collected £1,200 up front, bills monthly, or has an overdue account. Check each supplier's definition before comparing its figures.

Suppose the original January-start customer tells Beacon on 28 February that it will decline a renewal next January. Nothing changes about the current non-refundable year of access. Beacon must still perform from March to December, releasing the remaining £1,000. The February active rate remains £100 by our definition.

If the forecast had assumed another prepaid year at £1,200, remove that expected receipt from next January and £100 from each forecast service month of the renewal. Revisit hosting commitments before assuming any corresponding saving.

To see why a stable headline can conceal losses of customers, try a separate portfolio with ten subscribers at £100 each at the start of a month. Two leave at expiry and two new ones join at the same price by month end. The closing monthly rate is still £1,000. Customer **churn**, here defined as departures divided by customers at the start, was two out of ten, or 20%.

The surviving original customers provide only £800. Ask for the opening customer list, exits, price changes, additions, and the dates used. A forecast that assumes no need to replace lost customers would overstate future receipts if new sales slowed.

Beacon's schedule answers a specific question. How much promised service remains for money already paid? Take the original £1,000 obligation into the [February review](#which-february-results-must-change) to see what happens when Beacon sells a second kind of service.

If you continue with [insurance](#selling-insurance-cover), a second question survives even when the last day of service has passed. What will the insurer still have to pay for events that happened during the cover?

## Selling Insurance Cover

Quay Commercial receives £12,000 on 1 January. One of its policyholders suffers a fire in January, receives two partial payments, and is still counting the cost in February. Suppose Quay refuses to write another policy after December. Its obligation to cover new events under these policies will end, but some claims already incurred could take years to settle. Separate these two obligations from the first entry.

### What the Premium Buys

A **premium** is the price a policyholder pays for cover. Quay's illustrative group of annual commercial combined policies includes property damage, interruption of business following insured damage, and liability to third parties on the agreed terms. A fire might destroy equipment immediately and close a shop for months. A customer injured on the premises might notify a claim much later. The policy wording determines eligible events, limits, exclusions, and how much the policyholder bears. All the amounts below are Quay's assumed share under those terms.

The insurer takes on significant insurance risk. It agrees to compensate a policyholder if a specified uncertain future event adversely affects them. A policyholder who suffers no fire still receives protection throughout the year. It would be strange to assign all revenue to the unfortunate customer who had a fire and none to an identical customer covered without loss. The service is being ready to meet valid insured claims.

[IFRS 17, paragraphs 14–24 and 32–52](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-17-insurance-contracts/) measures contracts in groups. Begin with portfolios of similar risks managed together, then consider profitability at initial recognition and the limits on grouping contracts issued far apart. Under the standard as issued, a group cannot include contracts issued more than a year apart.

Grouping matters because expected losses on one set of contracts can otherwise disappear into profits expected on another. Assume the synthetic policies form an eligible group and that none of the complications of separating components affects the figures.

In the general measurement model, estimate future cash flows within the contract boundary using current information and probability-weighted outcomes. Reflect the time value of money and financial risks, and include a **risk adjustment for non-financial risk** representing the compensation the insurer requires for bearing uncertainty over the amount and timing of those cash flows. These ingredients form the fulfilment cash flows.

For a profitable group the **contractual service margin** holds back unearned profit for future service. Profit emerges as service is provided. If a group is onerous, meaning the applicable measurement shows a loss, recognise the loss as required instead of waiting for each future payment.

Quay illustrates a simpler route for measuring the liability for remaining coverage, the **premium allocation approach**. Under [IFRS 17, paragraphs 53–59](https://www.ifrs.org/content/dam/ifrs/project/amendments-to-ifrs-17/ifrs-17-incorporating-the-june-2020-amendments.pdf#page=20), one eligibility route tests whether the coverage period of *each* contract in the group is no more than one year, including relevant services from premiums within its boundary. Our policies each run from January through December. A six-month policy and an eighteen-month policy would average a year and still fail that particular test.

A separate route considers whether the simpler measurement is reasonably expected at inception to approximate the general approach for remaining coverage without a material difference. It requires its own assessment.

Use simplified management figures in pounds. Ignore acquisition cash flows, investment components, finance effects, and the risk adjustment in the arithmetic. Assume even service, no onerous group, and no investment income or other expenses.

The omissions mean the figures cannot establish a full IFRS 17 measurement. In particular, eligibility for premium allocation gives no general permission to omit a risk adjustment on incurred claims. If facts suggest remaining coverage has become loss-making, the simplified approach also requires an onerous assessment.

Quay starts with £5,000 of cash and equity from its owners. Debit bank £12,000 and credit the **liability for remaining coverage** £12,000. The bank now holds £17,000. Each month debit that liability £1,000 and credit insurance revenue £1,000. At 31 January £11,000 remains, and at 28 February £10,000.

With even exposure the passage of time represents service in this example. If the expected pattern of release of risk differs significantly, investigate allocation by expected timing of incurred insurance service expenses under IFRS 17, paragraph B126. A seasonal storm book deserves that question.

Try a separate February stress before moving on. New evidence suggests that the remaining ten months of cover will be more costly than expected. Under IFRS 17, paragraphs 57–58, compare the £10,000 carrying amount for remaining coverage with the fulfilment cash flows for that same future service. Suppose a separate measurement, including the applicable risk adjustment and timing effects, puts those net outflows at £10,600.

The group is now **onerous**. The obligation exceeds the amount carried by £600. Debit insurance service expense £600 and credit the liability for remaining coverage £600. Recognise the loss immediately, bringing that liability to £10,600. Cash has yet to move.

Leave the January fire out of both sides of that comparison. It has already happened, so its unpaid cost belongs to the **liability for incurred claims**. Return to the original £10,000 remaining coverage balance for the rest of the case and set a separate sheet beside it for incurred claims. A fire today creates an obligation for an event already covered. The insurer still owes protection tomorrow. Charging the fire against tomorrow's coverage balance would lose track of one of those promises.

### Claims Already Incurred

A fire occurs on 12 January 2026 and the policyholder notifies Quay on 20 January, eight days later. The event has incurred a claim under existing coverage before notification. On 20 January the loss adjuster records expected payments of £900 for property damage and £300 for interruption, which remain the estimates at 31 January. These are total expected payments including any amount already paid.

Start by recognising £1,200 of claims expense and crediting the incurred claims liability. Quay pays £400 towards property on 25 January. Debit the liability and credit bank £400. The closing unpaid estimate is £800, comprising £500 property and £300 interruption.

January's service earned £1,000 while the loss cost £1,200. The £200 loss reduces equity to £4,800. Cash is £16,600. Check the other side of the balance sheet by adding £11,000 remaining coverage, £800 unpaid claims, and £4,800 equity. An insurer can hold most of a large premium receipt in cash and already have made a loss.

On 10 February Quay pays another £300 for the damaged property. The repair estimate remains £900 in total, so only £200 of that estimate is unpaid.

The shop will be closed longer than expected. On 20 February the adjuster increases the total interruption estimate from £300 to £500. Only £200 is new expense. Posting the whole revised £500 as an extra charge would count the old estimate twice.

Then the claims team estimates £500 for separate liability events already incurred but still unreported at the February close. This is an example of **incurred but not reported** claims, often abbreviated to IBNR. No individual claimant has yet been identified in that estimate. The event register therefore leaves individual occurrence and notification dates blank for this collective estimate.

Consider a separate illustrative incident on 27 February that is first reported on 10 March. Eleven days elapse between occurrence and notification. At the February close the incident falls within elapsed coverage even though the notification is absent. The reporting lag, measured from occurrence to notification, explains why consideration of unreported claims belongs in the close. Keep this illustration separate from the £500 estimate.

Use the following movement schedule to keep cash settlement and new information apart. Reductions for payments appear as positive amounts in the column headed "Paid", which you subtract. All amounts are pounds.

| February file | Unpaid at start | Extra estimate | Paid | Unpaid at end |
|---|---:|---:|---:|---:|
| Fire, property | 500 | 0 | 300 | 200 |
| Fire, interruption | 300 | 200 | 0 | 500 |
| Other liability events | 0 | 500 | 0 | 500 |
| Total | 800 | 700 | 300 | 1,200 |

Debit claims expense £700 for the two additions and credit incurred claims. The payment separately debits incurred claims £300 and credits bank. From £800 opening, add £700 and subtract £300 to get £1,200 closing.

Run the calculation backwards to verify February's expense. Paid £300 plus closing unpaid £1,200 less opening unpaid £800 gives £700. Looking at payments alone would miss £400 of cost this month.

A second check starts with the events. The property will cost £900 in total, interruption £500, and the separate late reports £500. This gives £1,900 incurred over two months. Deduct £700 already paid to recover the same £1,200 balance.

Since £2,000 of service has been earned, the simplified result is £100. January lost £200 and February earned £300. The bank holds £16,300, explained by £10,000 of future coverage, £1,200 of past claims, and £5,100 equity.

![Beacon and Quay cash and obligations at the January and February closes. Quay includes an incurred-claims balance; the panels use independent vertical scales.](figures/contracts-timing.svg)

Compare the obligations within each panel. Both companies still owe service. Quay also expects to pay £1,200 for events that have already happened. The panels use different scales, so use the case tables for exact amounts.

**Optional calculation.** The next programs reconcile Quay's simplified claims schedule from the case records. If you're working by hand, take the £1,200 February balance into the [review of the claims estimate](#testing-the-claims-estimate-and-payment-dates).

From the primer directory, run `Rscript examples/listing_contracts.R` or, for Python, `python examples/listing_contracts.py`. These listings use `examples/claims.csv`. For settlements after cover ends, run `Rscript examples/contracts.R` or `python examples/contracts.py`. Both also read `examples/claims_runoff.csv`. The schedules simplify IFRS 17 measurement.

The 12 January fire starts the settlement timing test. Group estimate changes and payments by record month. Add those movements in date order so each close reflects only what Quay knew and paid by then.

Copy `examples`. In its `claims.csv`, change only `record_date` on `PAY-P2` from `2026-02-10` to `2026-03-10`. Run either listing from the parent of the copy. January still closes at £800. February expense stays at £700, but the £300 payment now falls in March. February unpaid rises to £1,500. The March payment reduces it to £1,200 without another expense.

\Needspace{8\baselineskip}

**R:**

```r
library(dplyr)
library(tidyr)

claims <- read.csv("examples/claims.csv") |>
  mutate(month = format(as.Date(record_date), "%Y-%m"))

# Group by record month. A payment reduces the liability, not the expense.
monthly <- claims |>
  summarise(amount = sum(amount), .by = c(month, kind)) |>
  pivot_wider(names_from = kind, values_from = amount, values_fill = 0) |>
  # Carry the balance forward in chronological order.
  arrange(month) |>
  mutate(incurred_claims = cumsum(estimate_change - payment))

cat("Quay incurred claims roll-forward (£)\n")
print(monthly)

# Check the original schedule or the March settlement exercise.
january <- filter(monthly, month == "2026-01")
february <- filter(monthly, month == "2026-02")
settlement <- filter(claims, record_id == "PAY-P2")
stopifnot(nrow(january) == 1, nrow(february) == 1, nrow(settlement) == 1,
          january$incurred_claims == 800, february$estimate_change == 700)
if (settlement$month == "2026-03") {
  stopifnot(february$incurred_claims == 1500)
} else {
  stopifnot(february$incurred_claims == 1200)
}
```

**Python:**

```python
import pandas as pd

claims = pd.read_csv("examples/claims.csv", parse_dates=["record_date"])
claims["month"] = claims["record_date"].dt.to_period("M")

# Group by record month. A payment reduces the liability, not the expense.
monthly = claims.pivot_table(
    index="month", columns="kind", values="amount",
    aggfunc="sum", fill_value=0,
)
# Carry the balance forward in chronological order.
monthly = monthly.sort_index()
movement = monthly["estimate_change"] - monthly["payment"]
monthly["incurred_claims"] = movement.cumsum()

print("Quay incurred claims roll-forward (£)")
print(monthly.to_string())

# Check the original schedule or the March settlement exercise.
january = monthly.loc[pd.Period("2026-01")]
february = monthly.loc[pd.Period("2026-02")]
settlement = claims.set_index("record_id", verify_integrity=True).loc["PAY-P2"]
assert january["incurred_claims"] == 800
assert february["estimate_change"] == 700
if settlement["month"] == pd.Period("2026-03"):
    assert february["incurred_claims"] == 1500
else:
    assert february["incurred_claims"] == 1200
```


### Testing the Claims Estimate and Payment Dates

Of the £1,200 still to pay, £500 relates to claims nobody has yet reported. Suppose the bookkeeper relies entirely on named claim files. Remove the £500 estimate and the closing liability becomes £700. The two-month result leaps to £600. Cash still agrees with the bank. The balance sheet still balances because overstated equity exactly replaces the missing liability. No bank reconciliation can supply the omitted estimate.

How would you challenge £500? Ask for incident dates, first notification dates, subsequent estimates, payments, policy exposure, and changes in reporting practice. Compare earlier groups at the same stage of development with what eventually emerged.

As a deliberately small illustration, suppose earlier comparable policies covering 1,000 premises for a month produced five events reported only after that month, costing £1,000 each on average. For 100 comparable premises at the same reporting lag, a simple proportional calculation gives half an expected event, or £500.

Half an event is an average over possibilities. It cannot identify a claimant. This example illustrates how such a number might arise and supplies no independent evidence for Quay's stipulated estimate.

If claims reporting has accelerated, using an old delay pattern could count losses already in the named files. If exposure shifted to premises with more visitors, the rates could be too low. Match the event period, coverage terms, claim sizes, and reporting delay.

When a named notification arrives, check how much of the previous collective estimate it replaces before adding it. A reported £450 claim replacing £400 of an existing estimate adds £50 to expected cost if the rest of the estimate stands. Adding £450 without releasing the £400 would manufacture deterioration.

Test payment timing separately from service length. [IFRS 17, paragraph 59(b)](https://www.ifrs.org/content/dam/ifrs/project/amendments-to-ifrs-17/ifrs-17-incorporating-the-june-2020-amendments.pdf#page=20) permits an insurer to omit the effects of discounting and financial risk on incurred-claim cash flows if it expects them to settle within a year of occurrence. Quay's annual coverage period meets the stipulated coverage-length route for the premium allocation approach. That tells us nothing about the time taken to settle each claim. Compare three possible settlement dates.

- **Property damage.** Payment expected on 30 June 2026 falls within one year of the 12 January fire.
- **Interruption.** In the separate run-off scenario in `examples/claims_runoff.csv`, Quay pays £400 on 15 January 2027. That is one year and three days after the fire, although less than one year after notification. If that timing were expected, those cash flows would fail the one-year condition.
- **Liability.** A claim expected to settle three years after occurrence fails the same condition.

Expected payment timing governs the assessment. Actual dates illustrate the distinction and subsequent payment evidence can change an estimate. Quay's simple undiscounted arithmetic deliberately omits those effects, including for the run-off scenario.

For scale, £500 due in three years discounted at an illustrative 5% each year has a present value of about £432, obtained by dividing by 1.05 three times. That calculation alone omits uncertainty in the amount, payment timing, the appropriate rate, and the risk adjustment. It belongs outside Quay's undiscounted schedule. A reader comparing published liabilities needs the assumptions and movement disclosures, including changes in estimates and finance effects.

### What Reinsurance Changes

Suppose Quay has separately bought protection from another insurer. This is **reinsurance held**. For a timing illustration only, assume a valid agreement reimburses half of a specific £600 covered payment, the reinsurer accepts the full £300 recovery, and Quay must pay its policyholder on 10 March. The reinsurer pays on 30 April. Set aside the cost of buying this cover and all other cash flows so you can see the settlement timing. Take the £600 from the £1,200 already recognised as unpaid.

On 10 March Quay needs £600. Its bank falls from £16,300 to £15,700 and the gross unpaid liability falls to £600. On 30 April the £300 receipt lifts the bank to £16,000. The eventual net cash cost is £300.

Paying only £300 to the policyholder in March would leave half of Quay's obligation unsettled. If the reinsurer pays two months later than agreed, the March payment still stands. If only £180 proves recoverable, the eventual cash cost becomes £420.

Keep the gross insurance obligation and the reinsurance position separate. A right under the reinsurance contract depends on its own scope, limits, terms, and the reinsurer's ability to pay. [IFRS 17, paragraphs 60–70A, 78–82, and 86](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-17-insurance-contracts/) provides separate measurement and presentation requirements for reinsurance held. A cash illustration cannot determine when the recovery first enters those measurements or account for the premium, risk transferred, loss recovery component, and possible non-performance. Seek the treaty and its reconciliation before interpreting a net result.

Return to the original two months without that extension. Define a simple gross **loss ratio** as claims incurred divided by insurance revenue earned for the same period. £1,900 divided by £2,000 gives 95%. A calculation using £700 paid divided by £12,000 collected gives only 5.83%. It leaves out unpaid claims and includes ten months of unearned premiums. Those two errors push in the same direction.

The 95% result leaves £100 for all omitted costs before investment or finance effects. If attributable operating expenses were £160, their ratio on the same basis would be 8%. Adding the two ratios gives a simple **combined ratio** of 103%, equivalent here to a £60 underwriting loss.

Published ratios can use different denominators, exclude particular claims, or reflect reinsurance. Trace the definition and reconcile it to reported service income and expenses before comparing insurers. None of these ratios establishes regulatory capital adequacy or shows that a large claim can be paid next Tuesday.


### Can Quay Withstand Further Losses?

Quay earned £100 over two months and has £5,100 of accounting equity. Can the directors tell policyholders that the insurer has enough capital? Try to answer from the two claims schedules. They show what Quay expects to pay for events already incurred and how much premium remains to be earned. Neither tells you how large a loss the whole insurer must be able to absorb if claims, investments, and other risks turn against it.

For a separate illustration, suppose Quay is an Irish non-life insurer within the European Union's **Solvency II** regime. Use an illustrative year end of 28 February 2026. **Prudential reporting** gives the supervisor information about the risks the insurer bears and its capacity to meet its obligations. The [Central Bank of Ireland's reporting requirements](https://www.centralbank.ie/regulation/industry-market-sectors/insurance-reinsurance/reporting-requirements) are the local starting point.

For public evidence, obtain the insurer's annual **Solvency and Financial Condition Report** (SFCR), including the numerical tables. Match the legal entity, date, and currency to its financial statements. A group report could include capital that the company issuing your policy cannot use.

Consider a fictional set of figures for the whole insurer in **millions of euros**. These are fresh assumptions for practising a reconciliation. You cannot convert Quay's small sterling example into the insurer's regulatory return by scaling it up. In particular, the annual figures below include investments, other policies, expenses, and liabilities absent from the teaching ledger.

Start in the SFCR section on [valuation for solvency purposes](https://www.eiopa.europa.eu/rulebook/solvency-ii-single-rulebook/article-5959_en). Look for differences from the financial statements and the assumptions that explain them. Suppose the regulatory valuation of investments is €2 million lower than their accounting carrying amount. The insurance liabilities require a separate calculation. Under Solvency II the amounts set aside in the valuation for insurance obligations are called **technical provisions**.

For ordinary non-life obligations like these, the [rules for the best estimate](https://www.eiopa.europa.eu/rulebook/solvency-ii-single-rulebook/article-2449_en) distinguish future claim events under existing cover from events already incurred. Project payments and expenses, allow for relevant future premiums, weight possible outcomes by their probabilities, and discount the cash flows to the valuation date. Assume no reinsurance here.

Suppose the resulting best estimate is €30 million for future events, the premium provision, and €56 million for past events, the claims outstanding provision, including late reports. Those calculations require exposure and settlement data. Releasing a fraction of the premium for every month of cover cannot supply the €30 million estimate.

Add a stipulated €5 million **risk margin**. Its purpose here is to reflect the cost of providing capital to support the obligations over their remaining life if another insurer took them over. That gives technical provisions of €91 million. The [Solvency II valuation rule in Article 77](https://www.eiopa.europa.eu/rulebook/solvency-ii-single-rulebook/article-2160_en) explains the separate best estimate and risk margin calculation. Do not copy an IFRS 17 risk adjustment into the risk margin merely because both address uncertainty.

Compare the two balance sheets before looking at the capital requirement. All amounts are €m, with liabilities shown as positive amounts to deduct.

| Whole insurer at 28 February 2026 | Financial accounts | Solvency II |
|---|---:|---:|
| Assets | 120 | 118 |
| Insurance liabilities | 90 | 91 |
| Other liabilities | 6 | 6 |
| Excess of assets over liabilities | 24 | 21 |

The €3 million reduction has two sources. Assets fell by €2 million on revaluation and the measure of insurance obligations rose by €1 million. These are differences between two bases at one date. Quay has no new €3 million cash payment or accounting loss to post.

Now turn to [capital management in the SFCR](https://www.eiopa.europa.eu/rulebook/solvency-ii-single-rulebook/article-5960_en). **Own funds** are resources recognised under the prudential rules for absorbing losses. Start here with the €21 million excess.

Suppose a €1 million foreseeable dividend has yet to become an accounting liability. The [reconciliation reserve rules](https://www.eiopa.europa.eu/rulebook/solvency-ii-single-rulebook/article-2500_en) require a deduction for that distribution. With no other adjustments or additional capital instruments, this leaves €20 million.

Check the classification by **tier**, which reflects the quality and availability of capital to absorb losses. Limits on which items count can make the eligible amount smaller still. Assume all €20 million qualifies as unrestricted Tier 1, the highest quality category. The [eligibility limits](https://www.eiopa.europa.eu/rulebook/solvency-ii-single-rulebook/article-2512_en) differ between the Solvency Capital Requirement (SCR) and Minimum Capital Requirement (MCR), so a real report must show the eligible amount for each test.

The **Solvency Capital Requirement** (SCR) is a risk-based capital amount. It reflects potential adverse changes over a year, including insurance, market, credit, and operational risks. [Article 101](https://www.eiopa.europa.eu/rulebook/solvency-ii-single-rulebook/article-2188_en) specifies the one-year, 99.5% calibration. Look up the insurer's calculated requirement and whether it used the standard formula or an approved internal model.

Suppose its disclosed SCR is €16 million. Divide eligible own funds of €20 million by €16 million. The **SCR coverage ratio** is 125%, giving €4 million above the requirement. Substituting accounting equity of €24 million would give 150% and overstate the available margin by €4 million.

Check the **Minimum Capital Requirement** (MCR) separately. It has its own calculation and stricter rules about eligible basic own funds. Suppose the reported requirement is €7 million and the same €20 million qualifies. Coverage is about 286%. In a real report copy the eligible amount for each test from its own line. The [Central Bank's guide to public disclosure for 2025](https://www.centralbank.ie/docs/default-source/regulation/industry-market-sectors/insurance-reinsurance/solvency-ii/solvency-and-financial-condition-report-repository/2025-solvency-ii-public-disclosure.pdf#page=4) shows what the Irish public returns contain and provides examples from that reporting year.

Try a challenge. Suppose revised claim evidence raises the regulatory best estimate by €5 million. Hold assets, the risk margin, other liabilities, dividend deduction, eligibility, and the SCR fixed solely to isolate this change. Does the insurer still meet the requirement?

Eligible funds fall to €15 million and SCR coverage to 93.75%. The insurer now falls €1 million short on that test even before a claim payment leaves the bank.

In practice the same evidence could change the capital requirement itself. Ask for the revised valuation, risk calculation, and management response before accepting the old ratio. Even a ratio above 100% cannot tell you whether Quay has cash ready for a payment before a reinsurance recovery arrives.

Set aside the capital example in millions of euros and the separate reinsurance agreement. For the [February review](#which-february-results-must-change), return to Quay's management accounts in pounds. The two balances to bring with you are £10,000 for cover still to provide and £1,200 for claims still to pay.

## Which February Results Must Change?

Three companies have sent you their February management accounts for approval. Each has left out a record for £600. One manager asks whether you can sign off the figures now and put the missing entry through in March. What would a reader of the February accounts get wrong if you agreed?

You can start here even if you skipped the software or insurance example. January is closed and February is still open for review. Before you decide what to do with a new record, ask who owes whom. In one company the customer still has to pay. In the other two the customer has already paid and can still demand something in return.

### Reconstructing the Three Starting Positions

Use the original figures below for each independent business. Bank and outstanding amounts are balances at 28 February. Profit covers February alone. All amounts are in pounds.

| Business | Bank | Outstanding at the close | February profit |
|:----------|---------:|:-----------------------------------|-----------------:|
| Harbour | 23,200 | Customers owe 42,000 before losses, including 10,000 on January invoice J17 | 7,900 |
| Beacon | 6,140 | Ten months of hosted access worth 1,000 still to provide | 70 |
| Quay | 16,300 | Future cover 10,000 and estimated unpaid claims 1,200 | 300 |

Cover the third column. Can you recover the amounts outstanding from the records below? For each one, name the party who must do something next.

**Harbour supplied goods on credit.** North Works bought pumps for £21,000 on invoice J17 in January. Harbour earned the sale on delivery and collected £5,000 in January and £6,000 in February. East Works bought £32,000 of pumps on invoice F24 in February and has paid nothing yet.

North Works still owes £10,000. Add the £32,000 due from East Works and you recover £42,000. Harbour's allowance of £800 for expected credit losses brings the balance sheet figure down to £41,200. The customers still owe the full invoice balances. Hold that allowance fixed throughout the exercise.

**Beacon collected before supplying access.** Its owners put in £5,000. On 1 January a customer paid £1,200 for twelve equal months of hosted software starting that day. Beacon kept the service available and paid £30 for hosting in each of January and February.

Two months at £100 each have used up £200 of the advance. Beacon must still provide ten months of access worth £1,000. Its bank holds the original £5,000 plus the £1,200 receipt less £60 paid for hosting, giving £6,140. February alone earned £100 and cost £30, leaving £70 profit.

**Quay owes both protection and payments.** The insurer started with £5,000 from its owners and collected £12,000 on 1 January for twelve months of even cover. By the end of February it had earned £2,000, leaving £10,000 for the next ten months. A fire on 12 January left it with a second obligation. Follow the claim separately from the cover.

1. In January Quay expected to pay £900 for property damage and £300 for interruption of the policyholder's business. It paid £400 towards the damage. Of the £1,200 estimated cost, £800 remained unpaid. Against £1,000 of January revenue the full cost gave a **£200 loss**.
2. In February Quay paid a further £300 towards the damage. That left £200 unpaid for property. The adjuster raised the total interruption estimate from £300 to £500. None of that £500 had been paid.
3. Quay also allowed £500 for separate liability events already incurred but still unreported. Add £200 for property, £500 for interruption and £500 for those other claims. The amount still to pay is £1,200.

The January cost and the February closing liability happen to be identical. What would go wrong if you treated £1,200 as February's expense? Quay charges changes in expected claim costs to the month in which it revises the estimate. Only the £200 increase for interruption and the £500 for other events are new costs this month. Deduct £700 from £1,000 for February cover and you recover the £300 profit. Charging £1,200 would turn that into a £200 loss.

The bank gives a separate check. From £17,000 after the premium arrived, deduct the two payments of £400 and £300. Subtract the £10,000 and £1,200 liabilities from the £16,300 left in the bank. The £5,100 balance agrees with the owners' original £5,000 plus £100 earned over the two months. Keep these simplified management figures throughout.

### Posting and Checking the Missing Entries

Read these three records before deciding which packs to return. For each one, write down the change in bank, the change in what is owed, and the revised monthly profit. Identify one piece of evidence you would require for approval.

- The bank confirms a further £600 collected by Harbour on J17 on 28 February.
- Beacon completed a separately ordered, fixed-price training workshop for another customer on 28 February. The £600 invoice falls due in March. Assume no tax, additional costs, or credit losses on the workshop.
- On 28 February Quay's loss adjuster finds another £600 of damage from the January fire beyond everything already allowed for. Quay revises its estimate that day. No payment has been made against it.

**Harbour collected an existing debt.** Follow the remittance back to January's signed delivery. That is when the sale was earned. Debit bank £600 and credit the J17 receivable £600. The customer now owes £9,400 and gross customer debts total £41,400. With the allowance fixed, net receivables are £40,600. Bank rises to £23,800 and profit remains £7,900.

Add bank and net receivables before and after the entry. Both sums give £64,400. Harbour can spend £600 more today even though the total is unchanged. To check that you have credited the right customer, get North Works to confirm the £9,400 balance. The £64,400 total would also agree if you had credited East Works by mistake.

Return the pack for a new bank reconciliation and comparison with the customer ledger. For [offer A](#cash-capacity-and-investment), Harbour had £5,900 available after commitments against an £8,000 stock purchase. The extra £600 takes available funds to £6,500 and reduces the shortfall from £2,100 to £1,500 if the rest stays unpaid. That still leaves A beyond reach.

**Beacon earned a new fee.** Ask for the signed workshop order and completion record. The separate customer has received the whole service and only time remains before payment falls due. Debit receivables £600 and credit service revenue £600. February profit rises to £670. Bank stays at £6,140, and the £1,000 liability for hosted access remains. Applying the workshop invoice to that liability would erase six months of service owed to somebody else.

Check the result through equity. At 31 January Beacon held £6,170 in cash and owed £1,100 of service, leaving £5,070 for its owners. At 28 February add the new £600 receivable to £6,140 cash and deduct the £1,000 obligation. The owners now have £5,740. With no further contributions or withdrawals, the increase confirms the £670 profit.

**Quay expects a larger payment.** Match the adjuster's revised estimate to the previous fire file. Check that the further £600 excludes the £200 increase already recorded. Debit claims expense £600 and credit the liability for incurred claims £600. Unpaid claims become £1,800. The £10,000 of future cover remains unchanged because the damage arose during cover already provided.

Check the result from the month's activity. Quay earned £1,000 and now has £200 plus £500 plus £600 of claims expense. February's £300 profit becomes a £300 loss. Bank stays at £16,300. Add the £200 January loss and you get a £500 loss over two months. If you put the £500 loss in February's column and then add the two monthly results, you will count January's loss twice.

Can you recover the month's claims expense without adding up the individual revisions? Start with £1,800 still to pay. Add back £300 paid in February to recover £2,100 of obligations that Quay had to meet or carry forward. Of that amount, £800 was already outstanding in January. The difference of £1,300 is February's charge.

Return **all three packs**. Only Beacon earned additional revenue. Only Harbour received cash. Only Quay has to provide for a larger expected payment. Agreement of debits and credits in the original packs could never show that a record had been left out.

### Late Evidence or a March Event?

**Suppose only the paperwork arrives late.** Start again with the original packs. The bank confirmation, workshop completion record, and adjuster's letter all reach you on 1 March, before approval. Each confirms exactly the same facts and dates as before. Which packs, if any, can you now approve unchanged?

Return all three for the same corrections. The bank confirms that Harbour already controlled the cash on 28 February. The customer confirms that Beacon had finished the workshop by then. Quay's letter supports a revised estimate already made on 28 February for damage from an earlier fire. Putting the entries through in March would leave February cash understated at Harbour, profit understated at Beacon, and claims understated at Quay.

**Now move the events themselves.** Reset to the original table once more. This time Harbour first receives the money on 1 March, Beacon gives the workshop that day, and Quay's £600 estimate concerns a new insured fire on 1 March. There is no further damage from the January fire. Which of the three £600 entries would you still put through in February?

- **Harbour.** The bank confirms that Harbour first received the money on 1 March. At 28 February the bank still holds £23,200 and J17 still has £10,000 outstanding. Record the collection in March. February profit stays at £7,900 in both versions, so a profit check alone would miss the difference.
- **Beacon.** The completion record places the workshop in March. Assume no advance or unconditional right to bill before completion. Leave February profit at £70 and the hosted access obligation at £1,000. Record the £600 receivable and revenue in March.
- **Quay.** Check the incident date against the policy and the fire file. A new fire on 1 March creates no claim at 28 February. Leave unpaid claims at £1,200 and February profit at £300. Charge the £600 to March when Quay recognises the new claim.

On these revised facts you can approve the original February amounts for all three items once the dates are supported. Keep the records for the March close and check that each entry appears once. If a record gives only the date of the letter, hold that item for investigation. You still need to establish what had happened by 28 February.

This exercise concerns management accounts awaiting approval. A March investigation can also supply fresh evidence about a condition that already existed in February, even if nobody had identified it by month end. For published accounts, revisit [events after the close](#obligations-and-events-after-the-close) to decide whether to adjust an amount or disclose a later event under the applicable rules.

### Which Figures Can You Sign Off?

Try a final review without assuming all three answers will be the same. Return to the [original February balances](#reconstructing-the-three-starting-positions). On 1 March, before approval, you receive the following records in place of the previous ones.

- The bank confirmation and North Works' remittance advice show that Harbour first received and controlled the extra £600 against J17 on 1 March. The payment cleared that day. No further payment has arrived.
- Beacon's customer signs a confirmation on 1 March that the £600 workshop was completed on 28 February. The order makes the fee unconditional on completion. The signature simply confirms the date. The fee remains unpaid.
- Quay's adjuster sends an extract from a revision made on 28 February. It reads "January fire, business interruption, revised 28 February, £600". The column heading is missing. All the other estimates and payments are unchanged.

For each business choose whether to approve the February figures as they stand, return them for a specific correction, or hold approval while you ask a question. Give the figure that supports your choice. For Quay, specify exactly what you need from the adjuster and calculate the consequences of each possible answer.

**Approve Harbour's February figures.** The extra £600 arrived on 1 March, so leave £23,200 in the bank and £10,000 outstanding on J17 at the February close. Check the March entry against the bank and remittance. Would you still include that money when deciding on 5 March whether to take order A?

Yes. The receipt cleared before the decision. If the rest of J17 remains unpaid, the £6,500 available after commitments still falls £1,500 short. A receipt on 28 February and one on 1 March give different February balance sheets but exactly the same spending power on 5 March.

**Return Beacon's figures.** The customer signed in March, but Beacon completed the work and acquired the right to £600 in February. Ask for the receivable and revenue entry, confirm £670 profit, and check that the workshop is marked as already earned when the money comes in. Recording revenue again on collection would turn one workshop into £1,200 of sales.

**Hold Quay's approval.** Ask for the complete schedule showing the previous total, the change and the revised total for business interruption. The £500 already recorded for interruption is the amount to compare with the new figure. Leave the separate £500 for unreported liability events alone.

- If £600 is the **new total**, only £100 is extra. Debit claims expense and credit incurred claims by £100. Unpaid claims rise to £1,300 and February profit falls to £200.
- If £600 is the **increase**, the revised interruption estimate is £1,100. Debit claims expense and credit incurred claims by £600. Unpaid claims reach £1,800 and February shows a £300 loss.

Both entries balance. Both leave the same £16,300 in the bank. Choosing the wrong column changes the month's result by £500 and can even reverse the sign. Once the adjuster confirms the meaning, check the revised schedule against the entry before approving the pack.

Here you could settle each question by tracing a record to an event, a date and an amount already in the books. What if two accountants agree about all three and still report different costs for the same pump? Before asking for a correction, establish [which rules they used and whose accounts you are reading](#which-rules-and-whose-accounts).

## Which Rules and Whose Accounts?

A retailer reports £240 as the cost of a pump sold. The company that controls the retailer reports £200 for the same sale in its group accounts. Both finance teams can show you the supplier invoices.

The controlling company is the **parent** and the retailer is its **subsidiary**. Together with any other businesses the parent controls, they form a **group**. A set of group accounts presents them as one business. A purchase from the retailer's point of view could therefore be a transfer inside the group.

Before asking either team to correct an error, establish whose accounts you are holding, which rules apply, and which of the permitted accounting policies each team used. Then check whether the buyer was outside the group at all.

### From Standards to a Company's Policies

A **reporting framework** supplies requirements for what to recognise, how to measure it, and how to present and explain the result. The International Accounting Standards Board (IASB) issues IFRS Accounting Standards. Older standards bearing the name International Accounting Standard (IAS) remain part of that body of requirements where in force. A publication date tells you when the Board issued a text. It cannot by itself tell you whether an Irish company had to apply it to a particular year.

Start a short record from the basis of preparation note. Keep three questions beside the figure you're checking.

1. **Whose accounts?** Record the legal entity, its place of incorporation, the market on which its securities trade, and whether the statements cover the company or the group.
2. **Which rules were in force?** Record the start and end of the reporting period, the precise framework named, and any note on new standards or early adoption.
3. **Which policy did the company use?** Find the policy for the line in question. Distinguish a rule the company must follow from a choice it has made within that rule.

Try three fact patterns as of December 2026.

- A UK parent has securities admitted to trading on a UK regulated market. For its consolidated accounts start with UK-adopted international accounting standards. Its individual company accounts need their own basis check. The [UK jurisdiction profile](https://www.ifrs.org/use-around-the-world/use-of-ifrs-standards-by-jurisdiction/view-jurisdiction/united-kingdom/) explains the distinction.
- An Irish parent has securities admitted to trading on an EU regulated market. For its consolidated accounts start with IFRS as adopted by the European Union. Follow the [Ireland jurisdiction profile](https://www.ifrs.org/use-around-the-world/use-of-ifrs-standards-by-jurisdiction/view-jurisdiction/ireland/) to the applicable requirements. A private trading company supplying that parent could be reporting under a different permitted basis.
- A domestic US public issuer reporting to the Securities and Exchange Commission (SEC) uses US generally accepted accounting principles (US GAAP). A qualifying foreign private issuer can present IFRS as issued by the IASB under the SEC's conditions. Look for an explicit statement of compliance. An exchange location alone cannot establish the basis. See the [US jurisdiction profile](https://www.ifrs.org/use-around-the-world/use-of-ifrs-standards-by-jurisdiction/view-jurisdiction/united-states/).

For an eligible entity in the UK or Republic of Ireland you may encounter Financial Reporting Standard 102, or [FRS 102](https://www.frc.org.uk/library/standards-codes-policy/accounting-and-reporting/uk-accounting-standards/frs-102/), issued by the Financial Reporting Council (FRC). A qualifying group member may instead use a reduced disclosure framework such as FRS 101 in individual accounts. An omitted company cash flow statement can therefore lead to an exemption note. Check eligibility and local company law before drawing a conclusion.

For US GAAP, the Financial Accounting Standards Board (FASB) organises requirements for nongovernmental entities in its [Accounting Standards Codification](https://fasb.org/Page/PageContent?PageId=%2Fstaticpages%2Fstandards.html). Check the relevant Topic, effective dates, and applicable SEC requirements. A document announcing an amendment shows how the text changed at that point.

A transition is easiest to see by holding the business still. Harbour's February example uses a presentation before IFRS 18 and no early adoption. [IFRS 18](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-18-presentation-and-disclosure-in-financial-statements/) replaces IAS 1 for annual periods beginning on or after 1 January 2027, with earlier application permitted. The [UK Endorsement Board](https://www.endorsement-board.uk/projects/ifrs-18-presentation-and-disclosure-in-financial-statements/) approved UK adoption in December 2025 and the EU adopted it through [Regulation (EU) 2026/338](https://eur-lex.europa.eu/eli/reg/2026/338/oj).

A year from 1 October 2026 to 30 September 2027 begins before that mandatory start date. An annual period beginning on 1 January 2027 meets it.

For an ordinary distributor that neither invests in assets nor provides financing to customers as a specified main business activity, sort the income statement into operating, investing, financing, income taxes, and discontinued operations. The operating category captures income and expenses left after the specified classifications. Buying a warehouse machine may be investing in the cash flow statement while depreciation of the machine used to distribute goods enters operating profit. Matching the words "investing" across statements without looking at the item can mislead.

Recast Harbour's monthly figures as a small illustration of the subtotals. Think of February as a comparative you want to understand on the newer basis. The company earned no investment return and incurred only the specified loan interest outside operations. A dash means the earlier example did not show that separate line.

| Profit statement in pounds | Earlier example | IFRS 18 illustration |
|---|---:|---:|
| Sales | 38,400 | 38,400 |
| Operating expenses including cost sold | 30,400 | 30,400 |
| Operating profit | 8,000 | 8,000 |
| Investing result | — | 0 |
| Profit before financing and income taxes | — | 8,000 |
| Loan interest expense | 100 | 100 |
| Profit before income tax | 7,900 | 7,900 |

The two £8,000 subtotals coincide because there is no investing result. In an independent variant add £300 of income from a stand-alone investment generating a return independently of the distribution activity, assumed classified as investing. Operating profit stays £8,000, profit before financing and income taxes becomes £8,300, and profit before income tax becomes £8,200. The middle subtotal now tells you something distinct.

A lender whose ordinary business is providing finance needs a separate analysis under the specified business activity rules.

A management team might publicly describe performance using operating profit before the £400 shortage, or £8,400. Under IFRS 18, paragraphs 117–125, ask whether the figure is a subtotal of income and expenses used in public communications outside the statements, communicates management's view of an aspect of the entity's overall financial performance, and falls outside the specified exclusions.

A qualifying **management-defined performance measure** requires disclosures in a single note, including an explanation and a reconciliation to the most directly comparable specified total or subtotal. Here the arithmetic would be £8,400 less £400 to recover £8,000. In real statements examine the tax and non-controlling interest effects of each reconciling item.

An internal target alone does not meet the public communication condition. A cash conversion ratio is outside this definition of a subtotal.

There is also a cash flow change. Under the amendments to [IAS 7](https://www.ifrs.org/issued-standards/list-of-standards/ias-7-statement-of-cash-flows/), the indirect reconciliation starts with operating profit. The [IASB's cash flow comparison on page 27](https://www.ifrs.org/content/dam/ifrs/publications/amendments/english/2024/effect-analysis-ifrs18-april2024.pdf#page=27) shows how the classification of interest and dividends changes. For our distributor interest paid goes to financing. Harbour already uses financing for that payment. Moving another £100 out of operations would be a mistake.

Instead, consider an otherwise identical distributor that elected to show paid interest in operating cash flows under the earlier rules. These are signed cash movements in pounds.

| February cash flow | Earlier election | Amended basis |
|---|---:|---:|
| Operating before interest paid | −16,700 | −16,700 |
| Interest in operating activities | −100 | 0 |
| Operating cash flow | −16,800 | −16,700 |
| Investing cash flow | 0 | 0 |
| Financing cash flow | 0 | −100 |
| Change in bank | −16,800 | −16,800 |

The interest expense incurred and cash paid both happen to be £100. Reconcile them independently. Start with £100 payable, add £100 expense, and subtract £100 still payable to recover £100 paid.

If the lender had agreed to defer that payment, closing interest payable would be £200 and financing cash paid would be zero. The expense would still be £100. Starting with operating profit already excludes it. Adding it back at that point would overstate cash.

When reading a first IFRS 18 report, look for the retrospective comparative information and the transition reconciliation required by Appendix C before treating a movement in a subtotal as a change in trading.

### The Same Transaction Across Frameworks

Return to the £240 and £200 disagreement. Assume two interchangeable pumps are bought successively for £200 and £240 before either is sold. One is sold for £320. There is no damage or decline in value. The warehouse holds one physically identical pump. We must divide £440 of cost between the expense of the sale and the asset remaining.

First establish the available methods. For these interchangeable items [IAS 2, paragraphs 23–27](https://www.ifrs.org/issued-standards/list-of-standards/ias-2-inventories/) and [FRS 102, paragraphs 13.17–13.18](https://media.frc.org.uk/documents/FRS_102_September_2024_Redacted_edition_UkckFQ0.pdf#page=169) allow first-in, first-out (FIFO) and weighted average. Last-in, first-out (LIFO) is unavailable under those rules. Under US GAAP the choice can include LIFO. See Topic 330-10-30-9 and the [FASB discussion of cost flow assumptions](https://storage.fasb.org/BMHO20241218.pdf#page=4).

For a unique commissioned machine identified to one customer, specific identification of its own cost can be appropriate. The exercise concerns interchangeable goods.

Now choose a formula. First-in charges the £200 earlier cost. Last-in charges the £240 later cost. A weighted average spreads £440 over the two available units, giving £220 each. With different quantities, add the cost of *all units* and divide by their total count. An average of invoice prices would give a one-pump purchase and a hundred-pump purchase equal influence.

| Formula | Cost sold | Stock left | Gross profit |
|---|---:|---:|---:|
| FIFO | £200 | £240 | £120 |
| Weighted average | £220 | £220 | £100 |
| LIFO where permitted | £240 | £200 | £80 |

Read across any row. Cost sold plus stock left is £440. Then subtract cost sold from the common £320 price. The warehouse count, amount billed, and purchase cash flows never changed.

With only one pump left, selling it next period at £320 without replenishment gives the opposite cost difference. Across both sales total profit is £640 less £440, or £200, before other expenses and tax. With continuing purchases the timing difference can persist. Falling prices can reverse the ranking.

If a US subsidiary reports the last row locally and its IFRS group requires the first, the consolidation team debits stock £40 and credits cost of sales £40 for this batch before tax and any internal trading adjustments. This assumes no opening difference. With opening differences reconcile the movement as well as the closing balance.

Retest the original Harbour facts with both pumps at £200. Every formula gives £200 of stock and £200 expense. The absence of a numerical difference in one year cannot establish the use of identical policies.

Next ask whether the **assigned cost** can be recovered. Suppose the unsold pump's net realisable value falls to £210. On FIFO the £240 carrying cost needs a £30 write-down under IAS 2. On weighted average £220 needs £10. Under FRS 102 compare cost with the estimated selling price less costs to complete and sell.

Under US Topic 330, inventory measured using FIFO or average cost generally follows a lower-of-cost-and-net-realisable-value test. Inventory using LIFO or the retail inventory method retains a lower-of-cost-or-market test. See [FASB Accounting Standards Update 2015-11, paragraphs 330-10-35-1A–1C](https://storage.fasb.org/ASU_2015-11.pdf#page=10). Market in that test requires replacement cost subject to upper and lower bounds. The single £210 observation cannot settle the LIFO test.

A vehicle lease provides a second comparison. Use the same identified vehicle, two £5,500 year-end payments, and 10% rate. Assume the rate is appropriate under each basis, the vehicle is valuable, and no exemption applies. Under IFRS 16 the initial liability is about £9,545. Under revised FRS 102 Section 20, applying to periods beginning on or after 1 January 2026 unless adopted earlier, the lessee also generally brings a right-of-use asset and lease liability onto the balance sheet. The same stipulated inputs give the same initial arithmetic here.

Check the exemptions, rate choice, and transition before assuming identical figures elsewhere. For example, paragraph 20.49 of the [FRC's periodic review amendments](https://media.frc.org.uk/documents/Amendments_to_FRS_102_and_other_FRSs_REDACTED.pdf#page=106) permits an obtainable borrowing rate alternative in specified circumstances.

Both calculations in this simple case give first-year depreciation and interest of about £5,727 in total. Previously, a qualifying operating lease under the earlier FRS 102 treatment could have shown a level £5,500 rent charge. Compare the transition note and the comparative basis. A rise in reported debt accompanied by lower rent and higher depreciation could reflect adoption with no new vehicle.

US Topic 842 retains a lessee distinction between operating and finance leases. Suppose the vehicle has ten years of economic life, a fair value of £40,000, no transfer or purchase option, and alternative uses for the supplier. Assume the facts support US operating lease classification. The lessee still recognises a right-of-use asset and liability here. A single level lease expense gives £5,500 each year. In year one, after £954.55 of liability accretion, the operating lease asset falls by £4,545.45 to produce that single charge.

A US finance lease instead generally separates amortisation and interest. The [FASB review of Topic 842](https://storage.fasb.org/PIR%20Report_Leases.pdf#page=30) compares the models. The same signed cash payments can therefore coexist with different first-year expenses even where the opening liabilities agree.

For a final comparison, return to revenue. Revised Section 23 of FRS 102 asks what performance obligations a contract with a customer creates. For Beacon's uncomplicated single promise the service pattern still points to £100 per month. If a separate promise was previously overlooked, revisit the allocation. The [FRC's June 2026 explanation](https://www.frc.org.uk/docs/9461/html/) identifies changes readers should investigate.

### Consolidating a Parent and Its Subsidiary {#from-a-parent-to-a-group}

Imagine a separate extension in which Harbour owns all the ordinary shares of an overseas retailer. Harbour appoints its governing board, directs buying and pricing through present substantive rights, and shares in the profits and losses. It can use that power to affect its returns. These facts establish **control**.

Under [IFRS 10, paragraphs 5–9 and B86–B93](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-10-consolidated-financial-statements/), a parent within the consolidation requirement presents the controlled businesses as one economic entity. The retailer is its subsidiary. Inspect decision rights, contractual arrangements, and exposure to variable returns where the votes alone do not settle the question.

In separate accounts Harbour can show an investment in the retailer. In the group the reader wants to see the resources and obligations behind that investment. Adding both the parent's investment and the subsidiary's net assets would count the same underlying interest twice. [IAS 27, paragraph 10](https://www.ifrs.org/issued-standards/list-of-standards/ias-27-separate-financial-statements/) allows specified approaches for investments in separate financial statements. Check which the parent uses before comparing carrying amounts.

Suppose Harbour buys the whole of an existing business for £50,000 cash. Identifiable assets measured on the applicable acquisition basis are £72,000 and liabilities £30,000. With no prior holding, outside owners, deferred consideration, tax complications, or other adjustments, the net assets acquired are £42,000. The remaining £8,000 is **goodwill**.

A simplified consolidation worksheet replaces the £50,000 investment with £72,000 assets, £30,000 liabilities, and £8,000 goodwill. Subtract the £30,000 liabilities from £72,000 assets plus £8,000 goodwill. The £50,000 result exactly replaces the investment removed from the worksheet.

Compared with the parent's separate balance sheet, total assets rise by £30,000 and liabilities rise by the same amount. Group equity is unchanged. Adding the subsidiary's acquisition-date equity to group retained earnings would count the underlying interest twice.

Why inspect the asset list before accepting goodwill? Suppose a separately identifiable customer relationship worth £3,000 was omitted from those assets. Ignoring tax effects here, recognising it increases identifiable net assets to £45,000 and reduces goodwill to £5,000.

A finite-lived relationship then gives rise to amortisation, whereas goodwill under IFRS is subject to at least annual impairment testing. Identifying the assets changes subsequent reported earnings even with the same cheque to the seller. [IFRS 3, paragraphs 4–19 and 32–36](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-3-business-combinations/) explains acquisition accounting. Establish that what was purchased is a business before using this reasoning for a collection of assets.

Now follow trading after acquisition. Both companies close on the same date, and the following amounts have already been converted to pounds on a consistent basis. Harbour buys two pumps from outsiders for £200 each and sells them to its retailer for £300 each on credit. The retailer sells one to an independent buyer for £350. The other remains on its shelf. The £600 internal invoice is unpaid. Ignore tax and currency movements in this worksheet.

Before doing any consolidation arithmetic, draw a boundary around both businesses. Outsiders supplied two pumps for £400. One pump crossed out again for £350. One remains at its original £200 cost. That gives the target group sale of £350, cost of sales of £200, and gross profit of £150. If a worksheet produces a different answer, use this outside view to investigate it.

Here are the separate returns and the corrected group amounts. All entries are pounds and expenses are shown as positive amounts.

| Trading item | Harbour | Retailer | Sum | Group |
|---|---:|---:|---:|---:|
| Sales | 600 | 350 | 950 | 350 |
| Cost of sales | 400 | 300 | 700 | 200 |
| Gross profit | 200 | 50 | 250 | 150 |
| Closing stock | 0 | 300 | 300 | 200 |
| Internal receivable | 600 | 0 | 600 | 0 |
| Internal payable | 0 | 600 | 600 | 0 |

First match the internal invoice, the delivery date, and both parties' balances. Debit the internal payable £600 and credit the internal receivable £600. The group cannot collect £600 from itself. The legal companies still have to settle with one another. Keep the entries in the consolidation worksheet.

The next adjustment is less obvious. Why credit cost of sales for a £600 internal purchase when the retailer has charged only £300 to expense? Rebuild the combined £700 cost of sales from purchases and closing stock. There was no opening stock in this example.

1. **Combine the records.** Harbour bought £400 of pumps from outsiders. The retailer bought £600 from Harbour. Deduct the £300 still on the retailer's shelf from the combined £1,000 purchases and you get £700 of cost of sales.
2. **Remove the internal trade.** Debit sales £600 and credit cost of sales £600. Only the £400 outside purchase remains, but the worksheet still deducts £300 of closing stock. This leaves £100 of cost of sales against £350 of sales. Gross profit is still £250 because the two entries reduced sales and expense equally.

The £100 cost of sales is an intermediate result. To see what's still wrong, ask what the group paid an outsider for the pump on the shelf.

The retailer carries that pump at £300. The group paid £200. The £100 difference is **unrealised profit** from a sale to Harbour's own subsidiary. Debit cost of sales £100 and credit stock £100 to remove it. With closing stock now at £200, the £400 outside purchase less £200 still on the shelf gives £200 of group cost of sales.

Cross-check group margin by adding the two separate profits, £200 and £50, then deducting the £100 previously included in stock. The £150 result agrees with the outside view.

What if both pumps had gone to independent customers at £350 each before the close?

Internal sales and balances still need elimination, but there is no closing profit in stock. The group earns £700 less £400, or £300. If neither pump had left, remove £200 of unrealised profit and report £400 stock with no external margin.

In a later period when the second pump leaves, bring forward the earlier stock adjustment through opening equity and release it through cost of sales. Otherwise the retailer's £300 cost would depress the later group result by £100.

Change ownership to 80% with the same control. Combining only 80% of each sale and obligation would hide resources and claims in a controlled company. Consolidate the whole subsidiary and identify the **non-controlling interest**, the equity attributable to other owners, separately.

In a clean example with £1,000 subsidiary profit after relevant adjustments and equal ordinary rights, £200 belongs to outside holders. Check which company made any internal profit before allocating adjustments. A parent's downward sale and a subsidiary's upward sale can affect that allocation differently.

With a 30% interest, board representation, and participation in policy decisions but no control or joint control, suppose Harbour instead has significant influence. The investee is an **associate**. Under the equity method in [IAS 28, paragraphs 5–10 and 16–18](https://www.ifrs.org/issued-standards/list-of-standards/ias-28-investments-in-associates-and-joint-ventures/), begin with the investment at cost and recognise the investor's share of subsequent results subject to the applicable adjustments.

A £1,000 profit adds £300 to the investment and investor's result. A £100 distribution to Harbour reduces the investment by £100 as cash rises. Recognising another £100 of income would count distributed earnings twice.

The voting percentages in these examples support the stated facts. They cannot replace an examination of actual rights.

### Currency and Overseas Operations

Suppose Harbour buys pumps for €1,000 on credit. Its **functional currency**, the currency of its primary economic environment, is sterling. Quote every rate as pounds for one euro. On delivery €1 buys £0.84. Record inventory and the supplier debt at £840. At the close €1 buys £0.88. How many pounds would it now take to discharge the fixed euro debt?

The answer is £880. The promise remains €1,000, so debit exchange loss £40 and credit payables £40. The historical-cost stock still starts with £840, subject to its own recoverability test. A monetary item entitles or obliges the business to receive or deliver a fixed or determinable number of currency units. Stock is a physical item. Applying the closing rate to both would wrongly put the exchange loss into inventory.

On settlement €1 buys £0.86. Pay £860, debit the £880 liability, and credit an exchange gain £20. Across both periods the net loss is £20. It equals the £860 cash ultimately paid less the £840 original cost. The first period's £40 loss was real exposure at that date even though part reversed before payment. [IAS 21, paragraphs 9–14, 21–28, and 38–41](https://www.ifrs.org/issued-standards/list-of-standards/ias-21-the-effects-of-changes-in-foreign-exchange-rates/) distinguishes these transactions from translating whole financial statements.

Now give the retailer a euro functional currency because it earns and spends locally. The group presents in sterling. Suppose the retailer begins with €10,000 net assets translated at £0.84, earns €1,000 evenly at an average rate approximating transaction dates of £0.86, and pays no dividend. There are no other movements. At the £0.88 closing rate, €11,000 net assets translate to £9,680. Opening net assets were £8,400 and translated profit £860. Where does the remaining £420 go?

Break it into £400 on the opening €10,000 as the rate moves by £0.04, and £20 on the €1,000 profit as it moves from the average to the closing rate. This **translation difference** goes through other comprehensive income in this simple foreign operation example. Opening £8,400 plus £860 profit plus £420 translation equals closing £9,680. Nobody sent a £420 bank transfer. If exchange rates fluctuate sharply or a large transaction happens on one date, an annual average can misrepresent the actual rates.

Try reading a growth claim with the same discipline. Sales of €10,000 in each of two years translate at average rates of £0.84 and £0.88 to £8,400 and £8,800. Sterling growth is about 4.76% even though the local price and quantity could be unchanged. Recalculate both at £0.88 and the increase disappears.

For a published constant-currency measure check the rate convention, acquisitions, disposals, and periods included. Hedging arrangements and highly inflationary economies need separate analysis. A report that provides a translation effect on group revenue has not necessarily supplied the translation effect on every balance sheet line.

Take those checks into [Bunzl's annual report](#reading-a-published-annual-report). This time you can see both the parent's accounts and the group's. Which set would you use to decide how much credit to offer a particular customer?

## Reading a Published Annual Report

Bunzl plc, a distribution group, reports cash conversion of 95% for 2025 against 93% for 2024. You are reviewing an application for more supplier credit. Has the business generated more operating cash? Has it collected more promptly from customers? Decide what evidence would justify extending the credit limit. The answers require different parts of the report.

Use the [Bunzl plc Annual Report 2025](https://www.bunzl.com/media/5msdlthc/bunzl-annual-report-2025.pdf) for the year ended 31 December 2025. All page references below are printed page numbers. The PDF viewer counts two extra pages at the front. Figures are in millions of pounds unless labelled otherwise, and the 2024 comparative comes from the same report.

The credit request is fictional. The investigation uses published figures and has no access to the group's private invoices, bank records, or forecasts.

### Finding the Relevant Statements

Begin at the signatures. The [consolidated balance sheet on page 137](https://www.bunzl.com/media/5msdlthc/bunzl-annual-report-2025.pdf#page=139) records board approval on 2 March 2026 and identifies the consolidated statements on pages 136–177. Find the separate company balance sheet on page 178. The same directors approved both on the same day. One covers a group of businesses. The other covers the legal parent.

Try a quick check before copying any figure. The group has £8,572.2 million of assets, including £1,682.6 million of inventory. The parent has £2,256.3 million of assets, including £767.2 million of investments, and no separate inventory line. Those investments are a clue to what the parent does. The company's policy on page 180 carries interests in subsidiaries at cost subject to impairment. Adding parent investments to consolidated assets would reintroduce a figure removed in preparing the group accounts.

Read [group Note 1, page 141](https://www.bunzl.com/media/5msdlthc/bunzl-annual-report-2025.pdf#page=143) and [company Note 1, page 180](https://www.bunzl.com/media/5msdlthc/bunzl-annual-report-2025.pdf#page=182). The group states compliance with UK-adopted international accounting standards and IFRS as issued by the IASB. The company applies FRS 101 and the applicable Companies Act requirements. Its note identifies exemptions including the cash flow statement and related notes.

A search for "Note 1" can land in either set of accounts. Record the entity beside the note number.

For a supplier, the relevant debtor might be a trading subsidiary. Ask for the legal name on the purchase agreement and any parent guarantee. Healthy group cash generation is useful evidence of overall financial strength. It cannot establish that the party signing the order can draw on the parent's funds or that you can enforce payment against another group member.

Here is a working index for the investigation. Use each cross-reference to check a number or an assertion in the previous column.

| Question | Start on page | Follow through to |
|---|---:|---|
| Whose performance? | 136 | Group policies on 141–146 |
| Which balances changed? | 137 | Notes 14–18 on 161–167 |
| Where did profit go? | 138 | Comprehensive income on 136 and financing on 140 |
| What does management mean by conversion? | 32 | Page 140 and Note 3 on 147–149 |
| Which businesses contributed? | 150 | Segments on 150–151 and acquisitions on 154–157 |
| What did the auditors examine? | 185 | Matters and conclusions on 186–190 |

Read the [independent auditors' report on pages 185–190](https://www.bunzl.com/media/5msdlthc/bunzl-annual-report-2025.pdf#page=187) before treating the narrative as evidence. PricewaterhouseCoopers LLP gives an unmodified opinion covering the identified group and company financial statements, including whether they give a true and fair view on the stated bases. Page 185 separately addresses the group's compliance with IFRS as issued by the IASB. The report is signed on 2 March 2026.

Management prepares the statements and makes the estimates. The auditors obtain reasonable assurance about material misstatement from fraud or error. This is a high level of assurance with residual risk.

What might that mean in practice? Pages 186–188 describe scope and materiality, including £39 million overall group materiality. That amount helps the auditors plan and evaluate their work alongside qualitative considerations. It cannot tell a supplier to ignore an unpaid invoice below £39 million. The supplier could be ruined by a default too small to change a group shareholder's reading of these statements.

The auditors identify valuation of intangible assets acquired in business combinations as a **key audit matter**. Open [Note 9 on page 155](https://www.bunzl.com/media/5msdlthc/bunzl-annual-report-2025.pdf#page=157). The provisional allocation for 2025 shows £49.5 million of customer and supplier relationships, £3.9 million of brands, £53.3 million total net identifiable assets after the other assets and liabilities, and £50.9 million goodwill.

Check that £53.3 million plus £50.9 million gives £104.2 million consideration. The first two intangibles are already inside the £53.3 million. Counting them again would overstate what was acquired.

Why would this matter to a credit analyst? Assigning value between relationships and goodwill affects later amortisation and impairment. Management's adjusted results exclude some of those charges. Read the audit work on the acquisition approach and consideration alongside the allocation and the note that these values remain provisional. A key audit matter explains an area of particular significance in the audit. It gives neither a separate opinion on that amount nor a declaration that the estimate is wrong.

On page 188 the auditors report their going concern work, including scrutiny of forecast headroom and downside assumptions. They identified no material uncertainty of the kind described for at least twelve months from authorisation. That assessment cannot guarantee payment throughout the period.

Pages 188–189 explain how they read other annual-report information for material inconsistency and give specified further opinions, including on the consistency of the strategic and directors' reports with the financial statements. The opinion on the financial statements does not extend wholesale to management commentary.

For the applicable period see the [FRC's description of audit responsibilities](https://www.frc.org.uk/library/standards-codes-policy/audit-assurance-and-ethics/auditors-responsibilities-for-the-audit/) and the International Standards on Auditing (UK) on forming an opinion, key audit matters, going concern, and other information, respectively ISA (UK) 700, 701, 570, and 720. Select the requirements by the financial period under audit.

### Operating Profit, Earnings per Share, and Cash Conversion {#testing-managements-explanation}

Bunzl's cash conversion percentage compares cash with profit. Before you judge the percentage, find out which costs the company has taken out of each figure. Start with operating profit and follow it in two directions. How much belongs to ordinary shareholders after financing and tax? How much cash did the business generate?

#### Reconciling the Operating Margins

Start with profit. On [page 136](https://www.bunzl.com/media/5msdlthc/bunzl-annual-report-2025.pdf#page=138) 2025 group revenue is £11,845.4 million and operating profit is £735.3 million. Divide the second by the first. The margin is 6.21%. Yet the group total on page 150 shows an operating margin of 7.7%. Before assuming a transcription error, check what the numerator means.

[Note 3, pages 147–149](https://www.bunzl.com/media/5msdlthc/bunzl-annual-report-2025.pdf#page=149), defines the company's **alternative performance measures** (APMs) and reconciles the profit figures. Bunzl uses adjusted operating profit for its named margin. The reconciliation on page 149 works from adjusted to statutory figures. To start at statutory profit, reverse the adjustments. Removing an expense increases adjusted profit. Removing a credit reduces it.

| Operating performance, £m except margins | 2025 | 2024 |
|---|---:|---:|
| Revenue | 11,845.4 | 11,776.4 |
| Statutory operating profit | 735.3 | 799.3 |
| Add amortisation excluding software | 151.5 | 148.3 |
| Add acquisition items in operating profit | 23.5 | 31.7 |
| Remove pension credit | 0.0 | −3.2 |
| Adjusted operating profit | 910.3 | 976.1 |
| Statutory operating profit over revenue | 6.21% | 6.79% |
| Adjusted operating profit over revenue | 7.68% | 8.29% |

The reconciliation explains the displayed 7.7% after rounding. Both margins declined despite a £69.0 million rise in reported sales. The adjustment changes the level by about 1.48 percentage points in 2025.

Amortisation excluding software appears in both years. An analyst interested in current operations may want to see results before this allocation of acquisition cost. An analyst assessing how much the group spends to sustain its earnings should investigate the cost and recurrence of acquisitions. The label "adjusted" cannot settle that judgement.

Check the region totals using [Note 4, page 150](https://www.bunzl.com/media/5msdlthc/bunzl-annual-report-2025.pdf#page=152). The board reviews four geographical business areas. Add £440.5 million for North America, £204.7 million for Continental Europe, £153.1 million for UK & Ireland, and £145.3 million for the Rest of the World. The sum is £943.6 million. Deduct £33.3 million corporate cost to recover £910.3 million.

A comparison that adds profitable areas and omits the corporate column overstates performance. [IFRS 8](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-8-operating-segments/) directs attention to the information reviewed by the chief operating decision maker and its reconciliation with the entity's totals.

North America's adjusted operating profit fell from £515.6 million to £440.5 million. That £75.1 million decline exceeds the £65.8 million group decline. It follows that the other areas and corporate costs together offset £9.3 million.

Check the region's sales too. £440.5 million on £6,276.7 million gives 7.02% against £515.6 million on £6,568.1 million, or 7.85%. Both sterling sales and adjusted margin declined. To separate local pricing, volume, acquired businesses, and exchange rates, seek a like-for-like analysis before assigning a cause.

Now try the same test where profit increased. UK & Ireland adjusted operating profit rose from £135.1 million to £153.1 million. Did margin improve? Try the calculation with 2024 revenue of £1,625.8 million and 2025 revenue of £1,883.6 million before consulting the printed margins.

The ratio fell from 8.31% to 8.13%. The area produced £18.0 million more adjusted profit on £257.8 million more sales. That additional profit was insufficient to sustain the earlier percentage. Acquired business, changes in mix, and local performance merit investigation. The segment totals alone cannot identify how much cash those customers supplied.

#### Shareholders' Earnings and Changes in Equity

Can you trace operating profit to what belongs to ordinary shareholders?

From £735.3 million add £54.6 million finance income, deduct £181.3 million finance expense, and add £11.9 million on disposal of businesses. Profit before tax is £620.5 million. Deduct £160.7 million tax expense to get £459.8 million. Of that, £0.6 million belongs to non-controlling interests. Use £459.2 million for the parent's equity holders.

[Earnings per share in Note 8, page 154](https://www.bunzl.com/media/5msdlthc/bunzl-annual-report-2025.pdf#page=156), uses a weighted average 324.6 million ordinary shares. Each share counts for the part of the year it was outstanding. A share bought back halfway through the year still counts for its first half. Dividing 459.2 by 324.6 cancels the millions and gives about £1.4147, or 141.5p rounded. This is **basic earnings per share** (EPS).

Employee plans add a dilutive 1.4 million potential shares here. Using 326.0 million gives 140.9p diluted EPS. In other cases the numerator may change as well. See [IAS 33, paragraphs 10–29 and 30–43](https://www.ifrs.org/issued-standards/list-of-standards/ias-33-earnings-per-share/).

Now inspect the reported 179.3p adjusted EPS. The numerator is adjusted profit attributable to the owners of £581.9 million. Starting at £459.2 million, add £151.5 million amortisation excluding software and £27.0 million acquisition items, subtract £11.9 million disposal profit and £43.9 million tax credit on adjustments.

The £27.0 million includes £3.5 million in finance expense alongside the £23.5 million operating adjustment. Dividing the resulting £581.9 million by 324.6 million recovers 179.3p. Using adjusted operating profit instead would skip finance, tax, and attribution to owners.

Follow group profit into equity as another check. On page 136 other comprehensive expense of £40.1 million, including £31.8 million foreign operation translation losses, reduces £459.8 million profit to £419.7 million total comprehensive income. On [page 138](https://www.bunzl.com/media/5msdlthc/bunzl-annual-report-2025.pdf#page=140), group equity nevertheless rose by only £2.1 million, from £2,790.7 million to £2,792.8 million. Where did the rest go?

Trace the other movements down the final column. Work in millions of pounds and keep a running total.

1. Start with £419.7 million of total comprehensive income. Deduct £242.2 million of dividends, £151.5 million for shares bought for cancellation, and £38.8 million for employee trust shares. The running total is now minus £12.8 million.
2. Add £0.6 million from the cash flow hedge reserve transfer to inventory, £11.2 million of hyperinflation adjustments, and £3.5 million from a share issue. Deduct £0.4 million of share-based payments net of tax. These four effects together add £14.9 million.

The £14.9 million more than offsets the £12.8 million reduction. That leaves exactly the £2.1 million increase in equity.

Check the £151.5 million equity reduction for shares bought for cancellation against the £204.8 million cash outflow for own shares on page 140. Which year bears each amount?

[Note 21, page 169](https://www.bunzl.com/media/5msdlthc/bunzl-annual-report-2025.pdf#page=171), gives a starting point for both calculations. Bunzl paid £201.5 million including costs for shares repurchased and cancelled during 2025.

- **Equity.** Deduct £50.0 million already recognised in equity for purchases committed to at the end of 2024. The reduction for 2025 is £151.5 million.
- **Cash.** Start again with £201.5 million. Add £3.3 million paid in 2025 to settle outstanding payments from the 2024 programme. That gives £204.8 million.

The £53.3 million difference includes two distinct timing effects. Charging the full cash payment against 2025 equity would count earlier commitments again. Keep the £53.3 million in view when you reach the working capital calculation.

#### From Operating Profit to Cash Conversion

Return now to the supplier's question. On [page 140](https://www.bunzl.com/media/5msdlthc/bunzl-annual-report-2025.pdf#page=142) the left-hand operating reconciliation and the right-hand APM table share a starting amount for the two cash calculations. First get to that point. [Note 30, page 177](https://www.bunzl.com/media/5msdlthc/bunzl-annual-report-2025.pdf#page=179), supplies the supporting movements.

| From adjusted profit to cash, £m | 2025 | 2024 |
|---|---:|---:|
| Adjusted operating profit | 910.3 | 976.1 |
| Depreciation and software amortisation | 253.2 | 235.8 |
| Other non-cash adjustments | 3.1 | 18.6 |
| Working capital cash effect | −30.5 | −97.1 |
| Cash generated before acquisition items | 1,136.1 | 1,133.4 |

Why is the first add-back £253.2 million without another £151.5 million? We already removed amortisation excluding software when constructing adjusted operating profit. Adding it again would duplicate the adjustment. The £253.2 million includes £197.8 million right-of-use depreciation and £55.4 million other depreciation and software amortisation. Keep the lease amount visible. We will need it again.

Now follow each cash definition separately. Start twice at the same subtotal in each year. Add the signed rows in the chosen block only.

| Cash calculation, £m | 2025 | 2024 |
|---|---:|---:|
| Common starting subtotal | 1,136.1 | 1,133.4 |
| Acquisition-related operating payments | −43.4 | −42.0 |
| Income tax paid | −179.7 | −180.5 |
| **Statutory operating inflow** | **913.0** | **910.9** |
| Restart at common subtotal | 1,136.1 | 1,133.4 |
| Equipment, property, and software purchases | −71.5 | −54.4 |
| Related sales proceeds | 2.7 | 17.2 |
| Lease payments including interest | −232.7 | −216.7 |
| **Bunzl operating cash flow** | **834.6** | **879.5** |

The statutory operating inflow rose £2.1 million. Bunzl's own operating cash flow fell £44.9 million.

In the statutory statement, the asset purchases and proceeds are investing flows, while £192.1 million lease principal and £40.6 million lease interest appear in financing in 2025. Their sum supplies the £232.7 million deduction in the company measure. Bunzl's APM takes cash before acquisition-related operating payments and income tax and charges the investment and lease cash flows shown. Neither result can be compared uncritically with Harbour's £16,700 operating outflow.

Test the explanation in [management's review on page 32](https://www.bunzl.com/media/5msdlthc/bunzl-annual-report-2025.pdf#page=34). Net capital expenditure rose from £37.2 million to £68.8 million. That uses £31.6 million more. Lease payments consumed another £16.0 million compared with 2024. The common starting amount improved by £2.7 million.

Combine £2.7 million less £31.6 million less £16.0 million and the £44.9 million fall is fully explained at this level. You can corroborate the numerical account of the decline. The return the new projects will earn is a separate question.

A colleague now divides £834.6 million by £910.3 million, gets 91.68%, and suggests that the published 95% is wrong. Before reading on, use the definition in Note 3 and the two lease entries on page 140. Which cost is already included in adjusted operating profit? Which cost was actually deducted in calculating the cash numerator?

Adjusted operating profit bears depreciation of the leased rights. The company wants a denominator that substitutes the lease payments for that depreciation. Add back £197.8 million and subtract £232.7 million. This gives **lease-adjusted operating profit** of £875.4 million. Divide £834.6 million by £875.4 million and multiply by 100. The result is 95.34%, displayed as 95%. The colleague used a recognisable subtotal from the correct year with the wrong cost basis.

Try the comparative without using the published percentage. Take £976.1 million, add £186.1 million depreciation of leased rights, and deduct £216.7 million payments.

This gives £945.5 million. Divide £879.5 million by that amount to get 93.02%. The cash numerator fell by about 5.1%, but the denominator fell by about 7.4%. A smaller amount of cash divided by a proportionately smaller amount of profit gives a higher conversion percentage.

### What Would Change Your Conclusion?

You can now reproduce the 95% figure. Before increasing a credit limit, you still need to know why the cash position changed and whether the business that will owe you money can pay on time. Start by testing the strongest claim made for the improvement.

#### Are Customers Paying More Promptly?

A sales director argues that 95% conversion proves faster customer collections. Find a more direct test. [Notes 14–16 on pages 161–162](https://www.bunzl.com/media/5msdlthc/bunzl-annual-report-2025.pdf#page=163) let you separate stock, trade debts, and other receivables. [Note 2 on pages 142–145](https://www.bunzl.com/media/5msdlthc/bunzl-annual-report-2025.pdf#page=144) explains delivery, inventory cost, and credit loss policies. Check scope before calculating changes. Supplier rebates accrued but outstanding, for instance, can appear in other receivables. They tell you little about how quickly customers pay.

Begin with stock. Bunzl uses FIFO, including relevant inbound costs and taking account of supplier volume rebates, with a net realisable value test. Reported goods for resale fell from £1,760.9 million to £1,682.6 million, a reduction of £78.3 million. Note 15 separately identifies £10.0 million written off directly during 2025 and year-end inventory provisions of £145.3 million. A reduction in book value can reflect quantities, cost, damage, or changing estimates. Do not treat every pound of falling inventory as a pound received at the bank.

Now open the £1,729.4 million receivables line. It includes £1,354.7 million trade receivables, £91.6 million prepayments, and £283.1 million other receivables. Those three add to the face amount. The previous year's £1,634.1 million included £1,284.5 million trade receivables. The combined line rose £95.3 million. The customer component rose £70.2 million. A collections calculation using the full £1,729.4 million would include advance payments for services.

Go one level deeper. Use Note 16 to test whether the increase is concentrated among overdue accounts. The table below regroups the disclosed ageing by adding all overdue bands and retaining the oldest band separately for inspection. The last row is a subset of overdue balances.

| Trade receivables, £m | 2025 | 2024 |
|---|---:|---:|
| Gross within terms | 1,189.4 | 1,106.3 |
| Gross overdue, all bands | 208.4 | 217.8 |
| Gross total | 1,397.8 | 1,324.1 |
| Less total provision | 43.1 | 39.6 |
| Net trade receivables | 1,354.7 | 1,284.5 |
| Of gross overdue, over 90 days | 28.6 | 26.3 |

The current gross amount rose £83.1 million and total overdue fell £9.4 million. Together those explain the £73.7 million gross increase. The provision grew £3.5 million, leaving the £70.2 million net increase.

So an initial suspicion that all the extra debt arose from late payment fails. Equally, overdue amounts beyond 90 days rose £2.3 million. A smaller overdue total can coexist with more in the oldest band.

Rebuild the provision too. From £39.6 million add £1.8 million on acquisitions and £5.9 million charged, deduct £3.4 million released and £1.5 million utilised, and add £0.7 million translation. You reach £43.1 million. Note 16 includes credit notes to be issued as well as expected credit losses. Treating the £3.5 million increase as the year's bad-debt expense would miss both that scope difference and the other movements.

#### Working Capital in the Balance Sheet and Cash Flows

Can we recover the cash absorbed by working capital from two consecutive balance sheets?

Note 14 starts with inventories and trade and other receivables, deducts current trade and other payables, and adjusts for non-trading items. For 2025 that gives 1,682.6 + 1,729.4 − 2,108.4 − 15.5 = 1,288.1 in £m. For 2024 the non-trading adjustment adds £21.3 million, giving £1,210.2 million. The £77.9 million increase looks like an outflow of that amount. Compare the actual cash calculation in Note 30.

| Working capital cash effects, £m | 2025 | 2024 |
|---|---:|---:|
| Inventory | +48.4 | −94.3 |
| Trade and other receivables | −72.0 | +0.7 |
| Trade and other payables | −6.9 | −3.5 |
| Net cash effect | −30.5 | −97.1 |

The £30.5 million use of cash differs by £47.4 million from the £77.9 million implied by the two closing balances. Note 14 explains that the cash movements exclude foreign exchange, acquisitions, and disposals. Buying a business can bring in a customer debt even though the group made no corresponding credit sale in its operating period. Translation can alter the sterling equivalent of unchanged local debt. A disposal can remove stock without an ordinary customer purchase.

The [financial review on printed page 33](https://www.bunzl.com/media/5msdlthc/bunzl-annual-report-2025.pdf#page=35) gives four main reasons for the change. Start with the £30.5 million underlying increase. Add £53.3 million for the settlement of share-buyback commitments and £15.5 million from acquisitions. Deduct £20.7 million for currency translation.

Why does *paying* the £53.3 million increase working capital? Bunzl had already recorded a liability for those commitments at the end of 2024. Paying it reduces both cash and the amount owed. Note 14's calculation leaves out cash but deducts the payable. Once the payable disappears, there is £53.3 million less to deduct. The payment itself belongs in financing cash flows. Including it in operating cash as well would count it twice.

The four movements sum to £78.6 million, £0.7 million above the £77.9 million change from the rounded closing balances. The report describes the main components and leaves that residual unexplained in this passage. Do not assign it to currency or rounding without evidence.

For a different view, Note 9 shows acquisitions bringing in £11.3 million inventory, £29.2 million trade and other receivables, and £13.1 million trade and other payables at provisional values. Their simple net is £27.4 million. This table does not establish that every balance matches Note 14's trading boundary. It cannot replace the £15.5 million acquisition component in the financial review without reconciling the two scopes.

Compare the cash movements year by year. The inventory effect improved £142.7 million, receivables deteriorated £72.7 million, and payables deteriorated £3.4 million. Together they explain £66.6 million less cash absorbed by working capital. In this comparison inventory did the work.

The receivables cash movement includes more than customer debts and depends on sales as well as collections. To test collection speed directly, request credit sales, invoice dates, terms, cash applied, and subsequent receipts for comparable businesses in local currency.

#### Payment Capacity and the Credit Decision

Finish with payment capacity. On page 137 cash and equivalents are £540.1 million and bank overdrafts £212.6 million. Subtract the overdrafts and the £327.5 million difference agrees with the cash flow statement.

Check the policy before repeating this subtraction for another company. Under [IAS 7, paragraph 8, as explained by the IFRS Interpretations Committee](https://www.ifrs.org/news-and-events/updates/ifric/2018/ifric-update-june-2018/), an overdraft belongs in cash and cash equivalents only when it is repayable on demand and integral to the company's cash management. Other bank borrowing generally belongs in financing.

Can you recover £327.5 million from the year's cash flows? Start with opening net cash and equivalents of £445.0 million on page 140. Add £913.0 million operating inflow and deduct investing and financing outflows of £119.4 million and £901.9 million. Cash flows alone reduced the balance by £108.3 million to £336.7 million. Deduct £9.2 million for currency translation to reach £327.5 million. The final adjustment reflects exchange-rate effects on the sterling value of cash, cash equivalents, and overdrafts.

[Note 18, pages 162–164](https://www.bunzl.com/media/5msdlthc/bunzl-annual-report-2025.pdf#page=164), reports £1,250.0 million undrawn committed facilities at year end expiring after two years. The 2025 contractual maturity table includes £221.3 million lease payments and £2,061.2 million trade and other payable cash outflows within one year.

These are undiscounted contractual flows. The lease figure includes interest and need not equal the £187.0 million current lease liability. See [IFRS 7, paragraph 39](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-7-financial-instruments-disclosures/) for the purpose of maturity and liquidity disclosures. An annual bucket still cannot show the lowest daily cash balance or the legal entity that can draw each facility.

The group reports covenant net debt of 1.8 times earnings before interest, tax, depreciation, and amortisation (EBITDA) against a maximum of 3.5 times under the stated covenant basis, with compliance reported for the year. The adjusted net debt ratio including leases on page 32 is 2.2 times. Check exchange rates, lease treatment, adjustments, and the historical accounting basis specified in Note 18 before using one for the other. The difference between a reported ratio and its limit cannot simply be converted into cash available to a particular subsidiary.

Draft your own note to the credit manager before reading on. Would you raise the limit, leave it unchanged, or reduce it? Cite the figures that support your decision and name the evidence that would change your mind.

A defensible credit decision memo could read as follows.

> Keep the existing limit pending evidence about the contracting company. Group cash conversion improved to 95% as the profit denominator fell faster than Bunzl's cash measure. Statutory operating inflow rose £2.1 million. The improvement in the working capital cash comparison came from inventory. Gross overdue trade debts fell overall but the oldest band increased. Obtain the debtor's recent payment record, subsequent collections, dated cash forecast, and evidence of access to group support before increasing exposure.

Another supplier could choose a different limit with stronger security or a different tolerance for loss. The important distinction is between a conclusion the figures support and a question that still requires evidence. With Harbour you could follow J17 to the remittance. With Bunzl you can reconstruct the published measures, see where the comparison changes, and specify which records would settle the remaining question. Knowing where the evidence ends is part of reading the accounts.

## Further Reading and Glossary

Use this section when an unfamiliar report sends you back to a rule or a term. Begin with the report's own definitions and year. A standard explains the requirements, a policy note identifies the company's choices, and an individual transaction still needs evidence.

### Finding a Rule or a Report

For an unfamiliar recognition question, the [IFRS Conceptual Framework](https://www.ifrs.org/issued-standards/list-of-standards/conceptual-framework/) explains what the statements aim to represent. Then find the specific standard. For example, read IAS 2 for the cost and recoverability of a pump and IFRS 15 for when the buyer gains control. The Framework alone cannot decide which transfer date the contract establishes.

For a cross-border comparison, use the [IFRS Foundation's jurisdiction profiles](https://www.ifrs.org/use-around-the-world/use-of-ifrs-standards-by-jurisdiction/) to locate the relevant authorities. Verify the framework and effective period with the local source. The [EU's adopted standards compilation of 8 March 2026](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02023R1803-20260308) gives a dated text for tracing paragraph references. A compilation can include changes with later application dates. Check subsequent amendments and commencement provisions.

For UK and Irish private-company reports, the [FRC's FRS 102 editions and amendments](https://www.frc.org.uk/library/standards-codes-policy/accounting-and-reporting/uk-accounting-standards/frs-102/) let you distinguish an older lease policy from one adopted under the periodic review.

For original filings, match the registration number as well as the name. The [Companies House register guide](https://www.gov.uk/guidance/searching-the-companies-house-register) explains how to retrieve UK filings. In Ireland start with the Companies Registration Office's [Companies Online Registration Environment](https://cro.ie/core/).

For US public filings search [SEC EDGAR](https://www.sec.gov/edgar/search/) for the company and annual report, often Form 10-K for a domestic issuer. Check for an amended filing and compare the reporting dates. A brand on a shopfront may identify several legal companies.

For a second investigation, choose a distributor's two consecutive annual reports. Recompute one year that appears in both, first as the reporting year and then as the comparative. Check for restatement, changes in segments, acquisitions, and altered performance definitions before treating any disagreement as an error.

For a live tax filing, a disputed right, insurance valuation, or a proposed change to a financing agreement, take the contract, calculation, dates, and remaining uncertainty to the appropriate specialist.

### Terms Used in Different Reports

Use the following pairs as search terms. The final column suggests a check before treating two labels as equivalent.

| Term | Also look for | Check in the report |
|---|---|---|
| Balance sheet | Statement of financial position | Group or company, and which date? |
| Income statement | Profit and loss account | Does another statement show other comprehensive income? |
| Revenue | Turnover, sales | Is sales tax excluded? Has service transferred? |
| Inventory | Stock, goods for resale | Which costs and write-downs entered the balance? |
| Cost of sales | Cost of goods sold | Where are freight, shortages, and rebates? |
| Trade receivables | Trade debtors, accounts receivable | Gross or after allowances? Does the line include advances? |
| Trade payables | Trade creditors, accounts payable | Supplier balances alone or other amounts too? |
| Contract liability | Deferred income, unearned revenue | What service remains after the advance? |
| Property, plant, and equipment | Tangible fixed assets | Cost or revaluation, and which useful lives? |
| Owners' equity | Shareholders' funds, net assets | Are outside interests in subsidiaries included? |
| Operating profit | Trading profit, operating result | Which charges has management removed? |
| Operating cash flow | Cash generated from operations | Are tax, interest, investment, or lease payments deducted? |

Some similar terms describe different operations. **Depreciation** allocates the cost of tangible equipment over its use. **Amortisation** performs a similar job for a finite-life intangible, while amortised cost of a loan refers to an effective interest calculation. **Impairment** asks whether the amount still carried can be recovered. The notes tell you which calculation the company has applied.

Likewise, a **provision** for warranty repairs records a liability. A receivables "provision" in a company's note may reduce an asset, as Bunzl's does. A **reserve** within equity can record accumulated translation differences. None of those labels establishes that cash has been put into a separate bank account. Find the line affected, rebuild the movement, and ask what obligation or right remains at the close.
