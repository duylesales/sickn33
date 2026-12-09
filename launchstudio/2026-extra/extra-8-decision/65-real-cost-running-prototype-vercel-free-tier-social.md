StudiePlanner and the free tier that ran out of free, in numbers.

30 beta students
Bram Scholten, a former teacher in Arnhem, built StudiePlanner with Lovable: a study scheduling tool for Dutch university students, deployed on Vercel's Hobby plan. Fast, reliable, and free to run.

480 users in 72 hours
After StudiePlanner was shared in a popular student WhatsApp group ahead of exam season.

Day 4
The serverless function execution limit was exceeded. The homepage still loaded from the CDN, but generating personalised study schedules via the API returned 504 errors.

8 hours
Bram spent debugging what he assumed was a bug in his code. Students assumed the product was broken.

100 GB-hours
Vercel's limit, reached with 20 days still left in the billing cycle.

3 changes from LaunchStudio
1. Migration to a properly configured Vercel Pro account.
2. Optimised serverless settings: fewer cold starts through function bundling, and proper caching headers to cut redundant API calls.
3. A Supabase connection pooler that reduced function execution time per request by 40%.

3 business days, €900
Launch Ready Package, deployment migration, serverless optimisation and caching.

€22/month
Total hosting cost afterwards, well within a student-priced SaaS business model.

1,200+ active users
Handled during the next exam period, with zero serverless-limit outages.

"I didn't realize 'free' had limits until 480 students couldn't generate their study plans during exam week. The fix wasn't expensive - it was €22/month. The damage of not knowing it was needed was a week of angry DMs." - Bram Scholten

Do you know which free-tier limit your app will hit first?

https://launchstudio.eu/en/blog/real-cost-running-prototype-vercel-free-tier

#LaunchStudio #Manifera #VercelLimits #IndieHacker #VibeCoding #SaaSHosting #StartupTech
