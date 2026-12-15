---
Title: "Lovable Speech-to-Text Integration: Transcribing Audio With OpenAI After Whisper's Shutdown"
Keywords: lovable speech-to-text integration, openai transcription api, whisper-1 deprecation, gpt-transcribe, voice notes lovable app, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: AI-Native Founder (Non-Technical)
---

# Lovable Speech-to-Text Integration: Transcribing Audio With OpenAI After Whisper's Shutdown

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Lovable Speech-to-Text Integration: Transcribing Audio With OpenAI After Whisper's Shutdown",
  "description": "A production guide to a Lovable speech-to-text integration: migrating from whisper-1 and other deprecated transcription models, recording audio in the browser, uploading safely to a Supabase Edge Function, handling the 25 MB limit, controlling cost and treating voice recordings as personal data under the GDPR.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-03-03",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/lovable-speech-to-text-integration" },
  "citation": [
    { "@type": "CreativeWork", "name": "OpenAI API Docs: Speech to Text", "url": "https://developers.openai.com/api/docs/guides/speech-to-text" },
    { "@type": "CreativeWork", "name": "OpenAI API Reference: Audio", "url": "https://developers.openai.com/api/reference/resources/audio" },
    { "@type": "CreativeWork", "name": "OpenAI API Docs: Data Controls in the OpenAI Platform", "url": "https://developers.openai.com/api/docs/guides/your-data" },
    { "@type": "CreativeWork", "name": "OpenAI: Data Processing Addendum", "url": "https://openai.com/policies/data-processing-addendum/" },
    { "@type": "CreativeWork", "name": "MDN Web Docs: MediaRecorder", "url": "https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder" }
  ]
}
</script>

A Lovable speech-to-text integration is one of the most impressive features you can add to a product in an afternoon. A coach records a session summary, a field technician dictates an inspection note, a doctor's assistant speaks instead of typing, and seconds later the text appears in the app. Many of these features were built on OpenAI's `whisper-1` model, because that was what tutorials and AI tools reached for by default.

That default has an expiry date. OpenAI's speech-to-text documentation lists `whisper-1`, `gpt-4o-transcribe`, `gpt-4o-mini-transcribe`, the diarization model and the translations endpoint as deprecated, with shutdown on 26 February 2027. If your app still calls one of them in March 2027, transcription stops working. The documentation now recommends starting with `gpt-transcribe` for recorded speech.

This guide explains how to migrate, and more importantly how to build a transcription feature that is safe, affordable and respectful of the people whose voices you process.

## Key Takeaways

- **Check which model your code calls.** `whisper-1` and the `gpt-4o-*-transcribe` models are deprecated with a 26 February 2027 shutdown; OpenAI recommends `gpt-transcribe` for recorded audio.
- **Never call OpenAI from the browser.** The API key belongs in Supabase Edge Function secrets.
- **Respect the 25 MB file limit.** Compress, or split long recordings at natural pauses.
- **Treat recordings as personal data.** Voices identify people and recordings often contain sensitive details. Tell users, minimise storage and delete audio when you no longer need it.
- **Cap usage per user and per day** so a bug or an abuser cannot run up a large bill.
- **Let users correct transcripts.** Machine transcription makes mistakes, especially with names, accents and jargon.

## What Changed and Why It Matters

Whisper became the default for transcription because it was cheap, accurate and simple to call. Lovable, Bolt and other AI builders produced code that posts an audio file to the transcriptions endpoint with `model: "whisper-1"` and shows the result. Some apps relied on Whisper-specific features, such as word-level timestamps, subtitle formats or translation into English.

OpenAI's current documentation states that the specialised examples for speaker labels, word timestamps and subtitle formats use deprecated models and that existing integrations can use them only until the shutdown date. The recommended model for transcribing recorded speech in its original language is `gpt-transcribe`. For audio that is still arriving, such as a live call or microphone stream, OpenAI points to its Realtime transcription guide and a separate live model.

For founders, this means three tasks: find every place your code names a transcription model, decide which features you actually depend on (plain text, timestamps, speaker labels, translation) and test the replacement against real recordings from your users before the old model stops responding.

## Step 1: Find and Replace Deprecated Models

Search your repository for `whisper-1`, `gpt-4o-transcribe`, `gpt-4o-mini-transcribe` and `translations`. In Lovable projects, these usually appear in a Supabase Edge Function, but check frontend files too: if a model name appears there, you likely also have an API key in the browser, which is a bigger problem.

Make the model name a configuration value rather than a string scattered through code. Store it as an environment variable or a row in a settings table, so the next deprecation is a one-line change.

If you used Whisper's translation endpoint to turn Dutch or German audio directly into English text, the simplest replacement is to transcribe in the original language and then translate the text with a language model in a second step. That also gives you the original transcript, which is often what users want to keep.

If you relied on word timestamps for subtitles or click-to-play features, test what the recommended model returns for your use case and plan the change. Do not assume every option carries over.

## Step 2: Record Audio in the Browser Properly

Most Lovable apps record audio with the browser's MediaRecorder API, described on MDN. A few details make the difference between a demo and a feature people trust:

