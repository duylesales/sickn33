An open letter to every founder whose login screen works perfectly

Dear founder,

A working login screen tells you surprisingly little about whether the data underneath is protected.

Milan de Vries, a personal finance enthusiast in Zoetermeer, built BudgetMaatje: an AI tool that analyses uploaded bank statements to generate personalised budgeting insights, with the interface in v0 and backend logic added through Cursor. In every test he ran, each user only ever saw their own data. That's because the frontend always requested data using the logged-in user's own ID.

During a LaunchStudio security review, the team tested the API directly. Using one test account's valid session token, they requested another test account's financial data by changing the ID number in the request. The API returned the full financial data, without checking permission.

That change can't be made through the interface under normal use. But anyone inspecting network requests with the tools built into every browser could make it, given only a guessable or sequential ID. With financial data involved, it was the highest-consequence finding of the whole review, and invisible to any amount of normal-use testing.

LaunchStudio implemented server-side ownership verification on every data request before the beta launch. 9 business days, €2,400.

Milan's words: "My login screen worked perfectly. I had no idea that meant almost nothing about whether the actual data underneath was protected. Finding out before launch instead of after is the difference between a fix and a disaster." - Milan de Vries

With respect for your users' data,
The LaunchStudio team

P.S. Have you ever requested another user's data directly from your own API?

https://launchstudio.eu/en/blog/authentication-looks-done-demo-api-level

#AISecure #IDOR #LaunchStudio #Manifera #IndieHacker #AppSecurity
