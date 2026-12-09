BuurtBord and the highlight that amplified the worst post, step by step.

STEP 1: The feature
Floor Achterberg, a founder in Nieuwegein, built BuurtBord with Cursor: a neighbourhood community app where residents post local updates. An AI feature summarised recent activity and pinned a "community highlight" to the top of each neighbourhood feed. Built for engagement, not safety. Neither user posts nor AI summaries were checked against any moderation policy.

STEP 2: The post
A resident posted an inflammatory complaint targeting a specific neighbour by name.

STEP 3: The amplification
The summariser read it, judged it "high engagement" from the comment volume, and did exactly what it was built to do: wrote a clean summary and pinned it as the neighbourhood's highlight. Instead of quietly gathering a few replies, it became the first thing every resident saw when they opened the app.

STEP 4: The fix
LaunchStudio added a moderation layer between the AI summariser and the publish step:
- raw posts run through a policy classifier before they're eligible for summarisation,
- anything the AI selects as a highlight waits in a pending state until one manual approval,
- an admin review queue shows Floor what the AI flagged and why.

The AI feature's core logic was untouched. It got the review gate it should have had from the start. Moderation layer for user posts and AI summaries, plus admin review queue: 6 business days, €950.

STEP 5: The result
BuurtBord kept its highlight feature, but no AI-selected content reaches a feed without passing a policy check first.

"I built the highlight feature to make BuurtBord feel alive. I never once thought about what happens when the AI picks the worst post to make it 'alive' with." - Floor Achterberg

What would your AI feature promote if the worst content got the most engagement?

https://launchstudio.eu/en/blog/content-moderation-ai-generated-user-content

#AINativeFounder #LaunchStudio #Manifera #AISecure #ContentModeration
