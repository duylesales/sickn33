🌍 Four questions from a compliance officer. Can you answer them about your AI feature?

1. Where is the data processed?
2. Is it used for training?
3. How long does the provider keep it?
4. Which transfer mechanism applies?

Nadia Bouzid couldn't answer any of them at first.

She built Claimhulp with Cursor and Supabase for small insurance intermediaries: it reads incoming claim emails and attachments, extracts the key facts and drafts a first response for the claims handler. The pilot sent full emails and attachments to a US AI API. It worked impressively.

Then a mid-sized intermediary in Rotterdam wanted to roll it out. Claim emails held names, addresses, policy numbers, bank details and sometimes medical information about injuries. Nadia hadn't checked the provider's retention terms or reviewed her plan's data terms, and full prompts and responses sat in her logging tool indefinitely.

The fix (LaunchStudio, 10 business days, €3,900):
🇪🇺 AI processing moved to a European region of a cloud platform with the same model family, under a processing agreement with no training use
✂️ Bank account numbers, policy numbers and contact details replaced by placeholders before prompting, restored in the draft
🩹 Attachments with medical information processed only with explicit opt-in per customer
🗂️ Logs reduced to metadata, 30-day retention
🔄 The provider wrapped in an abstraction so it can be swapped
📄 A one-page AI processing statement

The compliance officer approved Claimhulp after one follow-up call. 14 claims handlers now use it, drafting quality is essentially the same and the statement has shortened sales conversations with three other intermediaries.

"The model was never the problem. The problem was that I couldn't answer where my customers' claims data went. Now I can, in one page." - Nadia Bouzid

Score yourself: how many of the four can you answer today?

https://launchstudio.eu/en/blog/us-ai-apis-and-eu-data-transfers-what-founders-need-to-know

#AI #GDPR #DataTransfers #InsurTech #AIFounder #LaunchStudio #Manifera
