---
Title: "OAuth PKCE and the State Parameter: Securing Connect-Your-Account Features in AI-Built Apps"
Keywords: oauth pkce and the state parameter, oauth csrf state, pkce s256 code verifier, rfc 9700 oauth security best practice, connect your account oauth integration, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: AI-Native Founder (Non-Technical)
---

# OAuth PKCE and the State Parameter: Securing Connect-Your-Account Features in AI-Built Apps

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "OAuth PKCE and the State Parameter: Securing Connect-Your-Account Features in AI-Built Apps",
  "description": "How to secure OAuth integrations such as connect your Google, HubSpot or Xero account in apps built with Lovable, Bolt, v0 or Cursor: what the state parameter and PKCE protect against, current recommendations from RFC 9700, exact redirect URI matching, storing and refreshing tokens safely and minimal scopes.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-03-11",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/oauth-pkce-and-state-parameter" },
  "citation": [
    { "@type": "CreativeWork", "name": "IETF RFC 9700: Best Current Practice for OAuth 2.0 Security", "url": "https://datatracker.ietf.org/doc/rfc9700/" },
    { "@type": "CreativeWork", "name": "IETF RFC 7636: Proof Key for Code Exchange", "url": "https://datatracker.ietf.org/doc/html/rfc7636" },
    { "@type": "CreativeWork", "name": "IETF RFC 6749: The OAuth 2.0 Authorization Framework", "url": "https://datatracker.ietf.org/doc/html/rfc6749" },
    { "@type": "CreativeWork", "name": "OAuth.net: PKCE", "url": "https://oauth.net/2/pkce/" },
    { "@type": "CreativeWork", "name": "OWASP Cheat Sheet: OAuth 2.0 Security", "url": "https://cheatsheetseries.owasp.org/cheatsheets/OAuth2_Cheat_Sheet.html" }
  ]
}
</script>

OAuth PKCE and the state parameter are two small pieces of an OAuth flow that AI-generated code often leaves out. They matter most in a feature many founders build sooner or later: "connect your account". Your users click "Connect Google Calendar", "Connect HubSpot" or "Connect Xero", approve access on the provider's page and land back in your app, which can now read or write data in their account. The AI writes the redirect, the callback and the token exchange, and it works.

What often goes missing is the protection against someone else completing that flow. Without a proper state check, an attacker can trick a logged-in user into linking the attacker's account, or the other way round. Without PKCE, an intercepted authorisation code can be exchanged by someone who should not have it. The IETF's current OAuth security guidance, RFC 9700, published in January 2025, makes both measures standard practice. This guide explains them in plain terms and shows what a secure connect flow looks like.

## Key Takeaways

- **In connect-your-account features, your app is the OAuth client.** You are responsible for the client-side security of the flow.
- **The state parameter ties the callback to the user who started the flow.** Generate it randomly, store it server-side and check it on return.
- **PKCE binds the authorisation code to your client session.** Use the S256 method; RFC 9700 requires PKCE for public clients and recommends it for confidential ones.
- **Redirect URIs must match exactly.** RFC 9700 requires authorisation servers to use exact string matching.
- **Store tokens encrypted on the server**, never in the browser, and handle refresh token rotation.
- **Request minimal scopes** and give users a clear way to disconnect.

## How a Connect-Your-Account Flow Works

The OAuth 2.0 authorisation code flow, defined in RFC 6749, has four steps for a typical integration:

1. Your app redirects the user to the provider's authorisation page with your client ID, requested scopes and a redirect URI.
2. The user logs in at the provider and approves access.
3. The provider redirects back to your redirect URI with an authorisation code.
4. Your server exchanges the code for an access token, and usually a refresh token, by calling the provider's token endpoint with your client credentials.

Between steps 1 and 3, the user's browser carries the flow from your site to the provider and back. That journey is where attacks happen: a callback can be forged, a code can leak through logs, browser history or a malicious app, and a user can be lured into a flow started by someone else.

## The State Parameter: Who Started This?

Imagine your app has a "Connect bank feed" feature. An attacker starts the flow with their own account at the provider, stops just before the redirect back to your app, and sends the resulting callback link to a victim who is logged into your app. If your callback accepts any code, the victim's account in your app is now connected to the attacker's bank feed or accounting account. Depending on the integration, the attacker might receive data the victim uploads, or the victim might see fake data. This is a cross-site request forgery against the OAuth callback.

The state parameter prevents it. Before redirecting, your server generates a random, unguessable value, stores it linked to the current user's session and includes it in the authorisation request. The provider returns it unchanged. Your callback checks that the returned state matches the one stored for this session, and rejects the request otherwise. The value should be single-use and expire after a few minutes.

AI-generated code commonly omits state, uses a constant value, or puts the user ID in it without any randomness. Each of those defeats the purpose. The OWASP OAuth 2.0 cheat sheet lists proper state handling, or equivalent protection, among the essential client protections.

