🐳 A 2 GB container, step by step to production

HOW IT STARTED
Iris Kok built Akteslim with Claude Code: a service for small notary and legal offices that extracts key data from scanned deeds and contracts. A React frontend on Vercel, Supabase for data and auth, and a Python API running OCR and AI extraction. Claude Code wrote a Dockerfile, and Iris deployed the container to a rented server, following a tutorial.

WHAT HAPPENED NEXT
• Each deploy took twenty minutes, because the image was over 2 GB with build tools, test data and the full repository history
• The container ran as root
• OCR and AI API keys were copied into the image through a .env file
• The base image used the latest tag and hadn't been updated in months
• The port was exposed directly, without TLS
• Logs vanished at every restart, and nobody noticed out-of-memory crashes on large scanned PDFs

THE REBUILD (LaunchStudio, 10 business days, €3,900)
Step 1: a multi-stage build on a pinned slim base, around 400 MB, with a .dockerignore and a non-root user
Step 2: the exposed keys rotated and moved to runtime environment variables
Step 3: image vulnerability scanning in a GitHub Actions pipeline
Step 4: a managed container platform in an EU region, with TLS, health checks, memory limits and automatic restarts
Step 5: large documents through a job queue with progress updates
Step 6: logs forwarded to a central service, with alerts on failures

WHERE IT ENDED
Deployments under three minutes. No more memory crashes. Reliable processing of large documents. And Akteslim passed a security review by a notary group's IT supplier, which had asked specifically about container security and secret handling.

"Claude Code gave me a working container. It took a proper review to turn it into one I'd let near my customers' deeds." - Iris Kok

Running an AI-generated Dockerfile in production?

https://launchstudio.eu/en/blog/docker-for-founders-when-your-app-needs-a-container

#Docker #Containers #ClaudeCode #LegalTech #AIFounder #LaunchStudio #Manifera
