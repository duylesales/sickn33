A letter to the founder learning deployment from tutorials

Dear founder,

Building on your computer and building for the internet are two different things. Here's what that difference cost one founder.

Sofia de Groot, a paralegal in Leiden, followed seven YouTube tutorials to build LegalFlow, a client intake dashboard for small law firms. With Cursor and basic HTML knowledge, she stitched snippets into a Next.js app with a form builder, document upload and case tracking.

What happened:
- it worked on her computer, but a lawyer friend got a 502 error, because the development server wasn't running on her laptop any more,
- she shared the localhost URL again, not realising localhost means only her own machine,
- after two more weeks of tutorials she deployed to Vercel, but form submissions went nowhere, because the email setup from tutorial four pointed at a test inbox that no longer existed,
- uploaded documents sat in a temporary directory Vercel cleared every 24 hours.

What LaunchStudio found in a 15-minute call: seven critical issues, including the document storage problem, no authentication (any visitor could open any case file), and the broken email pipeline.

What was rebuilt in 10 business days:
- file storage on AWS S3,
- email delivery through SendGrid,
- Supabase authentication with role-based access for lawyers and clients,
- proper deployment with environment variables,
- with every form, button and layout she'd built kept exactly as it was.

€3,100 with the Launch & Grow Package. LegalFlow onboarded its first three law firms within two weeks of launch, each paying €149 a month.

"I watched dozens of tutorials and still could not get my app to work for other people. LaunchStudio showed me the difference between building on my computer and building for the internet. Ten days later, I had paying clients." - Sofia de Groot

Built for the internet, not just your laptop,
The LaunchStudio team

P.S. Where do your users' uploaded files actually live?

https://launchstudio.eu/en/blog/ai-development

#SoftwareEngineering #AIDevelopment #TechStartups #NoCode #SaaS #LaunchStudio
