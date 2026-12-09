An open letter to every founder who thinks time zones don't apply to them

Dear founder,

Ricardo Fernandes thought the same. He built Rijlesplanner with Lovable and Supabase: a scheduling app for driving schools, where instructors publish availability, students book lessons and receive reminders, and schools invoice monthly. Every user was in the Netherlands. What could go wrong?

Then came the Monday after summer time started. Dozens of students turned up an hour late, or found their instructor waiting an hour early.

Here is what was hiding in the app:
- Weekly availability stored as a fixed UTC time, so every slot moved when the offset changed.
- Lesson times in timestamp without time zone, read as local time in the browser but as UTC in the reminder function.
- A reminder cron job at a fixed UTC time, arriving at 06:00 in winter and 07:00 in summer instead of 08:00.
- Invoices dated with toISOString(), so one created at 00:30 on the first of the month carried the previous month's last day.

LaunchStudio fixed it in 8 business days for €2,900: timestamptz columns with careful conversion of existing data, each school's time zone stored, availability rules in local Europe/Amsterdam time, reminders calculated as UTC instants at booking and sent by a job every five minutes, invoice dates as local date columns, and tests for both daylight saving transitions and month ends.

The October transition passed without a single displaced lesson. So did March the following year. Tickets about wrong times, once a few dozen a month, dropped to almost zero.

Ricardo put it best: "I'd never thought about time zones because everyone using my app was in the Netherlands. It turns out the Netherlands has two time zones a year." - Ricardo Fernandes

With respect for your calendar,
The LaunchStudio team

P.S. When did you last test your app across a clock change?

https://launchstudio.eu/en/blog/timezone-and-date-bugs-in-ai-built-apps

#Timezones #Scheduling #Supabase #EdTech #AIFounder #LaunchStudio #Manifera
