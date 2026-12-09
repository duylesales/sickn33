Picture a curious early user opening their browser's developer tools, just to see how your app works, and finding your AI provider's API key sitting in plain view.

That's how Vincent Voskuil found out.

Vincent, a founder in Enkhuizen, built MeldStroom with Cursor: an incident-reporting tool for small operational teams. It used an AI provider's API to categorise incoming reports automatically, a feature he wired up early and tested extensively in development. On deployment day, he pushed the same configuration straight to production, without separating which environment variables belonged where.

The key, which only ever needed to be called from the server, ended up bundled into the public frontend JavaScript. Visible to anyone looking at the network tab or the compiled scripts. Nobody had done anything malicious. The key simply lived in a configuration file that got pulled into the client-side build, exactly as it had in local development, because nothing in the deployment step separated the two.

Vincent brought MeldStroom to LaunchStudio immediately. Engineers:
- rotated the exposed key,
- restructured the app so all AI provider calls route through a server-side endpoint instead of the browser,
- set up properly separated development and production environment configurations.

Key rotation, server-side API routing and environment separation: 4 business days, €1,100. The key is no longer present in any code shipped to a browser, and rate-limit monitoring is in place to catch any future misuse.

"I tested the feature a hundred times in development and it worked perfectly every time. It never once occurred to me that 'working' and 'safe to deploy' were different questions." - Vincent Voskuil

Have you checked what your production build actually ships to the browser?

https://launchstudio.eu/en/blog/ai-deployment-day-checklist

#AINativeFounder #LaunchStudio #Manifera #AIDeployment #APISecurity
