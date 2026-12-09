🔍 CASE FILE: The Friday afternoon connection errors

THE APP
Urenregistratie Pro, by Mila Pauwels in Rotterdam. Time tracking and payroll exports for small staffing agencies. Cursor, Next.js on Vercel, Drizzle in server actions, Supabase, plus a Node.js worker generating payroll exports every week.

THE PATTERN
Every Friday afternoon, as agencies exported hours for payroll, the app failed with connection errors.

THE SUSPECTS
1. Drizzle in serverless functions on the direct connection string, so every instance opened its own connections, and Vercel scaled up many instances on Fridays
2. A new Drizzle client created inside each server action
3. An export worker opening a new pool per job and never closing it
4. Long transactions wrapping entire exports, including calls to an external payroll API
5. A BI tool connected directly to production

VERDICT: all five, working together.

THE REMEDY (LaunchStudio, 7 business days, €2,600)
• The app on the Supavisor transaction mode string, Drizzle configured for it, one client per instance
• The worker on one small session mode pool, connections released properly
• External API calls moved outside database transactions
• A separate direct connection for migrations, plus statement timeouts
• A read-only role with limited concurrency for the BI tool
• Connection alerts at 75% of the limit

THE NEXT FRIDAY
Agencies exported around 2,600 timesheets. Peak connections stayed below 40% of the limit. Zero connection errors. The compute upgrade Mila had planned turned out to be unnecessary.

STATEMENT
"I thought I needed a bigger database. I needed my code to stop opening a new door every time someone knocked." - Mila Pauwels

Seeing "too many connections"?

https://launchstudio.eu/en/blog/supabase-connection-pooling-and-limits-explained

#Supabase #Postgres #Serverless #Performance #AIFounder #LaunchStudio #Manifera
