Niamh O'Sullivan was debugging something else entirely.

A former junior developer, based in Dublin, she had built CoachTrail with Cursor: an online coaching and accountability platform for personal trainers. Before launch, she read through what Cursor generated. Sensible file structure, readable functions, proper naming. Nothing alarming.

Then, chasing an unrelated issue, she opened the browser's network tab and looked at the page source. There, in plain text, in publicly served JavaScript, sat a live Stripe secret key.

It had been placed in a frontend configuration file instead of a server-side environment variable. In the code it looked completely ordinary: just a constant, imported like any other. Nothing about it read as wrong. That's why her own review had passed it.

She brought CoachTrail to LaunchStudio immediately. In 6 business days, for €1,450, engineers rotated the exposed key, moved all payment-related secrets behind a server-side proxy layer, and checked the rest of the codebase for the same exposure pattern in other integrations.

What stayed with her wasn't the key itself. It was how normal it looked.

"I'm a developer. I read the code. It still looked fine to me - that's what scared me most." - Niamh O'Sullivan

When did you last read your own app's page source, the way a stranger would?

https://launchstudio.eu/en/blog/how-to-measure-the-ai-security-risk-in

#AINativeFounder #LaunchStudio #Manifera #AISecurity #SecretsManagement
