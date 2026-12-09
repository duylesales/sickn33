RouteCalc and the library that was already deprecated, step by step.

STEP 1: The recommendation
Sem Vermeer, a former logistics analyst in Zwolle, built RouteCalc with Cursor: an AI tool optimising multi-stop delivery routes for small courier businesses. Early on, Cursor recommended and implemented a specific geolocation calculation library.

STEP 2: The trust
Sem accepted it without checking its current status. The recommendation was confident and fluent, like every recommendation the tool makes.

STEP 3: The review
Ahead of launch, LaunchStudio ran a dependency review.

STEP 4: The finding
The library had been officially deprecated by its maintainers several months before Sem even started building. The deprecation notice recommended a different, actively maintained alternative. The information was public and easy to check, but Cursor's training data simply predated it.

STEP 5: The fix
LaunchStudio replaced the deprecated library with the recommended, actively maintained alternative before launch. Without that, RouteCalc's core routing would have depended on a package with no ongoing security maintenance from its very first version. Dependency currency review and replacement: 2 business days, €650.

"Cursor recommended it with total confidence, the same way it recommends anything, and I had no reason to question it. It turned out the library had already been deprecated for months by the time I started building, which the tool itself had no way of knowing since its training simply predated that deprecation." - Sem Vermeer

Have you checked whether the libraries your AI tool chose are still maintained?

https://launchstudio.eu/en/blog/ai-coding-tool-suggests-deprecated-library

#AINativeFounder #LaunchStudio #Manifera #DependencyRisk #IndieHacker
