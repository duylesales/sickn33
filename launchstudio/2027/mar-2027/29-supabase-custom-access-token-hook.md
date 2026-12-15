---
Title: "Supabase Custom Access Token Hook: Roles in the JWT Without Security Holes"
Keywords: supabase custom access token hook, supabase custom claims, supabase role based access control, supabase jwt roles, supabase auth hooks, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: AI-Native Founder (Non-Technical)
---

# Supabase Custom Access Token Hook: Roles in the JWT Without Security Holes

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Supabase Custom Access Token Hook: Roles in the JWT Without Security Holes",
  "description": "How the Supabase custom access token hook adds roles and other custom claims to the JWT, how to use them in row level security, and the traps AI-built apps fall into: roles in user_metadata, stale claims after role changes, oversized tokens, missing grants and hook timeouts.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-03-15",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/supabase-custom-access-token-hook" },
  "citation": [
    { "@type": "CreativeWork", "name": "Supabase Docs: Custom Access Token Hook", "url": "https://supabase.com/docs/guides/auth/auth-hooks/custom-access-token-hook" },
    { "@type": "CreativeWork", "name": "Supabase Docs: Auth Hooks", "url": "https://supabase.com/docs/guides/auth/auth-hooks" },
    { "@type": "CreativeWork", "name": "Supabase Docs: Custom Claims and Role-based Access Control (RBAC)", "url": "https://supabase.com/docs/guides/api/custom-claims-and-role-based-access-control-rbac" },
    { "@type": "CreativeWork", "name": "Supabase Docs: Row Level Security", "url": "https://supabase.com/docs/guides/database/postgres/row-level-security" },
    { "@type": "CreativeWork", "name": "RFC 7519: JSON Web Token (JWT)", "url": "https://datatracker.ietf.org/doc/html/rfc7519" }
  ]
}
</script>

The Supabase custom access token hook is the official way to put information such as a user's role, plan or organisation into the token your app sends with every request. Once it is there, your row level security policies and frontend can read it without extra database lookups. Founders usually discover it when their Lovable or Bolt app needs "admins" and "members", or when the AI tool suggested storing the role somewhere it does not belong. Done well, it makes role-based access fast and clean. Done poorly, it creates a token a user can upgrade themselves, or one that keeps granting admin rights after you removed them.

This guide explains how the hook works, how to use custom claims safely and the mistakes we most often see in AI-generated Supabase projects.

## Key Takeaways

- **The custom access token hook runs before Supabase issues a token** and can add, change or remove claims.
- **Never base authorisation on `user_metadata`.** Users can change it themselves with `supabase.auth.updateUser()`.
- **Store roles in a protected table** and read them in the hook, or use `app_metadata`, which users cannot edit.
- **Claims are only as fresh as the token.** Role changes do not appear until the token is refreshed, so keep critical checks in the database too.
- **Grant the hook to `supabase_auth_admin` only** and revoke it from `anon`, `authenticated` and `public`.
- **Keep the token small and the hook fast**: Postgres hooks have two seconds to complete.

## What the Hook Does

Every time a user signs in or refreshes their session, Supabase Auth issues a JSON Web Token (JWT), the format defined in RFC 7519. Your app sends this token with requests, and Supabase uses its claims, such as `sub` (the user ID) and `role`, to apply row level security.

Supabase Auth hooks let you change the default authentication flow at specific points. According to Supabase's documentation, a hook can be a Postgres function, which takes a JSONB event and returns a JSONB object without the request leaving your project, or an HTTP endpoint, such as an Edge Function, that receives a JSON payload.

The custom access token hook receives the user ID, the claims about to go into the token and the authentication method used, such as password, OAuth, magic link or token refresh. It returns the updated claims. Supabase lists required claims that must remain, including `iss`, `aud`, `exp`, `iat`, `sub`, `role`, `aal`, `session_id`, `email`, `phone` and `is_anonymous`, and optional ones such as `app_metadata`, `user_metadata` and `amr`.

