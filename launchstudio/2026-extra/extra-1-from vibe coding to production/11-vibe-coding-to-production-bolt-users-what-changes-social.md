PisteBoeking: how a booking flow that always worked turned out to double-book, step by step.

STEP ONE: Several intense weekends
Job Bosman, a former ski instructor in Winterswijk, built PisteBoeking with Bolt: a tool for small ski and snowboard rental shops to manage equipment reservations and availability across a season. A pilot with three local shops was planned.

STEP TWO: Dozens of tests
Job tested the booking flow dozens of times himself. It worked every time. Always one reservation at a time.

STEP THREE: The scenario nobody tested alone
Two customers try to reserve the last set of skis in a specific size within the same few seconds, on a busy Saturday morning.

STEP FOUR: The review
LaunchStudio targeted that pattern, given how loosely Bolt-generated database logic tends to handle concurrent access by default. Tested directly, both reservations succeeded. The shop was double-booked for equipment that physically existed only once.

STEP FIVE: The fix
Database-level locking on the reservation check-and-write operation, before the pilot launch. 7 business days, €1,700, under the Launch Ready Package.

No shop owner had to stand in front of two customers expecting the same pair of skis.

"Bolt built something that worked every time I tried it. It never occurred to me that 'every time I tried it' meant 'one person at a time' - the actual failure only exists when two people try at once, which I obviously never could test alone." - Job Bosman

What happens when two customers want your last item in the same second?

https://launchstudio.eu/en/blog/vibe-coding-to-production-bolt-users-what-changes

#BoltAI #VibeCoding #LaunchStudio #Manifera #AINativeFounder
