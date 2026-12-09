Myths about reviewing your own AI-assisted code, from a former backend developer.

Koen Terpstra, a former backend developer in Nieuwegein, built FactuurCheck with Cursor: a tool that automatically checks small business invoices against Dutch tax compliance rules before submission. With years of professional coding experience, he wrote and reviewed nearly every line himself.

MYTH: If you've read every line, you know what's in your app.
FACT: Koen's application logic was entirely correct. The problem sat in a package it depended on.

MYTH: Autocomplete suggests safe, maintained packages.
FACT: One package Cursor's autocomplete suggested for PDF parsing hadn't had a security update in over two years.

MYTH: Old packages are just old, not dangerous.
FACT: It had an unpatched, publicly disclosed vulnerability affecting exactly the kind of file parsing FactuurCheck ran on every uploaded invoice.

MYTH: A careful code review covers dependencies.
FACT: Like most developers focused on application logic, Koen had never audited his dependency posture separately. LaunchStudio's review targeted exactly that before his launch to accounting firm clients.

The fix: the unmaintained dependency replaced with an actively supported alternative, plus adversarial testing. 5 business days, €1,350.

"I read every line of that codebase myself. The code was fine - the problem was a package it depended on, sitting two years out of date with a known vulnerability. That's not something you catch by reading your own logic more carefully." - Koen Terpstra

When did you last audit the packages your code depends on?

https://launchstudio.eu/en/blog/cursor-got-you-80-percent-there-other-20-percent

#CursorAI #IndieHacker #LaunchStudio #Manifera #CodeReview
