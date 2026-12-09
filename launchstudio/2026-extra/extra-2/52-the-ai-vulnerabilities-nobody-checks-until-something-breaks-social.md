A security researcher uploaded a "contract template" to ContractKlaar. It wasn't a document at all.

The file had a legitimate-looking document extension. Inside was different, executable content. ContractKlaar accepted it and processed it, without checking what the file actually contained.

The researcher was testing several small business tools as part of independent, responsible research, and was completely upfront about what they'd found.

ContractKlaar was built with Lovable by Floor Aerts, a former paralegal in Woerden. It's an AI-assisted legal document generation tool: small business owners upload existing contract templates and customise them with the platform's AI-assisted editing.

LaunchStudio's review confirmed the gap. The upload feature checked only the filename's extension. Nothing verified that the file's actual content matched a genuine, expected document format.

The fix: proper content-type verification on every uploaded file, rejecting anything whose actual content doesn't match its claimed type. It was closed before anyone with less benign intentions could exploit it. File content verification implementation: 8 business days, €2,400.

"The researcher was completely upfront and responsible about it, which I'm genuinely grateful for. It could just as easily have been someone testing the exact same thing without any intention of telling us." - Floor Aerts

Does your upload feature check what a file is, or only what it's called?

https://launchstudio.eu/en/blog/the-ai-vulnerabilities-nobody-checks-until-something-breaks

#AINativeFounder #LaunchStudio #Manifera #AISecure #WebSecurity