- **Ask for microphone permission only when the user presses record**, with a short explanation of what happens to the audio.
- **Show clearly when recording is active**, with a visible timer and a stop button.
- **Pick a compressed format.** Browsers typically produce WebM or Ogg with the Opus codec, or MP4 on Safari. OpenAI accepts formats including mp3, mp4, m4a, ogg, wav and webm. Uncompressed WAV reaches the file size limit much faster.
- **Set a maximum duration** that fits your product, for example five minutes for a voice note.
- **Handle interruptions.** Phone calls, a closed laptop lid or switching tabs can stop recording. Save what you have and tell the user.

## Step 3: Upload to an Edge Function, Not Directly to OpenAI

The browser should send the recording to your own Supabase Edge Function, which then calls OpenAI with the API key stored as a secret. The function should:

1. Verify the user's session and check they are allowed to use transcription, for example on a paid plan.
2. Check the file size and type before doing anything else.
3. Check the user's usage counters for today and this month.
4. Send the audio to the transcription endpoint with the configured model and, where helpful, the language.
5. Store the transcript, the duration and the cost estimate, and return the text.

For longer recordings, consider uploading the file first to a private Supabase Storage bucket and processing it in the background. That avoids request timeouts and lets the user leave the page while the transcript is created.

## Step 4: Handle the 25 MB Limit

OpenAI's documentation states that the transcription API accepts files up to 25 MB and suggests using a compressed format or splitting larger files into chunks. It also warns that splitting in the middle of a sentence can remove context and reduce accuracy, and that duration alone does not guarantee a file stays under the limit.

Practical approach:

- Compress on the client by recording in Opus, which keeps an hour of speech well within manageable sizes at speech-quality bitrates.
- For uploads of existing files, check the size on the server and split long audio into chunks at silences rather than at fixed time intervals.
- Transcribe chunks in order and join them, keeping each chunk's start time so the final text can still be related to the recording.
- Check the size of each chunk after splitting, not just its length.

## Step 5: Improve Accuracy for Your Domain

Transcription models struggle with the same things people do: names, product terms, abbreviations and mixed languages. A Dutch physiotherapy note full of Latin muscle names or a B2B sales call full of product codes will contain errors.

- Pass the expected language when you know it, rather than relying on automatic detection for short clips.
- Use the prompt parameter, where the model supports it, to give a short list of names and terms that appear often.
- Keep the raw transcript and let users edit it. Store both versions if the edited text feeds other processes.
- If you summarise transcripts with a language model afterwards, show users the summary and the source so they can spot invented details.

## Voice Recordings Are Personal Data

A recording of someone's voice is personal data under the GDPR, and the content is frequently more sensitive than the founder expected: health details in a therapy note, financial details in an advisory call, names of third parties who never agreed to be recorded.

Before launching, decide and document:

- **Purpose and legal basis.** Why you record, and on which basis. If other people are recorded, such as clients in a session, how they are informed.
- **Retention.** Most products only need the transcript. Delete the audio after successful transcription, or after a short period such as 30 days, unless users explicitly keep it.
- **Processors.** OpenAI processes the audio on your behalf. Review its data processing addendum and list it in your privacy notice and records of processing. OpenAI's data controls page states that data sent to the API is not used to train its models unless you opt in, and that abuse monitoring logs may be retained for up to 30 days unless you are approved for reduced retention controls.
- **Special categories.** If recordings may contain health or other special category data, you likely need a data protection impact assessment and stronger safeguards before launch.
- **Access.** Store audio and transcripts in private buckets and tables with row level security. Support staff should not be able to browse recordings by default.

## File Transcription or Live Transcription?

OpenAI's documentation separates two use cases. File transcription is for completed recordings: a voice note, an uploaded interview, a recorded call. You upload the audio and receive a transcript, optionally streamed as text while the model works through the file. Live transcription is for audio that is still arriving, such as a microphone in a consultation or a phone call, and uses the Realtime transcription flow and a separate model.

Most founder products only need file transcription. It is simpler to secure, easier to retry and cheaper to reason about. Live transcription adds persistent connections, short-lived session tokens for the browser, partial results that change while people speak and stricter latency expectations. Choose it only when users genuinely need text while they are still talking, for example live captions for accessibility.

If you do build live transcription, never hand your main API key to the browser to open the connection. Mint short-lived credentials on the server for each session, tie them to the logged-in user and enforce the same minute limits you use for uploaded files.

## Controlling Cost

Transcription is priced by audio duration or tokens depending on the model, and costs scale with usage in a way founders often underestimate. A user who uploads a three-hour podcast every day, or a bug that retries the same file in a loop, can make a big dent in your budget.

| Risk | Control |
| --- | --- |
| Very long uploads | Maximum duration and size per file, checked on the server |
| Heavy users on cheap plans | Daily and monthly minutes per plan, shown in the user's account |
| Retries on failures | Idempotency key per recording, limited retries with backoff |
| Abuse of free trials | Bot protection on sign-up, transcription only after email verification |
| Unexpected bills | Spending limits and alerts in the OpenAI dashboard, plus your own daily total |

