CASE FILE: A block that wasn't quite instant

SUBJECT: MatchLokaal, a local dating and community app built with Lovable by Lotte Andriessen, for people in and around Emmen.

TESTING: The block feature worked exactly as tested. Tap block, and the person can't message you again. Lotte never tested beyond that, because once she blocked someone from her own account, she stopped thinking about them.

INCIDENT: A user being harassed by a match blocked him immediately. For several minutes afterward, his profile still appeared in her search results, and his earlier messages were still visible in her inbox. From her side, she had no way to know whether the block had worked.

EVIDENCE:
- The block action only updated the messaging permission table synchronously.
- Search indexing and message visibility were handled by a background refresh job that ran on a delay.

REMEDY (LaunchStudio, trust and safety surface audit and synchronous block enforcement rebuild, 5 business days, €1,300):
- Block enforcement consolidated into a single synchronous transaction covering messaging, search visibility and message history at once.
- Every surface reflects the block the instant it's tapped, with no background job to wait for.
- An internal test suite verifying all safety-related actions apply synchronously before any new feature ships.

VERDICT: Blocking is now instant and complete across the whole app.

STATEMENT: "A user trusted our block button to protect her immediately, and it didn't. That's not a bug I was willing to sit on. LaunchStudio understood exactly why that gap mattered and closed it fast." - Lotte Andriessen

When a user blocks someone in your app, does every screen reflect it instantly?

https://launchstudio.eu/en/blog/dating-app-ai-tool-report-block-latency

#AINativeFounder #LaunchStudio #Manifera #TrustAndSafety #DatingApp
