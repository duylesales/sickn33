Myths about using Cursor and Lovable on the same project.

Ivo Schaminée built Servicecontract with Lovable, maintenance contract administration for eleven installation firms around Oss and Uden. He started using Cursor for the parts the builder handled badly, and for two months it worked.

MYTH: Two tools can edit the same files safely if you're careful.
FACT: On a Thursday, Ivo consolidated the renewal calculation, implemented three times with three different treatments of mid-month contracts. The work was local, not yet pushed. On Friday, a customer asked for a wording change. He made it in the builder, which regenerated the file holding two of the three calculations. The builder's version was pushed, and his Thursday was gone.

MYTH: If something breaks, you'll see it straight away.
FACT: The third calculation had been touched too, so mid-month renewal dates were now wrong in a fourth new way. Nobody noticed for eleven days. By then, 34 renewal reminders had gone out with wrong dates, two to customers who'd already renewed.

MYTH: The fix is better tool configuration.
FACT: Configuration helped: the repository as source of truth, one formatter in both tools, a committed lockfile, rules files naming hand-written and protected files, and a working agreement to pull first, push when done, one tool per area at a time. But the real fix was extracting the renewal calculation into its own module the builder has no reason to touch, with the mid-month rule confirmed with three firms and covered by tests.

MYTH: Errors like this cost customer trust for good.
FACT: The 34 reminders were corrected, with an apology from Ivo. Nine months on, no further collisions. €3,300, completed in 7 business days.

"A two-word label change on a Friday morning deleted a full day of careful work, because the thing I had carefully fixed was living inside a screen the builder felt free to rewrite." - Ivo Schaminée

Is your most important logic living inside a screen your builder can regenerate?

https://launchstudio.eu/en/blog/cursor-and-lovable-together-a-workflow-that-fits

#Cursor #Lovable #Workflow #GitHub #LaunchStudio #Manifera
