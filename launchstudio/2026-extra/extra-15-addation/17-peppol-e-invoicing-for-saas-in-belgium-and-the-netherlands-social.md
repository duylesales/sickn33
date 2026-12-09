✉️ An open letter to SaaS founders with Belgian customers

Dear founder,

Kevin Peeters lives in Breda and built Praktijkfactuur with Lovable and Supabase: scheduling and billing for independent physiotherapists and small group practices in Flanders and the southern Netherlands. By autumn 2025 he had about 140 practices, two thirds in Belgium.

Then his users started asking one question: can we send Peppol invoices to the companies we bill?

The honest answer was no:
• Invoices were PDFs generated in the browser
• Business recipients' VAT numbers were optional free text
• Credit notes weren't supported
• Totals sometimes differed by one cent from the sum of the lines, because amounts were stored as decimals

If any of that sounds like your app, this is what LaunchStudio did for Kevin in 15 business days (€5,800):
• An access point provider integrated through its API
• The invoice model mapped to Peppol BIS Billing 3.0, with validation and Dutch error messages before sending
• Required VAT and company number fields, plus a Peppol directory lookup showing whether a company can receive e-invoices
• Money migrated to integer cents with consistent VAT rounding
• Structured credit notes
• Delivery and rejection statuses back through verified, idempotent webhooks, visible to users
• Sent UBL files stored for the retention period

Peppol sending went live in mid-December, two weeks before the Belgian mandate applied. In the first quarter of 2026, practices sent around 3,900 Peppol invoices, with a rejection rate below 1%, almost all caused by recipients' incomplete registrations.

"My users were physiotherapists, not accountants. They needed the invoices to just work on 1 January, and they did." - Kevin Peeters

Warm regards,
LaunchStudio

P.S. Several of Kevin's Dutch practices now use Peppol for corporate clients too.

https://launchstudio.eu/en/blog/peppol-e-invoicing-for-saas-in-belgium-and-the-netherlands

#Peppol #EInvoicing #Belgium #SaaS #AIFounder #LaunchStudio #Manifera
