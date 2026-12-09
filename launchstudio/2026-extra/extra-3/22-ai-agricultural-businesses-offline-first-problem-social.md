Gerben Hofstede built a farming app at his kitchen table. The farmers used it in fields with no signal.

Gerben, a former agricultural advisor in Drenthe, built GewasLog with Bolt: an AI tool helping small crop farmers log field observations and get AI-generated pest and disease risk assessments. Throughout development he tested from his home office, on a stable internet connection. It worked perfectly.

Then real farmers started using it.

Several reported the app was effectively unusable in the actual fields, where observations need to be logged in real time. The core logging feature needed a live connection to submit each entry, and most of the farms' growing fields had minimal to no mobile signal. So the farmers wrote their notes on paper and re-entered them later from the farmhouse. That defeated much of GewasLog's purpose.

LaunchStudio rebuilt the core around how the app is really used:
- local-first data storage, so farmers can record observations entirely offline,
- automatic syncing once they're back in range,
- a cached, periodically updated risk assessment model that works with reasonable accuracy even without a live AI model connection.

Offline-first architecture rebuild: 13 business days, €3,100.

"I tested from my kitchen table the entire time I was building it, which meant I never once experienced what the actual fields are like. The app worked perfectly for me and was nearly useless for the actual people using it in the actual place it was meant to be used." - Gerben Hofstede

Have you tested your app where your users actually use it?

https://launchstudio.eu/en/blog/ai-agricultural-businesses-offline-first-problem

#AINativeFounder #LaunchStudio #Manifera #OfflineFirst #AgTech
