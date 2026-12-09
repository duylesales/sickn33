Security myths, and one client question that saved an Amersfoort startup.

Bram Kuipers built FietsFlow with Bolt: route optimisation for last-mile bike courier companies in the Amersfoort region. It demoed well, and two local delivery firms were interested. Before signing, one asked: "Can you confirm our route data is isolated from other customers?" Bram didn't know.

MYTH: If the demo works, the data is safe.
FACT: A LaunchStudio security review found that any authenticated user could query any customer's route data by changing an ID in the request.

MYTH: Payment keys are hidden somewhere in the code.
FACT: The Stripe secret key was embedded in the frontend JavaScript bundle, visible to anyone who opened the browser console.

MYTH: You'll know who's accessing what.
FACT: There was no activity logging at all.

MYTH: Clients won't ask about this until much later.
FACT: The very first prospective client asked before signing.

The fix, in 6 business days for €1,100: all sensitive keys moved to a secured backend environment, row-level security tied to customer accounts, and basic activity logging so Bram can see who accessed what.

The result: FietsFlow passed the prospective client's security review and signed both logistics contracts within a month.

"I had no idea our Stripe key was sitting in plain view. That one question from a client probably saved my business before it even started." - Bram Kuipers

Could you answer "is our data isolated?" with certainty today?

https://launchstudio.eu/en/blog/ai-secure-amersfoort

#AINativeFounder #LaunchStudio #Manifera #AISecurity #Amersfoort
