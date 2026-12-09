A letter to the founder storing money as decimal numbers

Dear founder,

One cent can point to a much bigger problem.

Wietse de Groot runs Uurloon, a freelance invoicing tool for Dutch technical contractors, built in Bolt. Amounts were stored as ordinary decimal numbers, and VAT was applied to the invoice total.

A customer's accountant flagged three invoices whose totals were one cent off their bookkeeping. There were two independent causes:
- floating-point amounts accumulated small errors on invoices with many lines,
- VAT was applied to the summed total, while the accountant's software calculated and rounded per line.

A third problem was worse, and had gone unnoticed. Amounts were sent to the payment provider as decimals and converted at the boundary. For two payments, the amount was transmitted wrongly: €14.50 charged instead of €1,450.00. Both had been treated as customer errors and refunded.

And invoices displayed 1,450.00 in the English convention. Two customers had asked whether that meant one thousand four hundred, or one point four.

The fix:
- all amounts migrated to integer cents, with the currency stored alongside,
- per-line VAT calculation and rounding matching Dutch accounting convention,
- one formatting function using Dutch locale conventions,
- a reconciliation of 14 months of invoices, which found 40 with a one-cent discrepancy, reissued with an explanation.

Money handling migration and invoice reconciliation: 4 business days.

"One cent, on three invoices, from an accountant who noticed. It turned out the same underlying problem had also charged someone a hundredth of what they owed." - Wietse de Groot

Count in cents,
The LaunchStudio team

P.S. Does your VAT round per line, the way your customers' accountants do?

https://launchstudio.eu/en/blog/currencies-numbers-and-formats-for-a-european-product

#SaaS #FinTech #Invoicing #IndieHacker #LaunchStudio #Manifera
