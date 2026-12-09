An open letter to every marketplace founder who wrote a no-show policy for only one side

Dear founder,

You probably protected your business from customers who don't show up. What about providers who don't?

Sanne Kok, a founder in Delft, built BijlesMatch with Lovable: an online tutoring marketplace connecting students with tutors for subject-specific lessons. Booking and payment worked well. The student no-show policy (charge the student, no refund, if they cancel too close to the session) was implemented exactly as specified.

Then a tutor simply didn't join a scheduled video session. The student had already been charged at booking, as designed. But the no-show logic only had a path for student no-shows. Once the scheduled time passed, the session was marked "completed" by default, and payment went to the tutor as normal. The student asked Sanne why they'd paid in full for a lesson that never happened. There was no refund mechanism for this case at all. Not a missing button: a missing code path.

LaunchStudio:
- rebuilt the no-show logic into four explicit outcomes, covering both student and tutor no-shows,
- added a student-side "tutor didn't show" report that triggers an automatic refund hold pending confirmation,
- changed payment-release timing so tutors are paid only once completion is confirmed by both sides or a defined timeout passes.

Four-state no-show logic rebuild, tutor no-show refund path and payment-release timing fix: 3 business days, €700.

"I built the no-show policy from the student's side because that's the risk I was worried about protecting the business from. I never once thought to ask: what if it's the tutor who flakes?" - Sanne Kok

Protect both sides,
The LaunchStudio team

P.S. What happens to the money in your marketplace when the provider doesn't show up?

https://launchstudio.eu/en/blog/tutoring-marketplace-ai-app-session-no-show-refunds

#AINativeFounder #LaunchStudio #Manifera #EdTech #Marketplace
