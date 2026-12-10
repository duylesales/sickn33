From a teacher's weekend project to 14 schools. MathMaker, phase by phase.

PHASE 1: The problem
Femke Hoekstra, a high school maths teacher in Arnhem, watched colleagues spend hours making differentiated worksheets for students at different levels. She imagined an AI tool that generates personalised exercises and adapts difficulty to each student.

PHASE 2: The build
With zero programming experience, she built it in Lovable over two weekends: a teacher dashboard, a student portal, AI-generated exercise sets through the OpenAI API, and progress visualisation. Three colleagues immediately asked to try it.

PHASE 3: The cracks
- Student answers weren't saved between sessions.
- The OpenAI API key was visible in the browser, so any student could take it.
- Classes and schools couldn't be separated; all data was mixed.
- The OpenAI bill was €140 a month for four teachers testing casually. At 200 teachers, unsustainable.

PHASE 4: The fix
Femke found LaunchStudio through a LinkedIn post about AI-native founders. The team:
- set up Supabase with school-level data isolation,
- moved OpenAI calls server-side with response caching, cutting API costs by 70%,
- added teacher and student authentication with role-based access,
- implemented Mollie for school-level subscriptions,
- deployed to Vercel on a custom domain.
€3,600 with the Launch & Grow Package, production-ready in 11 business days.

PHASE 5: The result
MathMaker reached 14 schools in Gelderland within three months, each paying €89 a month. Femke still teaches part-time while growing it.

"I am a teacher, not a developer. Lovable let me build the product I imagined. LaunchStudio let me sell the product I imagined. Together, they cost less than one month of a developer's salary." - Femke Hoekstra

What would your AI bill look like with 200 users instead of four?

https://launchstudio.eu/en/blog/ai-native

#AINativeFounder #Startups #NoCode #TechFounders #LaunchStudio #SoftwareEngineering
