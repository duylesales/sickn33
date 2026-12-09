🧪 Self-check: could an adviser defend your WBSO application?

Answer yes or no:

1. Is your experimental code separated from customer screens, auth and payments?
2. Are R&D hours tracked separately from routine work?
3. Are experiments written down, week by week?
4. Can you link those notes to specific Git branches?
5. Can you describe your research without mentioning hosting or logins?

Roos Visser answered no to all five at first.

She's a former district nurse who founded Wijkroute in Zwolle with one employee, a data scientist. The tool schedules home care visits across clients, care requirements, nurse qualifications, travel times and strict time windows. Existing tools produced schedules nurses rejected as unrealistic.

Her Lovable prototype mixed everything: optimisation experiments, screens, authentication, a Mollie integration and hosting work, all done by the same two people with no split in hours. Her WBSO adviser couldn't tell qualifying R&D from routine work.

The fix was a split:
🏗️ LaunchStudio took over the production layer at a fixed price: Row Level Security for care organisations and teams, MFA for planners, Mollie subscriptions, EU hosting with backups and monitoring, a clean deployment pipeline
🔬 The optimisation engine moved into its own service with a defined interface, where Roos and her data scientist experimented using Claude Code
⏱️ Their own engine hours tracked per project, with weekly experiment notes linked to Git branches

14 business days, €5,900. The WBSO application covered only the optimisation research hours, and it was approved. The app went live with three home care organisations, and the engine's third approach cut average travel time in pilot schedules by around 18%.

"Separating the routine work from the real research made the WBSO application honest and easy to defend. It also made the product better." - Roos Visser

How many yes answers did you get?

https://launchstudio.eu/en/blog/wbso-for-software-startups-claiming-the-dutch-rd-tax-credit

#WBSO #RnD #HealthTech #DutchStartups #AIFounder #LaunchStudio #Manifera
