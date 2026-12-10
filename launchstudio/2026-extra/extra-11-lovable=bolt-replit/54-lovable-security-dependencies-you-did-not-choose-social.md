CASE FILE: Two hundred alerts, four that mattered

SUBJECT: Boekhoudmaat, a lightweight bookkeeping helper built in Lovable by Denise Kuiper, used by around 150 freelancers across Utrecht and Amersfoort.

TRIGGER: A prospective customer's accountant asked whether she kept dependencies up to date. She ran an audit for the first time in fourteen months.

FIRST READING: Over two hundred issues. An evening reading about supply-chain attacks. A conclusion that the product was indefensible.

TRIAGE (three hours):
- Roughly three-quarters concerned build tooling that never reaches a user's browser or her server.
- Another portion sat in code paths the app didn't use.
- Four genuinely mattered: an outdated authentication helper with a documented flaw, two packages in the file-upload path, and an abandoned input-parsing library untouched for four years.

REMEDY (completed in 4 business days, €1,450):
- A lockfile committed; the project had none, so builds weren't reproducible.
- The four material issues resolved, the abandoned library replaced by a maintained equivalent.
- Thirty-one unused packages from deleted features removed.
- Automated updates: security issues raised immediately, everything else batched monthly.
- A one-page triage rule, so future audits take ten minutes to assess.

VERDICT: The accountant's question was answered with a documented process. The monthly review now takes Denise under fifteen minutes, with two security items acted on in nine months.

STATEMENT: "Two hundred alerts made me feel like my product was made of wet paper. Four of them were real, and I could not tell which four without someone showing me how to look." - Denise Kuiper

When did you last run a dependency audit, and could you tell which alerts are real?

https://launchstudio.eu/en/blog/lovable-security-dependencies-you-did-not-choose

#Security #Dependencies #npm #Cybersecurity #LaunchStudio #Manifera
