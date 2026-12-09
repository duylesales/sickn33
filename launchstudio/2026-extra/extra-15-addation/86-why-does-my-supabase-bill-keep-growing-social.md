How a Supabase bill outgrew the business, and how it came back down.

PHASE ONE: Growth, and a bigger bill
Gijs Kramer built Evenementenhub with Bolt and Supabase: event organisers sell tickets, publish programmes and share photos with attendees. Revenue grew steadily. The Supabase bill grew faster, until it was one of the company's largest costs.

PHASE TWO: The wrong fix
When pages got slow, Gijs upgraded compute. Twice. He started thinking about moving to another provider.

PHASE THREE: The review
Only part of the bill came from production. The organisation also held two old prototypes, a staging project and a demo built for a large customer, all on paid compute, one with point-in-time recovery enabled. In production:
- Event photos served at full size generated most of the egress.
- A request log table written on every page view had grown to tens of gigabytes.
- A realtime subscription on the programme page reconnected on every navigation.
- A failing webhook from the ticketing provider caused thousands of retried function invocations a day.
- Bots created hundreds of fake accounts a week through the open sign-up form.

PHASE FOUR: The cleanup
In 6 business days, for €2,400, LaunchStudio deleted the two prototypes, paused the demo and moved staging to smaller compute without add-ons. Photos were resized into variants and served through a CDN. The request log gave way to the hosting platform's logs, and the old table was archived and dropped. The realtime cleanup was fixed, the webhook handler repaired, and Turnstile added to sign-up, with unconfirmed accounts removed after a week. With slow queries indexed and policies optimised, production went back to a smaller compute size.

PHASE FIVE: The new normal
The monthly Supabase bill fell by roughly 60% while usage kept growing, and pages got faster than before the downgrade. Gijs now reviews the usage page monthly, and he stayed with Supabase.

"I was paying for prototypes I'd forgotten, photos nobody needed at full size and a webhook that kept failing at night." - Gijs Kramer

When did you last open your usage page?

https://launchstudio.eu/en/blog/why-does-my-supabase-bill-keep-growing

#Supabase #CloudCosts #EventTech #FinOps #AIFounder #LaunchStudio #Manifera
