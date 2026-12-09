An open letter to every Next.js founder who fixed a build error with NEXT_PUBLIC_

Dear founder,

The build failed, a suggestion appeared, you added a prefix, and the error went away. Jelle Verstegen did exactly that.

Jelle, a former data analyst in Dordrecht, built AnalyseHub with Cursor: an AI-generated Next.js tool that turns small businesses' uploaded spreadsheet exports into automated data visualisations. Early in development, a data-processing API's secret key was referenced in what turned out to be client-side code, and the build failed.

An AI coding assistant suggested a fix for the immediate error: add the NEXT_PUBLIC_ prefix to the environment variable. It worked. The build passed. Neither Jelle nor the quick fix recognised what it meant: the secret API key was now bundled into AnalyseHub's public JavaScript, visible to anyone who inspected the site's source. For months.

LaunchStudio found it during a routine Next.js-specific check and:
- rotated the credential immediately,
- moved the data-processing call into a proper server-side API route,
- and so solved the original build error's underlying cause correctly, not with the prefix workaround.

Next.js secret exposure remediation and API route restructuring: 3 business days, €800.

"The build error went away the moment I added that prefix, so as far as I could tell, the problem was solved. It never occurred to me that 'fixed' in that specific sense meant 'now visible to literally anyone who looked at my site's JavaScript,' since nothing about the app breaking or working differently ever signaled that." - Jelle Verstegen

Secrets belong on the server,
The LaunchStudio team

P.S. Have you searched your environment variables for NEXT_PUBLIC_ keys that should be secret?

https://launchstudio.eu/en/blog/server-side-rendering-api-routes-secrets-belong-nextjs

#IndieHacker #LaunchStudio #Manifera #NextJS #AISecure
