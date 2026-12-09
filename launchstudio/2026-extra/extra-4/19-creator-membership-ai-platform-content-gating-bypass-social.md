CreatorClub's decorative paywall, by the numbers.

One membership platform
Lieke Hermans, a founder in Amersfoort, built CreatorClub with Bolt: creators publish premium video content for paying subscribers. Signup, Stripe billing and the members-only library all worked in her own testing. Logged in: videos. Not a member: paywall.

One casual remark
A paying member mentioned, almost in passing, that they could open a video by pasting its URL into a new browser tab. No login required.

One simple pattern
Video URLs were sequential and predictable.

Zero server-side checks
The video files were served from public storage, with nothing checking who was requesting them. The membership gate existed entirely in the frontend.

Three fixes
Premium video delivery moved behind an authenticated endpoint that verifies active membership on every request. Static, predictable URLs replaced with short-lived signed URLs generated per session. A full audit of the platform's other storage and API routes for the same unauthenticated pattern.

4 business days, €850
Signed URL access control, authenticated media delivery and storage and API route audit. Premium content can no longer be reached with a shared or guessed URL.

"A member telling me, almost casually, that they could just paste a link and skip login entirely - that's the moment I realized my paywall was decorative." - Lieke Hermans

Could someone open your premium content just by pasting its URL?

https://launchstudio.eu/en/blog/creator-membership-ai-platform-content-gating-bypass

#AINativeFounder #LaunchStudio #Manifera #AppSec #IndieHacker
