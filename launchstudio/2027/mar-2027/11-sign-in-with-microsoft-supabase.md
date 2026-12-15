---
Title: "Sign In With Microsoft in Supabase: Entra ID Login for B2B Apps Built With Lovable"
Keywords: sign in with microsoft in supabase, microsoft entra id login, azure ad oauth lovable, multitenant entra app, xms_edov claim, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: AI-Native Founder (Non-Technical)
---

# Sign In With Microsoft in Supabase: Entra ID Login for B2B Apps Built With Lovable

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Sign In With Microsoft in Supabase: Entra ID Login for B2B Apps Built With Lovable",
  "description": "How to add Sign in with Microsoft to a Lovable and Supabase app for business customers: single-tenant versus multitenant app registrations, choosing the common or organizations authority, guarding against unverified email domains with the xms_edov claim, identifying users by oid and tid, admin consent and publisher verification.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-03-06",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/sign-in-with-microsoft-supabase" },
  "citation": [
    { "@type": "CreativeWork", "name": "Supabase Docs: Login With Azure (Microsoft)", "url": "https://supabase.com/docs/guides/auth/social-sign-in/auth-azure" },
    { "@type": "CreativeWork", "name": "Microsoft Learn: OpenID Connect on the Microsoft Identity Platform", "url": "https://learn.microsoft.com/en-us/entra/identity-platform/v2-protocols-oidc" },
    { "@type": "CreativeWork", "name": "Microsoft Learn: Convert Single-Tenant App to Multitenant on Microsoft Entra ID", "url": "https://learn.microsoft.com/en-us/entra/identity-platform/howto-convert-app-to-be-multi-tenant" },
    { "@type": "CreativeWork", "name": "Microsoft Learn: ID Token Claims Reference", "url": "https://learn.microsoft.com/en-us/entra/identity-platform/id-token-claims-reference" },
    { "@type": "CreativeWork", "name": "Microsoft Learn: Publisher Verification", "url": "https://learn.microsoft.com/en-us/entra/identity-platform/publisher-verification-overview" }
  ]
}
</script>

Adding Sign in with Microsoft to a Supabase app is one of the first requests founders get when they start selling to businesses. Employees of schools, healthcare organisations, municipalities and most mid-sized companies in Europe already have a Microsoft work account. They do not want another password, and their IT department often prefers that they do not create one. A "Sign in with Microsoft" button removes friction and makes your product look ready for organisations.

Supabase supports Microsoft Entra ID, formerly Azure Active Directory, as a social login provider called Azure. Lovable can wire up the button quickly. The harder part is configuring the Microsoft side correctly: which accounts may sign in, how to identify users reliably, how to avoid an account takeover through unverified email domains and how to get past the consent screens that block employees in many organisations. This guide covers those decisions.

## Key Takeaways

- **Decide which accounts may sign in:** work accounts from any organisation, personal Microsoft accounts, or only one organisation.
- **Most B2B SaaS needs a multitenant app registration** using the `organizations` or `common` authority. App registrations are single-tenant by default.
- **Guard against unverified email domains.** Supabase recommends configuring the optional `xms_edov` claim so it can tell whether the email Entra ID sends is verified.
- **Do not use email as a permanent identifier.** Microsoft states the email claim is not guaranteed to be correct and can change; use `oid` with `tid`.
- **Expect admin consent in many organisations**, and plan publisher verification to avoid consent being blocked.
- **Map tenants to your customer accounts** so people from the same organisation land in the same workspace.

## How the Pieces Fit Together

There are three parties. Your Lovable frontend shows the button and calls Supabase Auth. Supabase Auth acts as the OAuth client that redirects to Microsoft and receives the result. Microsoft Entra ID authenticates the user and issues tokens according to the app registration you create in the Entra admin centre.

That app registration is where most problems come from. It defines which account types are accepted, which redirect URI Supabase uses, which claims appear in tokens and how the consent screen looks. Supabase's Azure guide walks through creating it, setting the redirect URI to your Supabase callback URL, creating a client secret and entering the client ID, secret and, where needed, the tenant URL in the Supabase dashboard.

## What AI Builders Usually Get Wrong

Ask Lovable to "add Microsoft login" and it will usually add a button that calls Supabase's `signInWithOAuth` with the `azure` provider and tell you to paste a client ID and secret into the Supabase dashboard. That part is fine. What is missing is everything on the Microsoft side and everything after the redirect.

Typical gaps: the app registration is created with the default single-tenant setting because the founder tested with their own work account; the requested scopes include broad Microsoft Graph permissions copied from a tutorial; the redirect URI points to a preview URL that changes with every deployment; and the code that runs after sign-in creates a new profile row keyed by email without looking at the tenant. None of this shows up in a demo with one account. All of it shows up in the first pilot with a real customer, usually in front of their IT department.

The fix is not complicated, but it is specific. The steps below follow the order in which we check these setups.

## Step 1: Choose the Supported Account Types

Microsoft's OpenID Connect documentation describes several authorities, and the choice decides who can sign in:

