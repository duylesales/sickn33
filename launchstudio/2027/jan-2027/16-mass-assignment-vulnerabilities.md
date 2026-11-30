---
Title: "Mass Assignment Vulnerabilities: When Users Can Make Themselves Admin"
Keywords: mass assignment vulnerabilities, mass assignment supabase, broken object property level authorization, user can change role, column level security, LaunchStudio, Manifera
Buyer Stage: Awareness
Target Persona: AI-Native Founder (Non-Technical)
---

# Mass Assignment Vulnerabilities: When Users Can Make Themselves Admin

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Mass Assignment Vulnerabilities: When Users Can Make Themselves Admin",
  "description": "A non-technical explanation of mass assignment vulnerabilities in AI-built apps: how a user can change fields they should never touch, such as role, plan, credits or approval status, why Row Level Security on rows does not protect individual columns, how to spot the problem in your own app and the fixes that close it for good.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-01-08",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/mass-assignment-vulnerabilities" },
  "citation": [
    { "@type": "CreativeWork", "name": "OWASP Cheat Sheet Series: Mass Assignment", "url": "https://cheatsheetseries.owasp.org/cheatsheets/Mass_Assignment_Cheat_Sheet.html" },
    { "@type": "CreativeWork", "name": "OWASP API Security Top 10 2023: API3 Broken Object Property Level Authorization", "url": "https://owasp.org/API-Security/editions/2023/en/0xa3-broken-object-property-level-authorization/" },
    { "@type": "CreativeWork", "name": "Supabase Docs: Column Level Security", "url": "https://supabase.com/docs/guides/database/postgres/column-level-security" }
  ]
}
</script>

Imagine a member of your app opening their profile page, changing their name and clicking save. Now imagine them doing the same thing, but adding one extra line to the request: `"role": "admin"`. If your app saves it, that member is now an administrator. They can see every user, change every setting and perhaps delete everything. This is called mass assignment, and mass assignment vulnerabilities are among the most common serious bugs we find in AI-built apps. They require no hacking skill beyond opening the browser's developer tools.

This article explains the problem without jargon, shows how to check whether your app has it and what the fix looks like.

## What Mass Assignment Means

Most apps let users update their own records: their profile, their organisation's settings, an order they are editing. The screen shows some fields, such as name, phone and address. Behind the screen, the app sends those fields to the database.

Mass assignment happens when the app accepts **any** field the browser sends, not just the fields the screen shows. The browser is under the user's control. They can add fields the screen never displayed: role, plan, credits, verified status, approval flags, prices, the owner of a record.

OWASP has a cheat sheet dedicated to mass assignment, and its API Security Top 10 groups the problem under "Broken Object Property Level Authorization": the user is allowed to access the object, but not every property of it.

## Why AI-Built Apps Are Especially Prone to It

Tools such as Lovable and Bolt often let the browser talk directly to the database through Supabase. A profile update in generated code typically looks like "update the profiles row where id equals the current user, with these values". The values come straight from the form.

To make that safe, someone has to decide which columns users may change. AI tools usually protect **which rows** a user can update, thanks to Row Level Security policies such as "users can update their own profile". They rarely protect **which columns** within that row can change. That gap is exactly where mass assignment lives.

There is a second reason. AI tools tend to store important flags in the same table as everyday profile data, because it is convenient: `profiles` holds name, avatar, phone **and** role, plan, credits and `is_verified`. One table, one update policy, one open door.

## Real Fields We Have Seen Changed

| Field | What the user gains |
| --- | --- |
| `role` or `is_admin` | Full administrative access |
| `plan` or `subscription_status` | Paid features without paying |
| `credits` or `balance` | Unlimited usage of AI features or services |
| `is_verified` or `kyc_status` | Trust badges without verification |
| `approved` on listings or reviews | Publishing without moderation |
| `price` on an order or quote | Paying less |
| `organisation_id` or `owner_id` | Moving into another customer's organisation |
| `created_at` or `expires_at` | Extending trials or memberships |

Each of these was a single extra field in a request.

## How to Check Your Own App in Ten Minutes

You can do this yourself, in a test account, without any special tools.

1. **Log in as a normal user** in a test environment or with a test account.
2. **Open developer tools** in your browser and go to the Network tab.
3. **Edit your profile** or another record you own, and click save.
4. **Find the request** that saved the data. Look at what was sent.
5. **Check which table it updated.** If the request goes to Supabase, the URL shows the table name.
6. **Look at that table's columns** in your Supabase dashboard. Are there columns such as role, plan, credits or approval flags in the same table?
7. **If yes, ask a developer to test** whether a modified request can change them. Many browsers let you copy a request and resend it with changes.

