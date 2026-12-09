Coachruimte: the day an HR director opened the wrong file (dramatized, real facts)

HR DIRECTOR: Roos, I'm testing your platform before we sign. I can open a coach's session notes about one of my managers.
ROOS: You shouldn't be able to.
HR DIRECTOR: Well, I can.

Roos Hendriksen runs a leadership coaching practice in Amsterdam with seven coaches, mostly for companies that buy coaching programmes for their managers. She built Coachruimte with Lovable and Supabase: managers book sessions, coaches write notes, companies get invoices and HR sees budget use.

ROOS: What else is wrong?
ENGINEER: The notes table lets any user in the same company read notes, HR included. Session packages are a single counter that sometimes goes negative when two bookings happen at once. Late cancellations are handled by hand. Coaches double-book because the platform can't see their Outlook calendars. And intake questionnaires, with answers about stress and burnout, are emailed to coaches as plain text.
ROOS: Confidentiality is the whole point of coaching.
ENGINEER: Then the access model is where we start.

LaunchStudio's rebuild, 14 business days, €5,800:
- Notes visible only to the coach who wrote them. Action points the coach explicitly shares are visible to the manager.
- HR limited to budget and usage reports, without names of topics or content.
- Notes encrypted at rest, with access logged.
- Packages as a credit ledger: reserved at booking, consumed at completion, the 48-hour late cancellation rule applied automatically, plus expiry dates.
- Google or Outlook calendar sync for coaches.
- Intake answers kept in the platform, with explicit consent and coach-only access.
- A clear explanation for managers of what their employer can see.

Epilogue: after reviewing the new access model, the same HR director's company signed a programme for 40 managers. Over the following year, the practice delivered around 1,300 sessions through the platform, with no double bookings and no disputes about remaining credits.

"Confidentiality is the whole basis of coaching. The platform has to protect it as strictly as the coaches do." - Roos Hendriksen

Who in your customer's organisation can read what your users wrote?

https://launchstudio.eu/en/blog/coaching-platform-sessions-packages-and-payments

#Coaching #HRTech #Confidentiality #SaaS #AIFounder #LaunchStudio #Manifera
