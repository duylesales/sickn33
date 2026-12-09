ClaimAssist and the back button nobody tested, phase by phase.

PHASE ONE: The flow
Iwan Claassen, a former insurance claims adjuster in Roermond, built ClaimAssist with Bolt. It helps small insurance brokers guide clients through a structured, multi-step claims documentation process, with a five-step onboarding flow.

PHASE TWO: The tests
That flow passed every test Iwan and his testers had written. Every one of those tests moved forward through the steps, in the intended sequence.

PHASE THREE: The exploratory review
During LaunchStudio's exploratory review, a tester pressed the browser's back button midway through step three, then continued forward again. A natural, unremarkable action that many real users perform instinctively to double-check an earlier entry.

PHASE FOUR: The failure
The flow entered an inconsistent state. It showed step three again, but had silently lost track of the data entered in step two. The result: an incomplete claim record, with no error or warning to the user.

PHASE FIVE: The fix
Proper state management that handles backward navigation within the flow and keeps previously entered data, whatever the navigation pattern. Exploratory testing and workflow state hardening: 5 business days, €1,400.

"Every test we wrote moved forward through the steps because that's how we designed it to be used. It never occurred to anyone that hitting back to double-check something - which is an incredibly normal thing to do - would quietly corrupt the whole record. Nothing in our tests ever pressed that button." - Iwan Claassen

What happens in your app when a user goes back a step?

https://launchstudio.eu/en/blog/hidden-workflow-problem-ai-code-passes-tests-fails-real-use

#IndieHacker #LaunchStudio #Manifera #VibeCoding #TechFounder