If the table contains sensitive columns and the update policy only checks that the row belongs to the user, assume the problem exists until proven otherwise.

## The Fixes, From Simplest to Strongest

### Fix 1: Separate Sensitive Data Into Its Own Table

The cleanest structural fix is to move sensitive fields out of user-editable tables. Keep `profiles` for things users may change, such as display name, avatar and phone. Put roles in a `user_roles` table, subscription status in a `subscriptions` table and credits in a `credit_balances` table. Then write policies so users can **read** these tables for themselves but cannot **write** to them. Only server-side code, such as a verified payment webhook or an admin function, updates them.

This also makes your data model easier to understand and audit.

### Fix 2: Restrict Columns With Database Privileges

If restructuring is not possible right away, Postgres can restrict updates per column. Supabase's documentation on column-level security explains how to grant update permissions only on specific columns for a role. Users can then update `full_name` and `phone`, but an attempt to update `role` is rejected by the database itself.

Column-level privileges are powerful but easy to forget when adding new columns, so document them and test them.

### Fix 3: Validate With Policies or Triggers

A Row Level Security `WITH CHECK` clause can compare the new row with conditions, and a database trigger can reject updates that change protected columns, for example "raise an error if `role` changes and the caller is not an admin". This keeps the rule close to the data, so it applies no matter which part of the app sends the update.

### Fix 4: Use Server Functions With an Allow-List

For updates that go through your own server code, accept only a defined set of fields. Instead of passing the request body straight to the database, pick the allowed fields explicitly: name, phone, address. Ignore everything else. OWASP's cheat sheet describes this allow-list approach as the primary defence in frameworks that bind request data to objects.

The same applies to creating records. A user creating an order should not be able to set its price, status or owner; those are set by the server.

## Creating Records Is Just as Risky

Mass assignment is not limited to updates. When a user creates something, such as an order, a booking, a listing or a review, the request may include fields the user should never set. Common examples:

- A new order with `status: "paid"` or a `total` lower than the real price.
- A new listing with `approved: true`, skipping moderation.
- A new review with a `user_id` belonging to someone else, posted in their name.
- A new team member record with `role: "owner"`.

The rule is the same: the server or database sets these values, not the browser. Use database defaults for status fields, derive ownership from the logged-in user rather than from the request, calculate prices on the server and reject inserts that try to set protected columns. Row Level Security `WITH CHECK` clauses are useful here, for example to require that `user_id` equals the current user on insert.

## Organisations and Teams Make It Worse

In apps where users belong to organisations or teams, the most damaging field is often the one that links a record to an organisation. If a user can change `organisation_id` on a record they own, they may be able to move it into another customer's organisation, or, in some designs, gain access to that organisation's data by changing their own membership record. Multi-tenant apps should treat membership and organisation links as protected data, managed only through invitation flows and server-side checks.

## Questions to Ask a Developer or Supplier

If someone else builds or maintains your app, ask:

1. Which tables can users write to directly, and which columns can they change?
2. Where are roles, plans and credits stored, and who can update them?
3. Is there a test that tries to change those fields as a normal user?
4. Do API responses contain fields the screen does not show?

Clear answers mean the risk is understood. Vague answers mean it is worth a review.

## What About Reading Data?

The mirror problem is excessive data exposure: the app returns more fields than the screen needs. A list of team members that includes every member's email, phone and internal notes, even though the screen only shows names. Users can see the full response in developer tools.

Fix it the same way: select only the columns needed, use views that expose only public fields, or separate private data into its own table with stricter policies.

## Why "Hidden in the Interface" Is Not Security

Founders sometimes say: "But there is no button to change the role." That is true, and it does not matter. The interface is just one client. The database and API accept requests from anything that can send them: modified browser requests, scripts, command-line tools. Security decisions must be enforced where the data lives, not where the buttons are.

This is the single most important mindset shift for founders building with AI tools: everything the browser does, the user can change.

## Preventing It in Future Prompts

Add project instructions for your AI tool:

- "Sensitive fields such as role, plan, credits, status and ownership never live in tables users can update."
- "Users may only update explicitly allowed columns. Enforce this in the database."
- "Plan and credit changes happen only in server-side code triggered by verified payment events or admin actions."

And add a test: a normal user attempts to change their role, plan and credits through a direct request, and the test expects all three to fail.

## How LaunchStudio Helps