## Where Roles Should and Should Not Live

AI-generated code often stores the user's role in the place that is easiest to write from the frontend, which is exactly the wrong place.

| Location | Who can change it | Safe for authorisation? | Notes |
| --- | --- | --- | --- |
| `user_metadata` (`raw_user_meta_data`) | The user, via `updateUser()` | No | Supabase explicitly warns against using it in policies |
| `app_metadata` (`raw_app_meta_data`) | Only your server or service role | Yes | Fine for simple, rarely changing roles |
| A `user_roles` table with no user access | Only admins via controlled functions | Yes | Best for multiple roles, organisations and audit trails |
| A frontend state variable | Anyone with developer tools | No | Useful for showing or hiding buttons, never for security |
| A custom claim added by the hook | Only the hook | Yes, if the source is safe | Only as fresh as the token |

The Supabase row level security documentation is direct: a policy that relies on the `user_metadata` claim can create security issues because this information can be modified by authenticated end users. `raw_app_meta_data` cannot be updated by the user, so it is a suitable place for authorisation data.

## A Safe Hook Setup Step by Step

Supabase's role-based access control guide demonstrates the pattern with a `user_roles` table and a `user_role` claim. In outline:

1. **Create a roles table**, for example `public.user_roles` with `user_id` and `role`. Enable row level security and give `anon` and `authenticated` no policies, because nothing in the browser should read or write it directly.
2. **Write the hook function.** It looks up the user's role in the table and sets it as a claim, returning the modified event.
3. **Grant access to the Auth service only.** The hook runs as the `supabase_auth_admin` role, so grant execute on the function and select on the roles table to `supabase_auth_admin`, and revoke execute from `authenticated`, `anon` and `public`. Supabase applies these grants automatically when you configure a Postgres function as a hook in the dashboard, but migrations should state them explicitly.
4. **Add a policy so `supabase_auth_admin` can read the table** if row level security is enabled on it.
5. **Enable the hook** under Authentication, Hooks in the dashboard, or in the local configuration for development.
6. **Read the claim in policies** using `auth.jwt()`, or through a helper such as the `authorize` function shown in the Supabase guide, which checks the role's permissions from a permissions table.

A simplified version of the hook:

```sql
create or replace function public.custom_access_token_hook(event jsonb)
returns jsonb
language plpgsql
stable
as $$
declare
  claims jsonb;
  user_role text;
begin
  select role into user_role
  from public.user_roles
  where user_id = (event->>'user_id')::uuid;

  claims := event->'claims';
  claims := jsonb_set(claims, '{user_role}', coalesce(to_jsonb(user_role), 'null'::jsonb));
  return jsonb_set(event, '{claims}', claims);
end;
$$;
```

## The Stale Claim Problem

A token is a snapshot. The Supabase documentation gives the example of removing a user from a team and updating `app_metadata`: the change will not be reflected in `auth.jwt()` until the user's token is refreshed. The same applies to roles added by the hook.

In practice, that means a demoted admin keeps admin rights until their access token expires, often up to an hour with default settings. For many apps this is acceptable. For high-impact permissions, such as billing, deleting data or managing other users, it is not.

Ways to handle it:

- **Check critical permissions against the database**, not only the token. A security definer helper that reads the current role from the roles table, used in the policy for sensitive actions, always reflects the latest state.
- **Shorten access token lifetime** if your app can handle more frequent refreshes.
- **Sign the user out of all sessions** when their role is reduced, so they must sign in again and receive a new token.
- **Use the claim for user experience**, such as showing the admin menu, and the database for enforcement where it matters.

## Keeping Tokens Small

Every claim you add travels with every request. Supabase's documentation notes that some browsers limit each cookie to 4,096 bytes, which matters when you use server-side rendering frameworks that store the session in cookies. Large names, many claims from OAuth providers and long avatar URLs can push tokens over the limit, which breaks sign-in in confusing ways.

