A church volunteer wondered what would happen if he changed a filename in a download link.

He wasn't trying to cause trouble. He had a technical background and some idle curiosity. He modified the filename part of a download URL in GemeenteBeheer, and got back a server configuration file that had nothing to do with any uploaded document.

GemeenteBeheer is an AI-assisted church and community organisation management tool, built with Bolt by Max Hoekstra, a former church volunteer coordinator in Zutphen. Administrators upload and share meeting minutes and internal documents through a straightforward file-download feature.

LaunchStudio's review found why the volunteer could reach that file. The download feature built file paths directly from the requested filename, without checking that the result stayed inside the intended documents folder.

The fix: strict path validation, so every download request resolves only within the intended folder. Administrators upload and download their documents exactly as before. Path traversal remediation and file access validation: 7 business days, €2,200.

"He genuinely wasn't trying to cause trouble, just curious what would happen. It could just as easily have been someone with much less good-natured intentions poking at the exact same thing." - Max Hoekstra

What can your download feature reach if someone edits the filename?

https://launchstudio.eu/en/blog/the-ai-security-vulnerabilities-hiding-in-a-working-prototype

#AINativeFounder #LaunchStudio #Manifera #AISecure #WebSecurity
