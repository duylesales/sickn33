🎥 Myths about hosting costs, told by a video platform

MYTH: "Vercel is getting expensive, so move everything to a cheap server."
FACT: Thomas Verhoeven built Coachclip with v0, Next.js and Supabase. Coaches upload training videos, draw annotations and share feedback with players. On Vercel, the monthly bill rose fast as clubs uploaded more video. But Thomas had no experience running servers, and his co-founder was a former coach, not an engineer.

MYTH: "The bill is a pricing problem."
FACT: It was an architecture problem. Video files were served through the application instead of from storage, and transcoding ran inside request handlers, regularly hitting serverless timeouts.

MYTH: "It's Vercel or Hetzner."
FACT: It can be both. LaunchStudio designed a hybrid (13 business days, €5,300):
• The Next.js frontend stays on Vercel, functions in a European region, with fast deployments and previews
• Videos in EU object storage behind a CDN, served through signed URLs
• Transcoding in a background worker on a hardened Hetzner server in Germany: automatic deploys from GitHub, SSH keys, firewall, automatic security updates, monitoring and alerts
• Supabase in Frankfurt for database and auth, with a job queue table coordinating app and worker

MYTH: "A server means 3 a.m. alerts for the founder."
FACT: The worker is maintained as part of LaunchStudio's managed hosting.

The outcome: monthly infrastructure costs down roughly 65%, no more timeouts, and Thomas keeps the convenience of Vercel for his frontend.

"I wanted cheap servers, but I didn't want to become a system administrator. The hybrid gave me the savings without the 3 a.m. alerts." - Thomas Verhoeven

Hetzner or Vercel? The full comparison for EU founders:

https://launchstudio.eu/en/blog/hetzner-vs-vercel-for-eu-founders

#Hetzner #Vercel #CloudCosts #SportsTech #AIFounder #LaunchStudio #Manifera