The custom access token hook can also make tokens smaller: Supabase documents a "minimal JWT" example that keeps only the listed claims. Good rules:

- Add identifiers and short role names, not lists of permissions or whole profile objects.
- Avoid copying `user_metadata` into tokens unless you need it.
- Check token size after adding claims, especially for users who signed in with Microsoft or Google.

## Performance and Failure Modes

The hook runs on every sign-in and every token refresh. Supabase's auth hooks documentation states that Postgres hooks have two seconds to complete and HTTP hooks should complete in five seconds; on timeout or error, sign-in fails. A slow hook does not just slow your app; it locks people out.

- Keep the hook to a single indexed lookup.
- Index the `user_id` column of your roles table.
- Avoid calling external services from a Postgres hook.
- For HTTP hooks, verify the webhook signature headers using the Standard Webhooks libraries, as the documentation recommends, and keep the endpoint fast.
- Return the original event unchanged when no role is found, rather than raising an error, unless blocking sign-in is the intended behaviour.

## Using Claims Safely in the Frontend

Your Lovable or Bolt frontend can decode the access token to show or hide features based on the role. That is fine for user experience. It is never a security control: anyone can change what the browser renders. Every action that matters must be enforced by row level security, a security definer function with checks, or a server-side route that verifies the token. A good test is to call your API directly as a member, with the admin buttons hidden in the interface, and confirm that admin actions still fail.

## Multi-Tenant Apps and Organisation Claims

Business software often needs more than a single role per user. A consultant may be an admin in one client organisation and a viewer in another. AI tools typically handle this by putting a single `role` value in the token, which cannot express it correctly.

There are two reasonable designs:

- **Active organisation in the token.** The user chooses which organisation they are working in, and the hook adds the active organisation ID and the role in that organisation. Switching organisation requires refreshing the session so the hook runs again. Policies check that the row's organisation matches the claim.
- **Memberships checked in the database.** The token carries only the user ID, and policies check a memberships table through a small security definer helper. This is always current and handles many organisations, at the cost of a lookup per query, which an index keeps cheap.

Many apps combine them: the token tells the frontend what to show, and the database decides what the user may actually do. Whichever you choose, make sure the active organisation in the token comes from the hook reading a protected memberships table, never from a value the user can set.

## Testing the Hook Before You Rely on It

Because the hook sits in the sign-in path, test it deliberately:

- Sign in as users with each role and decode the token to confirm the claim.
- Sign in as a user with no row in the roles table and confirm sign-in still works.
- Change a user's role and confirm when the new claim appears.
- Try to change your own role through `updateUser()` and through the API, and confirm nothing changes.
- Run the same tests locally with the Supabase CLI before enabling the hook in production.

## Migrating an Existing App to the Hook

Most founders add the hook to an app that already has users. A safe migration order avoids locking anyone out:

1. Create the roles table and copy existing roles into it from wherever they live today, such as `user_metadata` or a `profiles` column.
2. Deploy the hook function with its grants, but do not enable it yet. Test it locally and on a staging project.
3. Enable the hook and confirm new sign-ins receive the claim, while old policies still work.
4. Update policies one table at a time to use the new claim or database check, testing each change.
5. Remove the old role field from `user_metadata` and from any frontend code that sets it.
6. Ask users to sign in again, or wait for tokens to refresh, before removing compatibility code.

Keep a short rollback note: disabling the hook in the dashboard restores default tokens immediately if something goes wrong.

## Common Mistakes With the Supabase Custom Access Token Hook

- Storing roles in `user_metadata`, which users can edit.
- Forgetting to grant `supabase_auth_admin` access to the roles table, so the hook fails and sign-in breaks.
- Leaving the hook function executable by `anon` or `authenticated`.
- Relying on token claims for actions that must reflect immediate role changes.
- Adding large objects to the token and breaking cookie-based sessions.
- Treating frontend role checks as security.

