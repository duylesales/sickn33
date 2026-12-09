An AI feature that worked for 15 people and stopped at 230. WoningWijs, before and after.

Viktor de Vries, a real estate consultant in Rotterdam, built WoningWijs with Lovable: a tool using OpenAI's API to generate personalised property summaries for Dutch home buyers from listing data and buyer preferences. With 15 beta users, every summary generated instantly. After he shared it in a Rotterdam housing Facebook group, active users jumped to 230 in a single day.

BEFORE ➜ AFTER

8-12 OpenAI calls per user session (initial summary, regenerations, comparisons) ➜ A request queue batching calls at 40 per minute, well within the tier limit
Hundreds of 429 responses in the Supabase logs by mid-afternoon ➜ No 429-related user-facing errors at 400+ daily active users
Identical listing and preference combinations generated from scratch every time ➜ Response caching, cutting redundant API calls by 60%
A spinner that never resolved, or a raw JSON error in the UI ➜ A "generating your summary - this may take a moment" message with a progress indicator
OpenAI costs scaling with every repeat request ➜ API costs down 55% per month, as a side benefit

OpenAI didn't break. The code just didn't know how to stay inside the rate limit for its tier. Viktor brought WoningWijs to LaunchStudio. Launch Ready Package, rate limit handling, caching and graceful degradation: live in 6 business days, €1,600.

"My AI feature worked perfectly for 15 people. At 230 people, it stopped completely. Not because OpenAI broke - because my code didn't know how to ask politely." - Viktor de Vries

How many AI API calls does one user session in your app make?

https://launchstudio.eu/en/blog/no-code-backend-first-api-rate-limit

#LaunchStudio #Manifera #APIRateLimit #VibeCoding #IndieHacker #ProductionReady #NoCode