| Authority | Who can sign in | Typical use |
| --- | --- | --- |
| `common` | Work or school accounts from any Entra tenant and personal Microsoft accounts | Products for both businesses and consumers |
| `organizations` | Work or school accounts from any Entra tenant, no personal accounts | B2B SaaS |
| `consumers` | Personal Microsoft accounts only | Consumer apps |
| A specific tenant ID or domain | Only users from that one organisation | Internal tools, a single large customer |

Microsoft notes that web app and API registrations are single-tenant by default. If you leave it that way, only users from your own Microsoft tenant can sign in, and every customer sees an error. For a B2B product sold to many organisations, register a multitenant app and use the `organizations` authority, unless you deliberately want personal Microsoft accounts too.

## Step 2: Guard Against Unverified Email Domains

This is the most important security setting and the one AI-generated setups almost never include. Supabase's documentation warns that Microsoft Entra ID can send unverified email domains in certain cases, which may allow a malicious user to sign in with an email address they do not control and take over an existing account in your app that uses the same address.

According to Supabase, projects may be affected when the OAuth app allows unverified email domains in its authentication behaviours, when it is configured as single-tenant, or when it was created before 20 June 2023. Supabase recommends configuring the optional `xms_edov` claim, for "email domain owner verified", on the app registration's ID token and access token, together with the `email` claim. With that claim present, Supabase Auth can tell with certainty whether the email address is verified.

Add these optional claims in the app registration's token configuration or manifest before launch, and test that sign-in still works for a normal work account.

## Step 3: Identify Users by oid and tid, Not Email

Microsoft's ID token claims reference is explicit: the email claim is present by default only for guest accounts with an email address, can be requested for managed users, and its value is not guaranteed to be correct and can change over time. People get married, companies rebrand domains, and administrators rename accounts.

For identifying a user, Microsoft recommends the `oid` claim, the object ID that is unique for the user across applications within a tenant, together with `tid`, the immutable ID of the tenant the user signs in to. In practice:

- Store `oid` and `tid` on your user profile after the first Microsoft sign-in.
- Use `tid` to know which organisation the user belongs to.
- Treat email as contact information you display and send messages to, not as the key that links accounts.

This matters most when the same person can log in with a password, a magic link and Microsoft. Automatic linking of identities by email is convenient, but combined with unverified domains, it is exactly how account takeovers happen. Link identities only when the email is verified on both sides, or let users link accounts explicitly while logged in.

## Step 4: Map Tenants to Customer Workspaces

Business customers think in organisations. When someone from a hospital signs in with Microsoft for the first time, they should land in the hospital's workspace, not in a new empty account.

A simple model:

- An `organizations` table in your database with a column for the Entra tenant ID.
- When a user signs in with a `tid` that matches a known organisation, add them to that organisation, perhaps with a default role or pending approval.
- When a `tid` is unknown, either create a new organisation for a self-serve product, or show a "your organisation has not been set up yet" page for sales-led products.

Do not use the email domain alone to decide membership. Domains can be shared, as with consultancies working for clients, and as described above, domains are not always verified.

## Step 5: Consent and Publisher Verification

The first time a user from another organisation signs in, Microsoft shows a consent screen listing the permissions your app requests. In many organisations, users are not allowed to consent to third-party apps themselves. Microsoft's documentation on multitenant apps explains that users in any tenant can sign in after consenting, but tenant policies often require an administrator to grant consent for the whole organisation.

Two things reduce friction:

1. **Request minimal permissions.** For sign-in, the standard OpenID scopes such as `openid`, `email` and `profile` are usually enough. Every extra Microsoft Graph permission makes admin approval less likely.
2. **Complete publisher verification.** Microsoft's publisher verification adds a blue verified badge to the consent prompt and helps admins trust the app. Microsoft notes that since November 2020, when risk-based step-up consent is enabled, users cannot consent to most newly registered multitenant apps that are not publisher verified. Verification requires a Microsoft partner account linked to your company, so start early.

Prepare a short page for IT administrators that explains what your app requests, why, and how to grant admin consent. B2B deals stall surprisingly often on this step.

## Step 6: Secrets, Redirects and Environments

- **Client secrets expire.** Entra client secrets have an expiry date. Put a reminder in your calendar well before it, or sign-in breaks for every Microsoft user on that day.
- **Redirect URIs must match exactly.** Add the Supabase callback URL for each environment. Preview deployments with changing URLs need care; usually only a staging environment with a fixed URL should support Microsoft login.
- **Separate app registrations per environment** keep test changes away from production users.

## Supporting Enterprise Customers Later

Sign in with Microsoft is often the first step towards what larger customers call single sign-on. Some will later ask for SAML, automatic provisioning and deprovisioning of users, or enforcement that all their employees must use Microsoft login. Supabase offers SAML SSO on paid plans, and provisioning standards such as SCIM are a separate project.

You do not need those on day one. You do need a data model that already ties users to organisations by tenant, roles inside your app that you can map later, and a way to disable a user quickly when an employee leaves the customer's company.

