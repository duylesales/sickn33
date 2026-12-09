🌐 Does your app speak languages by accident? A quick check

Tick what you recognise:

☐ Some screens are in Dutch, others in English, depending on how the prompt was written
☐ Dates show as month-day-year in one place and day-month-year in another
☐ The same hours appear as "7.5" in one report and "7,5" in another
☐ Password reset emails always arrive in English
☐ Typing a Dutch decimal comma breaks a total

Dennis Brouwer's Schoonrooster ticked every box.

He built it with Bolt and Supabase for cleaning companies: planners assign cleaners to locations, cleaners see tasks on their phones. Many cleaners preferred English, planners and clients expected Dutch and a Belgian customer asked about French.

LaunchStudio's fix (11 business days, €3,700):
✅ react-i18next with Dutch and English files, around 640 strings extracted with feature-based keys
✅ A glossary of cleaning and scheduling terms, reviewed by Dennis and one of his customers
✅ Dates, hours and amounts formatted with Intl APIs per user language, and Dutch decimal commas accepted
✅ Language preference stored per profile, with auth and notification emails sent in that language through a custom email function
✅ PDF reports in the organisation's chosen language
✅ /nl/ and /en/ paths with hreflang on the marketing site
✅ Project instructions requiring translation keys for every new string

Now cleaners use English, planners and clients use Dutch, and support questions about dates and hours dropped sharply. Adding French later took a translation file and a review.

"My app spoke three languages by accident. Now it speaks two on purpose, and adding a third was easy." - Dennis Brouwer

How many boxes did you tick?

https://launchstudio.eu/en/blog/multilingual-saas-dutch-and-english-i18n-for-ai-built-apps

#i18n #Localization #SaaS #CleaningIndustry #AIFounder #LaunchStudio #Manifera