## PKCE: Binding the Code to Your Session

PKCE, Proof Key for Code Exchange, is defined in RFC 7636. It was originally designed for mobile and single-page apps that cannot keep a client secret, but it is now recommended for all clients.

It works like this:

1. Before redirecting, your app creates a random secret called the code verifier and stores it with the session.
2. It sends a hash of the verifier, the code challenge, with the authorisation request, using the method S256.
3. When exchanging the authorisation code, your server sends the original verifier.
4. The provider hashes the verifier and checks that it matches the challenge from step 2. If someone else obtained the code, they cannot exchange it without the verifier.

RFC 9700 states that public clients must use PKCE and that its use is recommended for confidential clients. It also notes that clients can rely on the CSRF protection provided by PKCE once they have confirmed that the authorisation server supports PKCE, although many teams keep the state check as well for clarity and defence in depth. OAuth.net summarises the same direction: PKCE is now recommended for every type of OAuth client.

Use S256, not the plain method. Plain sends the verifier itself as the challenge and gives little protection.

## Exact Redirect URIs

Redirect URI validation is the provider's job, but your configuration decides how strict it can be. RFC 9700 requires authorisation servers to compare redirect URIs using exact string matching, with a narrow exception for localhost ports in native apps.

In practice:

- Register the full, exact callback URL for each environment, such as `https://app.example.com/oauth/hubspot/callback`.
- Avoid wildcard or prefix-based redirect configurations if the provider still allows them.
- Do not let your callback redirect onward to a URL taken from a query parameter without strict validation, or you create an open redirect that can leak codes.

Preview deployments with changing URLs are a common headache. Usually, only production and a fixed staging URL should be registered. Test OAuth integrations on staging, not on every preview.

## Sign-In With a Provider Versus Connecting an Account

Founders sometimes confuse two different uses of OAuth. "Sign in with Google" uses OpenID Connect to prove who the user is, and in a Supabase app, Supabase Auth acts as the client and handles state, PKCE and nonce checks for you. "Connect your Google Calendar" is different: your own code requests access to the user's data at Google and must store tokens to use later. That second flow is usually written by the AI from scratch, outside Supabase Auth, and that is where the missing protections appear.

The distinction also matters for scopes and reviews. Sign-in typically needs only basic profile scopes. Data access needs specific API scopes, and providers such as Google, Microsoft and Xero may require an app review before you can request sensitive scopes from users outside your own organisation. Plan that review time into your launch.

## Why the Implicit Flow Is No Longer Acceptable

Older tutorials and some AI suggestions still use the implicit grant, where the access token comes back directly in the URL fragment of the redirect. RFC 9700 explains that changes in browser behaviour and the many ways URLs leak have undermined that model, and recommends the authorisation code flow with PKCE instead. If your code reads an access token from `window.location.hash` after an OAuth redirect, it is using an outdated pattern and should be rebuilt around the code flow, with the exchange happening on your server.

## Where the Flow Should Run

For a Lovable or Supabase app, the safest design keeps the sensitive parts on the server:

| Step | Where | Notes |
| --- | --- | --- |
| Generate state and PKCE verifier | Edge Function | Store both linked to the user and expiry |
| Redirect to provider | Browser, via URL returned by the function | Contains state and code challenge, no secrets |
| Callback | Edge Function or server route | Verify state, check session, exchange code with verifier and client secret |
| Store tokens | Database, encrypted, server-only access | Never returned to the browser |
| Use tokens | Edge Functions acting for the user | Refresh when needed |

The client secret for the provider must live in Edge Function secrets. If AI-generated code performs the token exchange in the browser with a client secret, that secret is public, and anyone can impersonate your app to the provider.

## Storing and Refreshing Tokens

Access tokens and refresh tokens grant access to your users' accounts at other services. Treat them as sensitive:

- Store them in a table that only server-side functions can read, protected by row level security that denies client access.
- Encrypt them at rest, for example with a key stored in your secrets or a database vault feature.
- Record which user and organisation each connection belongs to, the scopes granted and when it was last refreshed.
- Handle refresh token rotation. Many providers issue a new refresh token on each refresh and invalidate the old one. If you fail to save the new token, the connection breaks silently.
- Handle revocation: when the provider returns an invalid grant error, mark the connection as disconnected and ask the user to reconnect.

## Minimal Scopes and Clear Disconnects

Request only the scopes your feature needs. If you only read calendar availability, do not request full calendar write access. Narrow scopes make provider app reviews easier, reduce consent friction and limit damage if tokens leak.

Give users a visible list of connections in their settings, showing the provider, connected account, scopes and connection date, and a "Disconnect" button that revokes tokens at the provider where possible and deletes them from your database.

## Testing a Connect Flow

