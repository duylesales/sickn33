CASE FILE: Forty seconds for the customer paying the most

SUBJECT: Verzuimlijn, an absence-tracking tool for HR departments, built in Bolt by Elif Demir. Most customers: companies of 20 to 60 employees. Comfortably fast for all of them.

TRIGGER: The first enterprise account. 1,400 employees, six years of history.

SYMPTOM: The main overview page took 38 seconds to load and often timed out.

EVIDENCE: Three compounding problems:
- The page fetched all employees, then queried each one's absence records individually: 1,401 queries.
- No pagination, so every employee was returned every time.
- No index on the employee reference in the absence table, so each of those 1,400 queries scanned the whole table.

COLLATERAL: The account degraded the product for everyone, since each page load consumed most of the database's capacity for the better part of a minute.

REMEDY (performance review and optimisation, delivered in 3 business days):
- Two queries fetching employees and their aggregated absence data together.
- Pagination at 50 per page, with search.
- Indexes on the employee reference and date columns.
- Dashboard totals precomputed nightly.

VERDICT: Load time went from 38 seconds to 400 milliseconds. General slowness reported by three smaller customers disappeared at the same time.

STATEMENT: "The customer paying me the most had the worst experience of anyone, and every one of the causes had been in the product since the first week." - Elif Demir

Have you tested your main page with a customer ten times bigger than your average?

https://launchstudio.eu/en/blog/performance-when-your-biggest-customer-arrives

#SaaS #DevOps #Performance #ScaleUp #LaunchStudio #Manifera
