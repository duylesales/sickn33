Picture a parent enrolling her child in childcare, uploading an ID scan, and noticing the file's URL in her browser.

She's technically minded and curious. She changes the filename part of the link. And she's looking at another family's uploaded ID scan. She never even logged in.

That happened on KinderKring, an AI-assisted childcare booking platform built with Lovable by Anouk Peeters, a Dutch founder based in Antwerp who builds for the broader Benelux market. Parents upload a scan of their child's ID as part of enrolment verification.

The parent could have said nothing. She told Anouk directly.

LaunchStudio's review confirmed the problem: the storage bucket holding uploaded documents had no access restriction. Any correctly guessed or sequentially discovered file URL was fully viewable.

The fix:
- the bucket reconfigured to require authenticated, signed access for every document,
- every existing public URL replaced,
- a check confirming no other file types in KinderKring shared the same misconfiguration.

Storage access audit and signed-URL remediation: 7 business days, €2,200.

"She could have just quietly said nothing. Instead she told us directly, and I still think about how differently that could have gone if she hadn't." - Anouk Peeters

Can anyone open the files your users upload, just by guessing the URL?

https://launchstudio.eu/en/blog/security-in-ai-generated-code-is-opt-in-not-automatic

#AINativeFounder #LaunchStudio #Manifera #AISecure #AIPrivacy
