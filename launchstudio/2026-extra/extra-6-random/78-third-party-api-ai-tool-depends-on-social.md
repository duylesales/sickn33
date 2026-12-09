The SMS provider Sterre never chose, stage by stage.

STAGE 1: The feature
Sterre Capelle, a founder in Capelle aan den IJssel, built DependsOp with v0: a warehouse stock-alert tool. When stock ran low, the responsible warehouse manager got an SMS. It worked reliably from the first demo.

STAGE 2: The hidden dependency
Sterre never picked an SMS provider. A specific third-party SMS API came bundled in the template v0 generated, invisible in the code she reviewed because it worked every time she tested it.

STAGE 3: The outage
The day that provider went down, every stock alert failed to send. No error, no retry, no signal to Sterre or her managers. Inside the app, the alerts appeared to have gone out normally.

STAGE 4: The cost
Several warehouse locations ran critically low on key items with nobody notified. A manager only caught it by checking stock levels manually, out of habit, and finding numbers far lower than any alert had indicated.

STAGE 5: The fix
LaunchStudio mapped every external dependency DependsOp actually relied on, not just the ones Sterre had knowingly chosen, then:
- added a fallback notification path through a second provider,
- built retry logic for failed sends,
- added visible logging so a failed notification surfaces as a clear alert to Sterre instead of disappearing.
Dependency mapping, fallback provider and failure logging: 5 business days, €1,050.

STAGE 6: Now
DependsOp fails over to the backup provider automatically, and any failure shows up immediately.

"I didn't choose that SMS provider. I didn't even know it existed until it stopped working." - Sterre Capelle

Which providers is your app quietly depending on?

https://launchstudio.eu/en/blog/third-party-api-ai-tool-depends-on

#AINativeFounder #LaunchStudio #Manifera #HiddenDependencies #AICodingTools