## How LaunchStudio Helps

LaunchStudio moves roles out of user-editable metadata, sets up a protected roles table and a fast, tested custom access token hook, rewrites policies to use claims where appropriate and database checks where freshness matters, and verifies that no user can promote themselves. We work in your existing Supabase project and AI-generated codebase.

LaunchStudio is powered by Manifera, a software development company with over 11 years of experience building production systems. Manifera's regional office on Tras Street in Singapore and its development teams in Ho Chi Minh City support clients across Europe and Asia. Learn more about [Manifera's custom software development](https://www.manifera.com/services/custom-software-development/) or [plan a 15-minute call with LaunchStudio](https://launchstudio.eu/en/).

## Example Scenario

### An AI-Native Founder in Action: The Member Who Made Themselves Admin

*Illustrative scenario: a composite of issues LaunchStudio commonly finds in projects like this, not a specific client.*

A founder in Zwolle runs a team scheduling tool for care organisations, built with Lovable and Supabase. Roles are stored in `user_metadata`, set during onboarding, and policies check `auth.jwt() -> 'user_metadata' ->> 'role' = 'admin'`. A curious team member discovers that calling `updateUser()` from the browser console with `role: admin` gives them access to every schedule and the billing page.

The fix creates a `user_roles` table per organisation, migrates existing roles, adds a custom access token hook that sets the active organisation and role as claims, rewrites policies to use those claims for reading and a database check for billing and user management, revokes direct access to the roles table and signs out users whose roles change.

**Result:** users can no longer change their own role, and removing an admin takes effect immediately for sensitive actions.

**Cost & Timeline:** within the Launch Ready range (from €800 to €3,500, fixed price), typically one to two weeks.

## Frequently Asked Questions

### (Scenario: adding admin and member roles) What is the Supabase custom access token hook?

It is an auth hook that runs before Supabase issues an access token. It receives the user ID and claims and returns modified claims, so you can add values such as a role or organisation to the JWT.

### (Scenario: roles stored during onboarding) Can I store user roles in user_metadata?

No. Users can update user_metadata themselves, so policies based on it can be bypassed. Use a protected roles table read by the hook, or app_metadata, which users cannot change.

### (Scenario: removing someone's admin rights) Why does a removed admin still have access?

Claims are fixed until the token is refreshed. Check sensitive permissions against the database, shorten token lifetimes or sign the user out when roles change.

### (Scenario: building multi-tenant B2B software) How does Manifera design access control for business applications?

Manifera's engineers design role and organisation models with database-enforced authorisation and auditability. LaunchStudio applies the same approach to AI-built Supabase apps.

### (Scenario: sign-in suddenly failing) Why would the hook break sign-in?

Common causes are missing grants for supabase_auth_admin, errors in the function, slow queries exceeding the two-second limit for Postgres hooks or tokens too large for cookies.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What is the Supabase custom access token hook?",
      "acceptedAnswer": { "@type": "Answer", "text": "An auth hook that modifies JWT claims before Supabase issues an access token." }
    },
    {
      "@type": "Question",
      "name": "Can I store user roles in user_metadata?",
      "acceptedAnswer": { "@type": "Answer", "text": "No, users can edit it. Use a protected roles table or app_metadata." }
    },
    {
      "@type": "Question",
      "name": "Why does a removed admin still have access?",
      "acceptedAnswer": { "@type": "Answer", "text": "Claims last until token refresh; check sensitive actions in the database." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera design access control for business applications?",
      "acceptedAnswer": { "@type": "Answer", "text": "With database-enforced role and organisation models; LaunchStudio applies this to AI-built apps." }
    },
    {
      "@type": "Question",
      "name": "Why would the hook break sign-in?",
      "acceptedAnswer": { "@type": "Answer", "text": "Missing grants, function errors, timeouts or oversized tokens." }
    }
  ]
}
</script>