- Start a flow, then complete the callback in a different browser session and confirm it is rejected because the state does not match.
- Reuse a callback URL a second time and confirm it fails.
- Tamper with the state value and confirm rejection.
- Check that the code exchange includes the PKCE verifier and that the provider rejects the exchange without it, where you can test this.
- Confirm that no token or client secret appears in browser storage, network responses or logs.
- Revoke access at the provider and confirm your app shows the connection as disconnected.

## Common Mistakes in AI-Built OAuth Integrations

- No state parameter, or a predictable one.
- No PKCE, or the plain method.
- Token exchange in the browser with the client secret.
- Access tokens stored in local storage.
- Refresh tokens overwritten incorrectly, breaking connections after the first refresh.
- Wildcard redirect URIs or open redirects in the callback.
- Broad scopes requested "just in case".

## How LaunchStudio Helps

In a Launch Ready project, we rebuild connect-your-account flows with state and PKCE handled server-side, move client secrets into Edge Function secrets, store tokens encrypted with proper refresh handling, narrow scopes and add a connections page with disconnect support. Your Lovable or v0 interface keeps its buttons; the flow behind them becomes safe.

Behind LaunchStudio is Manifera's team of 120+ engineers, who build integrations and identity flows for clients across Europe and Asia. Meet the team at Herengracht 420 in Amsterdam, with development at Manifera's centre on Pho Quang Street in Ho Chi Minh City. See [Manifera's custom software development](https://www.manifera.com/services/custom-software-development/) or [plan a 15-minute call with LaunchStudio](https://launchstudio.eu/en/).

## Example Scenario

### An AI-Native Founder in Action: The Accounting Connection That Linked the Wrong Account

*Illustrative scenario: a composite of issues LaunchStudio commonly finds in projects like this, not a specific client.*

A founder in Dordrecht runs an invoicing assistant for freelancers, built with Lovable and Supabase, with a "Connect your accounting software" feature. During a partner's security review, a tester shows that a callback link generated with the tester's own accounting account can be sent to a logged-in user, whose app account then silently connects to the tester's books.

The review finds no state parameter, no PKCE, the token exchange running in the browser with the client secret in a frontend environment variable, tokens stored in a table readable by the client and connections breaking after the first refresh.

The fix moves the whole flow into two Edge Functions with random single-use state and S256 PKCE, rotates and secures the client secret, stores tokens encrypted in a server-only table, saves rotated refresh tokens correctly and adds a connections page with disconnect.

**Result:** forged callbacks are rejected, tokens never reach the browser and connections stay alive through refreshes.

**Cost & Timeline:** within the Launch Ready range (from €800 to €3,500, fixed price), typically about one week per provider integration.

## Frequently Asked Questions

### (Scenario: a connect Google account button) What does the OAuth state parameter protect against?

It ties the callback to the user who started the flow. Without it, an attacker can trick a logged-in user into completing a flow the attacker started, linking the wrong external account to the victim's account.

### (Scenario: a server-side integration with a client secret) Do I need PKCE if I have a client secret?

RFC 9700 recommends PKCE for confidential clients too, and requires it for public clients. It binds the authorisation code to your session so an intercepted code cannot be exchanged by someone else. Use the S256 method.

### (Scenario: tokens for third-party accounts) Where should OAuth tokens be stored?

On the server, encrypted, in a table the client cannot read. Never in local storage or browser-readable tables. Save rotated refresh tokens each time you refresh.

### (Scenario: integrations for business customers) How does Manifera build OAuth integrations for clients?

Manifera's engineers run OAuth flows server-side with state and PKCE, keep secrets and tokens encrypted, request minimal scopes and monitor connection health. LaunchStudio applies the same approach to AI-built apps.

### (Scenario: preview deployments) Why does my OAuth integration fail on preview URLs?

Providers require exact redirect URI matches, as RFC 9700 recommends. Register fixed URLs for production and staging, and test OAuth there rather than on changing preview URLs.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What does the OAuth state parameter protect against?",
      "acceptedAnswer": { "@type": "Answer", "text": "Forged callbacks that link the wrong external account to a user." }
    },
    {
      "@type": "Question",
      "name": "Do I need PKCE if I have a client secret?",
      "acceptedAnswer": { "@type": "Answer", "text": "RFC 9700 recommends it for confidential clients and requires it for public clients; use S256." }
    },
    {
      "@type": "Question",
      "name": "Where should OAuth tokens be stored?",
      "acceptedAnswer": { "@type": "Answer", "text": "Encrypted on the server in client-inaccessible tables, saving rotated refresh tokens." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera build OAuth integrations for clients?",
      "acceptedAnswer": { "@type": "Answer", "text": "Server-side flows with state and PKCE, encrypted tokens, minimal scopes and monitoring." }
    },
    {
      "@type": "Question",
      "name": "Why does my OAuth integration fail on preview URLs?",
      "acceptedAnswer": { "@type": "Answer", "text": "Redirect URIs must match exactly; use fixed production and staging URLs." }
    }
  ]
}
</script>
