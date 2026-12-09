"Sometimes it just seems to hang." Youri Bosman couldn't reproduce it.

Youri, a former real estate assistant in Breda, built WoningBeschrijving with Cursor: an AI tool generating property listing descriptions for small real estate agencies. While descriptions generated, a standard, generic loading spinner appeared. Nobody measured how long generation actually took in real use.

A handful of early customers mentioned the hanging. Vague. Hard to diagnose. Youri's own testing had never produced a wait long enough to feel like a hang.

So LaunchStudio stopped relying on impressions and implemented response-time distribution monitoring. The data showed a genuine pattern: roughly one in twenty generation requests, specifically those with unusually detailed property descriptions, took considerably longer than the typical case. Long enough that the uninformative spinner really did feel like a hang to the customers affected.

The fix:
- a more informative loading state that communicates the expected wait based on input complexity,
- a genuine timeout with a clear fallback message for the true outlier cases.

A meaningful minority of real usage had been affected invisibly, until it was measured. Response-time monitoring and informative loading state: 4 business days, €1,050.

"A few customers mentioned it 'sometimes hangs,' vaguely enough that I had no idea what was actually happening, since my own testing never once produced anything close to a hang. It took actually measuring real response times, not just trusting my own impression, to find out roughly one in twenty requests genuinely did feel that way to real customers." - Youri Bosman

Do you measure how long your AI features really take, or just trust your own impression?

https://launchstudio.eu/en/blog/what-prototype-loading-spinner-hiding-from-you

#AINativeFounder #LaunchStudio #Manifera #Observability #ProductPerformance