## Testing Before Launch

- Sign in with a work account from your own tenant and from a second test tenant.
- Try a personal Microsoft account and confirm the behaviour matches your chosen authority.
- Sign in from a test tenant where user consent is disabled and walk through admin consent.
- Confirm `oid` and `tid` are stored and that a changed email does not create a new user.
- Check that the `xms_edov` claim is present in tokens.
- Note the client secret expiry date somewhere the team will see it.

## Common Mistakes in AI-Built Microsoft Login

- A single-tenant registration, so only your own organisation can sign in.
- No `xms_edov` claim, leaving room for account takeover through unverified domains.
- Users identified and linked purely by email.
- Excessive Graph permissions that admins refuse to approve.
- No plan for client secret expiry.
- No mapping from tenant to customer organisation.

## How LaunchStudio Helps

In a Launch Ready or Launch & Grow project, we set up the Entra app registration with the right account types and claims, configure Supabase Auth, store `oid` and `tid`, map tenants to organisations, prepare admin consent documentation and test with multiple tenants. Your Lovable login screen just gains a working Microsoft button.

Behind LaunchStudio is Manifera's team of 120+ engineers, who have built identity and access solutions for organisations across Europe. Meet the team at Herengracht 420 in Amsterdam, with development at Manifera's centre on Pho Quang Street in Ho Chi Minh City. See [Manifera's custom software development](https://www.manifera.com/services/custom-software-development/) or [book a 15-minute call with LaunchStudio](https://launchstudio.eu/en/).

## Example Scenario

### An AI-Native Founder in Action: The School Pilot That Could Not Log In

*Illustrative scenario: a composite of issues LaunchStudio commonly finds in projects like this, not a specific client.*

A founder in Zwolle builds a planning tool for secondary school teachers in Lovable. A pilot with three schools is agreed, and teachers should sign in with their school Microsoft accounts. On the first day, every teacher sees an error, and the IT coordinator of one school says the app would need admin approval anyway.

The review finds a single-tenant app registration, Graph permissions to read calendars and files that nobody uses, users linked by email, and no `xms_edov` claim. Teachers from different schools would all have landed in one shared workspace.

The fix registers a multitenant app with the `organizations` authority, reduces permissions to basic sign-in scopes, adds the `xms_edov` and email claims, stores `oid` and `tid`, maps each school's tenant to its own workspace and provides a one-page admin consent guide.

**Result:** IT coordinators approve the app in minutes, teachers land in their own school's workspace and identities can no longer be linked through unverified email domains.

**Cost & Timeline:** within the Launch Ready range (from €800 to €3,500, fixed price), typically about one week, excluding the time Microsoft needs for publisher verification.

## Frequently Asked Questions

### (Scenario: customers from many companies) Should my Entra app be single-tenant or multitenant?

For a B2B SaaS product used by many organisations, register a multitenant app and usually use the organizations authority. Single-tenant registrations, the default, only allow users from your own tenant.

### (Scenario: a security review) What is the xms_edov claim and why does Supabase recommend it?

It tells Supabase Auth whether the email domain in a Microsoft token is verified by the domain owner. Without it, some configurations may let users sign in with an email they do not control.

### (Scenario: an employee changes their name) How should I identify Microsoft users?

Use the oid claim together with tid. Microsoft states the email claim is not guaranteed to be correct and can change over time.

### (Scenario: selling to larger organisations) How does Manifera handle enterprise login requirements?

Manifera's engineers design user and organisation models around tenants, minimal permissions and clear admin processes, and add SAML or provisioning when customers need it. LaunchStudio applies the same approach at founder scale.

### (Scenario: users see "admin approval required") Why can employees not consent to my app?

Many organisations restrict user consent, and since November 2020 risk-based step-up consent can block consent to unverified multitenant apps. Request minimal permissions, complete publisher verification and give admins clear instructions.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Should my Entra app be single-tenant or multitenant?",
      "acceptedAnswer": { "@type": "Answer", "text": "Multitenant with the organizations authority for B2B SaaS; single-tenant only allows your own tenant." }
    },
    {
      "@type": "Question",
      "name": "What is the xms_edov claim and why does Supabase recommend it?",
      "acceptedAnswer": { "@type": "Answer", "text": "It indicates whether the email domain is verified, preventing sign-in with unverified emails." }
    },
    {
      "@type": "Question",
      "name": "How should I identify Microsoft users?",
      "acceptedAnswer": { "@type": "Answer", "text": "Use oid with tid, not the email claim, which can change." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera handle enterprise login requirements?",
      "acceptedAnswer": { "@type": "Answer", "text": "Tenant-based models, minimal permissions and admin processes, with SAML or provisioning when needed." }
    },
    {
      "@type": "Question",
      "name": "Why can employees not consent to my app?",
      "acceptedAnswer": { "@type": "Answer", "text": "Organisations often restrict consent; use minimal permissions, publisher verification and admin guidance." }
    }
  ]
}
</script>