Show users their remaining minutes. People accept limits that are visible; they get angry at features that silently stop.

## Testing Before You Switch

Build a small test set of real recordings with permission: different speakers, accents, background noise, phone microphones and the languages your users speak. Run them through the old and new models, compare results and look specifically at names and numbers. Then test failure paths: a file over the limit, an unsupported format, a network error halfway through upload and a user who has used up their minutes.

## Common Mistakes in AI-Built Transcription Features

- Model names hard-coded in several places, including deprecated ones.
- The OpenAI API key in frontend code.
- No size or duration limits, so large files fail with unclear errors.
- Audio kept forever in a public or broadly readable bucket.
- No information for users or recorded third parties about processing.
- Transcripts presented as perfect, with no way to correct them.

## How LaunchStudio Helps

In a Launch Ready project, we migrate your app off deprecated transcription models, move the API key to server-side secrets, add limits and usage tracking, handle long recordings in the background and set up storage and retention that match your privacy notice. Your Lovable interface stays the same.

LaunchStudio is backed by Manifera's 120+ engineers, who build AI features into production systems for businesses across Europe and Asia. Meet the team at Herengracht 420 in Amsterdam, with development at Manifera's centre on Pho Quang Street in Ho Chi Minh City. See [Manifera's AI development services](https://www.manifera.com/services/custom-software-development/) or [plan a 15-minute call with LaunchStudio](https://launchstudio.eu/en/).

## Example Scenario

### An AI-Native Founder in Action: Voice Notes Days Before the Shutdown

*Illustrative scenario: a composite of issues LaunchStudio commonly finds in projects like this, not a specific client.*

A founder in Leiden runs an app for home care nurses, built with Lovable and Supabase. Nurses dictate visit notes on their phones, and the app turns them into text for the care file. In February 2027 the founder reads about the transcription model shutdown and asks for help.

The review finds `whisper-1` hard-coded in two Edge Functions and one frontend helper, where the OpenAI key was also present. Recordings are stored indefinitely in a bucket readable by every logged-in user of the same agency, and the privacy notice does not mention transcription.

The fix moves all calls to one Edge Function using a configurable model set to the recommended replacement, rotates the exposed key, adds per-nurse daily limits, deletes audio after successful transcription, restricts transcripts to the nurse and their team lead and updates the privacy documentation after a short DPIA.

**Result:** transcription keeps working after the shutdown date, recordings no longer pile up and the agency can explain exactly how voice data is processed.

**Cost & Timeline:** within the Launch Ready range (from €800 to €3,500, fixed price), typically about one week.

## Frequently Asked Questions

### (Scenario: an app built in 2025 or 2026) Will my Whisper-based transcription stop working?

According to OpenAI's documentation, whisper-1, gpt-4o-transcribe, gpt-4o-mini-transcribe, the diarization model and the translations endpoint are deprecated with shutdown on 26 February 2027. Move to the recommended transcription model before then and test with real recordings.

### (Scenario: long meeting recordings) How do I transcribe files larger than 25 MB?

Record in a compressed format such as Opus, and split longer files into chunks at natural pauses. Check each chunk's size, transcribe in order and keep start times to join the text.

### (Scenario: health or coaching notes) Is transcribing voice notes allowed under the GDPR?

Yes, with a clear purpose and legal basis, information for the people recorded, a processor agreement with the transcription provider and limited retention. Sensitive content may require a DPIA.

### (Scenario: an AI feature moving to production) How does Manifera build AI features for clients?

Manifera's engineers keep API keys server-side, make model choices configurable, add usage limits and design storage around privacy requirements. LaunchStudio applies the same approach to Lovable apps.

### (Scenario: a free plan with voice features) How do I stop transcription costs getting out of control?

Limit file size and duration, set daily and monthly minutes per plan, prevent retry loops, protect sign-up from bots and set spending alerts with your AI provider.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Will my Whisper-based transcription stop working?",
      "acceptedAnswer": { "@type": "Answer", "text": "OpenAI lists whisper-1 and the gpt-4o transcription models as deprecated with shutdown on 26 February 2027; migrate and test before then." }
    },
    {
      "@type": "Question",
      "name": "How do I transcribe files larger than 25 MB?",
      "acceptedAnswer": { "@type": "Answer", "text": "Use compressed formats and split long audio at pauses, checking each chunk's size." }
    },
    {
      "@type": "Question",
      "name": "Is transcribing voice notes allowed under the GDPR?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, with a legal basis, transparency, a processor agreement and limited retention; sensitive content may need a DPIA." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera build AI features for clients?",
      "acceptedAnswer": { "@type": "Answer", "text": "Server-side keys, configurable models, usage limits and privacy-aware storage, applied by LaunchStudio to Lovable apps." }
    },
    {
      "@type": "Question",
      "name": "How do I stop transcription costs getting out of control?",
      "acceptedAnswer": { "@type": "Answer", "text": "Limit size and duration, set minutes per plan, avoid retry loops and set spending alerts." }
    }
  ]
}
</script>
