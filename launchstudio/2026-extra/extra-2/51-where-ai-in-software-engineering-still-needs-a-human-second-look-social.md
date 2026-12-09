FotoBoeking's outdated password hashing, phase by phase.

PHASE ONE: The build
Twan Meijer, a former wedding photographer in Barneveld, built FotoBoeking with Cursor: an AI-assisted photography studio booking platform, with client accounts and booking history behind a standard email-and-password login. Every login worked perfectly.

PHASE TWO: The chance discovery
A photographer friend with a cybersecurity day job was helping Twan with an unrelated feature. Looking at the code out of professional curiosity, he noticed the password hashing used an algorithm long considered inadequate for password storage, though it still shows up often in general-purpose coding examples.

PHASE THREE: The confirmation
LaunchStudio's follow-up review confirmed the algorithm worked correctly, but offered meaningfully weaker protection than current best practice if the database were ever breached.

PHASE FOUR: The fix
Password hashing upgraded to a modern, purpose-built algorithm, with a safe migration path for existing accounts. No disruptive forced password resets for current users. Password hashing upgrade and safe account migration: 7 business days, €2,100.

"Every login worked perfectly the entire time, so there was genuinely nothing to suggest anything was wrong. It took a friend who happened to know exactly what to look for, purely by chance, to notice at all." - Twan Meijer

Which hashing algorithm protects your users' passwords?

https://launchstudio.eu/en/blog/where-ai-in-software-engineering-still-needs-a-human-second-look

#IndieHacker #LaunchStudio #Manifera #AISecure #Authentication
