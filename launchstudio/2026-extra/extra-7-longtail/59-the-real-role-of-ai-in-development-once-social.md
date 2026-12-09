A dozen friends loved Iris Peeters's budgeting app. Then they asked one question.

Iris, a founder in Tilburg, built BudgetPilot with Lovable: a personal budgeting app that tracks spending against category limits. Inside the sandbox, it was beautiful. Add a transaction by hand, watch the category totals update, set a monthly limit and get instant visual feedback.

Her friends loved it. And they all asked the same thing: when can we connect our own bank accounts, instead of typing in transactions?

That was where the sandbox stopped being enough.

Connecting to a real bank meant an open banking API. OAuth-style authentication flows. Tokens that expire and need refreshing. Transaction data arriving in inconsistent formats from different banks. Partial sync failures that must never silently show a wrong balance. None of it had ever been exercised by the manual-entry version, because manual entry never needed it.

Iris realised this needed real engineering, not another prompt iteration, and brought BudgetPilot to LaunchStudio. In 8 business days, for €1,950, engineers built the open banking integration with proper token handling and retry logic for failed syncs, and added explicit error states, so a partial sync is clearly flagged to the user instead of quietly displaying the wrong balance.

Now, when her friends connect their bank, the number they see is either right, or clearly marked as not yet complete.

"Inside Lovable, my app could do anything I described. The bank connection was the first thing I needed that I couldn't just describe my way into." - Iris Peeters

What's the first feature your users want that you can't just describe into existence?

https://launchstudio.eu/en/blog/the-real-role-of-ai-in-development-once

#AINativeFounder #LaunchStudio #Manifera #AIinDevelopment #OpenBanking
