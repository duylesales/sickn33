A case review found a statement in a client's file that nobody could source. The product had written it.

Iris van Kampen runs Dossierlijn, a case-management tool for social work organisations, built in Bolt. One feature generated summaries of case notes for handovers between workers. The summaries were written into the same notes field the workers used themselves.

Eleven months in, a case review at one organisation questioned a statement describing a client's home situation. Nobody could say where it came from.

It had been generated. From a set of notes that had since been edited. By a model version that no longer existed. And there was no record of any of that. No flag. No timestamp. No model identifier. No link to the notes it had summarised.

The organisation's supervisor couldn't tell whether a colleague had written it, or the product. In a regulated care setting, that alone was a serious finding.

A wider review found roughly 2,400 generated summaries across three organisations. None could be told apart from human entries.

The fix separated generated content from human notes, with a visible label. Every summary now records its model, version, prompt version, timestamp, source note references and a hash, and links to the notes it came from. Summaries are marked stale when those notes change, and regeneration is explicit, with earlier versions kept. Historical entries were identified where possible from generation timestamps in application logs, and flagged for review. Provenance model and interface changes: 3 business days.

"For eleven months my product had been writing into the same field as social workers, with nothing to say which was which. That was the problem, not the sentence they found." - Iris van Kampen

Can your users tell which content in your product an AI wrote?

https://launchstudio.eu/en/blog/storing-ai-outputs-provenance-and-showing-your-work

#AIProvenance #SaaS #RegTech #FounderLife #LaunchStudio #Manifera
