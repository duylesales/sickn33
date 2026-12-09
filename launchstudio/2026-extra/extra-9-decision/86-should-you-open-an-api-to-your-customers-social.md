Three customers asked for "API access". Here's what Formhive shipped instead, stage by stage.

STAGE 1: The requests
Ruben Aalders built Formhive, a form-builder tool for small businesses, largely in Cursor. In one month, three separate customers asked for "API access to pull submission data".

STAGE 2: The instinct
A weekend project: a public, versioned REST API with API keys and self-serve documentation. It felt like the obviously scalable answer.

STAGE 3: The scoping conversation
Before starting, they walked through what each of the three customers actually needed.

STAGE 4: What they really wanted
Two wanted submission data pushed into their own CRM the moment a form was submitted. One wanted a nightly export into a spreadsheet for reporting. None of the three needed to query Formhive's API on demand. They needed data to arrive somewhere else automatically.

STAGE 5: What shipped
A single outbound webhook covering the two CRM cases, and a scheduled CSV export covering the third. Four days combined.

STAGE 6: What was avoided
Two to three weeks building a full public API, plus an ongoing versioning obligation and a developer support queue to maintain solo.

"I was about to build the impressive-sounding thing instead of the thing my customers actually needed. The webhook took an afternoon. The API I almost built would have owned my weekends for years." - Ruben Aalders

When customers ask for an API, do they need to query data, or just receive it?

https://launchstudio.eu/en/blog/should-you-open-an-api-to-your-customers

#IndieHacker #SaaS #APIs #SoloFounder #LaunchStudio #Manifera
