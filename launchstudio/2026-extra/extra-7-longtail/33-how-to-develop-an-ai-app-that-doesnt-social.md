ShiftSwap and the weekday morning crash (dramatized, real facts)

CLIENT: Niklas, your app slows to a crawl at 6:50 every weekday morning and often crashes by 7:00. Then it's fine for the rest of the day.
NIKLAS: It never failed in a demo. Or in the pilot with three crew leads. Or in my own daily use.
CLIENT: We rolled it out to our full construction team in Vienna. Roughly a hundred workers, all checking their shifts in the same fifteen-minute window.
NIKLAS: So most of the time it looks like nothing's wrong.
CLIENT: Most of the time. That's what's confusing.

Niklas Vogt brought ShiftSwap to LaunchStudio once the client started asking hard questions.

NIKLAS: Is it a bug?
ENGINEER: It's a scaling problem. It only shows up when real people use it at the same time. Your schedule page fires fifteen queries for every load, with no connection pooling.
NIKLAS: Can you fix it without changing the app? My crew leads already know how to use it.
ENGINEER: Yes. Connection pooling, the schedule page rewritten to use two efficient queries instead of fifteen, and basic caching for the parts of the schedule that don't change minute to minute. Not one screen changes.
NIKLAS: How long?
ENGINEER: 10 business days. €2,800.

"I thought I had a bug. I actually had a scaling problem that only showed up once real people used it at the same time. LaunchStudio found it in a day and fixed it without touching the app I'd already gotten my client used to." - Niklas Vogt

What happens when all your users show up in the same fifteen minutes?

https://launchstudio.eu/en/blog/how-to-develop-an-ai-app-that-doesnt

#AINativeFounder #LaunchStudio #Manifera #ScalingIssues #AIAppDev
