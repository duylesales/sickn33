CASE FILE: A fleet dashboard that showed every driver to everyone

SUBJECT: Priya, a supply chain manager at a mid-size logistics company in Singapore. Built a fleet tracking dashboard in Lovable over one weekend: GPS data from an API, vehicles on an interactive map, delivery time estimates. Her manager approved a pilot with 15 drivers.

INCIDENT (day two of the pilot): The dashboard exposed every driver's live location to every other driver, including drivers from a competing logistics partner sharing the same API.

EVIDENCE:
- No Row Level Security on the Supabase database.
- The Google Maps API key embedded in frontend JavaScript.
- Within 48 hours, the company's API quota was exhausted by unauthorised external requests using the scraped key.

REMEDY (LaunchStudio, seven production gaps closed):
- Environment variables for every API key.
- RLS policies isolating each company's fleet data.
- httpOnly cookie-based authentication with short-lived tokens.
- Rate limiting on API endpoints.
- Error monitoring with Sentry.
- Build optimisation that cut the JavaScript bundle by 72%.
- Uptime monitoring with automated alerts.
€3,200 with the Launch & Grow package plus €49 a month hosting, completed in 8 business days.

OUTCOME: The pilot grew to 45 drivers across three logistics partners. Each partner sees only its own fleet. The dashboard has held 99.8% uptime over three months.

STATEMENT: "The Lovable prototype got us the green light. LaunchStudio made it something we could actually trust with our operations." - Priya

If a stranger scraped your API key today, how long until your quota ran out?

https://launchstudio.eu/en/blog/ai-code-vs-production-code-key-differences

#LaunchStudio #Manifera #AISaaS #TransitioningAIToCod #TechFounders