Mass assignment checks are part of every Launch Ready security review. We map every table users can write to, move sensitive fields into protected tables or lock them with column privileges and triggers, review insert and update paths in server code for allow-lists, trim responses that expose too much and add tests that try the attacks. We keep your frontend unchanged.

LaunchStudio brings Manifera's enterprise-grade engineering to the founder economy. Manifera has 11+ years of experience, 160+ delivered projects and clients such as Vodafone and TNO. Our Amsterdam office at Herengracht 420 is where you meet us; engineers at Manifera's development centre on Pho Quang Street in Ho Chi Minh City carry out reviews and fixes. Read about [Manifera's team](https://www.manifera.com/about-us/) or [book a free 15-minute call](https://launchstudio.eu/en/).

## Real example

### An AI-Native Founder in Action: The Rowing Club Member Who Booked Every Boat

Thijs van Dam built a membership and boat-booking app for rowing clubs in North Holland in Lovable with Supabase. Members book boats for training sessions; coaches can book on behalf of crews and see everyone's certifications; board members manage memberships and fees. All of this was stored in one `profiles` table, with columns for name and phone, but also `role`, `boat_certifications` and `membership_paid_until`. The update policy allowed members to update their own profile row.

At one club, a member who was a software tester by profession noticed that the profile update request could include any column. He gave himself the coach role and a certification for the club's expensive racing boats, then reported it to the board instead of using it. The same request could have extended `membership_paid_until` by a year.

LaunchStudio moved roles into a `club_roles` table, certifications into a `certifications` table writable only by coaches through a server function that checks their role, and membership dates into a `memberships` table updated only by board actions and payment webhooks. Column-level privileges now limit profile updates to name, phone, emergency contact and photo. A trigger rejects any attempt to change protected values in legacy columns during the transition. Team-member lists now return only names and boat certifications, not phone numbers, unless the viewer is a coach. Tests attempt each attack with a normal member account on every release.

**Result:** The attacks the tester demonstrated now fail at the database. Three clubs that had been hesitant about storing members' data in a new app signed up after Thijs shared the review summary with them.

> *"There was no button for 'make me coach', so I thought it was impossible. It turned out one extra word in a request was enough. Now the database itself says no."*
> - **Thijs van Dam, Founder, Roeiplanner (Alkmaar)**

**Cost & Timeline:** €1,250 Launch Ready project, completed in 4 working days.

## Frequently Asked Questions

### Doesn't Row Level Security already prevent this?

Row Level Security decides which rows a user can read or change. It does not, by itself, decide which columns within an allowed row can change. Mass assignment happens inside rows the user is allowed to update, so you need column-level rules, separate tables or validation as well.

### How do I know if my app is affected?

Look for tables that users can update and that also contain sensitive fields such as role, plan, credits, status or ownership. If the update policy only checks that the row belongs to the user, a developer should test whether those fields can be changed through a modified request.

### Is it enough to remove the field from the form?

No. The form is only one way to send requests. The database must reject changes to protected fields regardless of where the request comes from.

### How does Manifera approach permissions in enterprise systems?

Manifera's engineers model permissions explicitly: who may read and change which data, enforced in the database and API, not just in the interface. LaunchStudio applies the same principle to founder apps, often in a few days of focused work.

### What would Herre Roelevink tell a founder who just discovered this in their app?

CEO Herre Roelevink would tell them not to panic, but not to wait either: fix the access rules first, check whether anyone used the gap, then add a test so it cannot come back. Discovering it yourself, before a customer or an attacker does, is the good outcome.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Doesn't Row Level Security already prevent this?",
      "acceptedAnswer": { "@type": "Answer", "text": "RLS controls rows, not columns within an allowed row; you need column rules, separate tables or validation." }
    },
    {
      "@type": "Question",
      "name": "How do I know if my app is affected?",
      "acceptedAnswer": { "@type": "Answer", "text": "Check user-updatable tables for sensitive fields and test modified requests." }
    },
    {
      "@type": "Question",
      "name": "Is it enough to remove the field from the form?",
      "acceptedAnswer": { "@type": "Answer", "text": "No; the database must reject changes to protected fields." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera approach permissions in enterprise systems?",
      "acceptedAnswer": { "@type": "Answer", "text": "By modelling and enforcing permissions in the database and API, not just the interface." }
    },
    {
      "@type": "Question",
      "name": "What would Herre Roelevink tell a founder who just discovered this in their app?",
      "acceptedAnswer": { "@type": "Answer", "text": "Fix access rules first, check for misuse, then add a test so it cannot return." }
    }
  ]
}
</script>
