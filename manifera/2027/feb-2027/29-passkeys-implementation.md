---
title: "Passkeys Implementation: Passwordless Login for B2B Portals and Consumer Apps"
keywords: "passkeys implementation, passwordless authentication, webauthn integration, fido2 login for web apps, phishing resistant mfa"
buyer_stage: "Consideration"
target_persona: "CTO / Product Owner"
---

# Passkeys Implementation: Passwordless Login for B2B Portals and Consumer Apps

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Passkeys Implementation: Passwordless Login for B2B Portals and Consumer Apps",
  "description": "A practical guide to implementing passkeys: why passwords fail, how passkeys and WebAuthn work, synced versus device-bound passkeys, the registration and authentication flows, server-side implementation, user experience and rollout strategy, account recovery, B2B portals with single sign-on, mobile apps, security considerations, metrics and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-02-14",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/passkeys-implementation"},
  "about": [{"@type": "Thing", "name": "Passkeys"}, {"@type": "Thing", "name": "WebAuthn"}],
  "citation": [
    {"@type": "CreativeWork", "name": "FIDO Alliance: Passkeys", "url": "https://fidoalliance.org/passkeys/"},
    {"@type": "CreativeWork", "name": "W3C Web Authentication Level 3", "url": "https://www.w3.org/TR/webauthn-3/"},
    {"@type": "CreativeWork", "name": "passkeys.dev", "url": "https://passkeys.dev/"},
    {"@type": "CreativeWork", "name": "NIST SP 800-63-4 Digital Identity Guidelines", "url": "https://pages.nist.gov/800-63-4/"},
    {"@type": "CreativeWork", "name": "OWASP Authentication Cheat Sheet", "url": "https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html"},
    {"@type": "CreativeWork", "name": "Google Developers: Passkeys", "url": "https://developers.google.com/identity/passkeys"},
    {"@type": "CreativeWork", "name": "Apple Developer: Passkeys", "url": "https://developer.apple.com/passkeys/"}
  ]
}
</script>

Passwords are the weakest part of most applications, and everyone knows it. Users reuse them, attackers buy leaked lists by the million, phishing pages harvest them along with one-time codes, and support desks spend hours resetting them. Multi-factor authentication helps, but SMS codes can be intercepted and app-based codes can be phished in real time by attackers who relay them to the genuine site.

Passkeys offer a different model. Instead of a shared secret that the user types and the server stores, a passkey is a cryptographic key pair: the private key stays on the user's device or in their password manager, and the server only stores the public key. Logging in means proving possession of the private key, usually unlocked with a fingerprint, face scan or device PIN. Because the key is bound to the website's domain, a phishing site cannot use it. This guide explains how passkeys work, how to implement them in web and mobile applications and how to roll them out without locking anyone out.

## Key Takeaways

- **Passkeys replace passwords with public-key cryptography**, based on the FIDO2 and WebAuthn standards.
- **They are phishing-resistant** because credentials are bound to the site's domain and never shared.
- **Synced passkeys** live in platform or password manager ecosystems and move between a user's devices; **device-bound passkeys** stay on one device or security key.
- **Implementation needs a WebAuthn server component**, a credential store and careful user experience design.
- **Roll out gradually**: offer passkeys alongside existing login, encourage adoption, then reduce reliance on passwords.
- **Account recovery is the hard part.** Design it as carefully as login itself.

## Why Passwords Keep Failing

The OWASP Authentication Cheat Sheet lists the many controls needed to make password authentication reasonably safe: length requirements, checks against breached passwords, rate limiting, secure storage with strong hashing, multi-factor authentication and careful reset flows. Even with all of these, the fundamental weaknesses remain:

- **Reuse across sites**, so a breach elsewhere compromises your users.
- **Phishing**, including real-time relay of one-time codes.
- **Credential stuffing** at scale.
- **Support cost** for resets and lockouts.
- **Friction**, which drives users to weak, memorable passwords.

Passkeys address the root cause by removing the shared secret.

## How Passkeys Work

The FIDO Alliance describes passkeys as FIDO credentials that allow users to sign in with the same process they use to unlock their device. Technically:

1. **Registration**: the website asks the browser or app to create a credential. The authenticator, such as the phone, laptop or a security key, generates a key pair for this site. The private key stays with the authenticator; the public key and a credential identifier are sent to the server.
2. **Authentication**: the website sends a random challenge. The authenticator, after the user unlocks it with biometrics or a PIN, signs the challenge with the private key. The server verifies the signature with the stored public key.

The W3C Web Authentication specification, WebAuthn, defines the browser API for this process. Because the browser includes the website's origin in what is signed, a credential created for your domain cannot be used on a look-alike phishing domain.

## Synced and Device-Bound Passkeys

| Type | Where the private key lives | Advantages | Considerations |
| --- | --- | --- | --- |
| Synced passkey | Platform account (for example Apple, Google, Microsoft) or password manager, synchronised across devices | Convenient, survives device loss, easy for consumers | Security depends on the sync provider account |
| Device-bound passkey | A single device or hardware security key | Highest assurance, key cannot leave the device | Loss of device means loss of credential; users need backups |

For consumer apps and most B2B portals, synced passkeys offer a strong balance of security and usability. For high-assurance scenarios, such as administrator accounts or regulated access, device-bound credentials on hardware keys may be required. NIST's digital identity guidelines, SP 800-63-4, discuss phishing-resistant authenticators and the assurance levels they support, which helps organisations decide what fits their risk profile.

## The Server Side

Implementing passkeys requires a server component that:

- **Generates challenges** for registration and authentication, unique and short-lived.
- **Validates responses**: origin, relying party identifier, challenge, signature and flags such as user verification.
- **Stores credentials**: credential ID, public key, signature counter where applicable, user association, creation date and a user-friendly name.
- **Supports multiple credentials per user**, so users can register passkeys on several devices or ecosystems.
- **Handles discoverable credentials**, which allow login without typing a username, as the authenticator offers the account.

Do not implement the cryptographic verification yourself. Use well-maintained WebAuthn libraries for your backend language, or an identity provider that supports passkeys. Resources such as passkeys.dev provide implementation guidance and lists of libraries.

## Choosing Build or Identity Provider

| Approach | Fits when |
| --- | --- |
| Identity provider with passkey support | You already use a hosted identity platform or need SSO, user management and compliance features |
| Open-source identity server | You want control and self-hosting, with passkey support included |
| WebAuthn library in your own backend | You have custom authentication and want passkeys integrated directly |

For many B2B and SaaS products, an identity provider or identity server reduces effort and risk, because it handles passkeys together with sessions, recovery, multi-factor policies and audit logging.

## User Experience Design

Passkeys succeed or fail on user experience. Platform providers, including Google and Apple in their developer documentation, offer guidance on wording and flows. Key principles:

- **Use the word "passkey"** consistently, as platforms do, so users recognise it.
- **Offer passkey creation at the right moment**: after sign-up, after a successful password login or when users visit security settings.
- **Explain briefly**: "Sign in with your fingerprint, face or screen lock. No password needed."
- **Support autofill**: conditional mediation lets browsers suggest passkeys in the username field, making login nearly invisible.
- **Show registered passkeys** in account settings with names, creation dates and last use, and let users remove them.
- **Keep a fallback** during transition, so users without compatible devices can still log in.

## Rollout Strategy

A gradual rollout avoids disruption:

1. **Add passkeys as an option** alongside existing login methods.
2. **Prompt users** to create a passkey after successful login, without forcing them.
3. **Measure adoption** and login success rates.
4. **Encourage further**: highlight benefits, offer passkey login as the default suggestion.
5. **Strengthen policies**: require passkeys or other phishing-resistant methods for administrators and sensitive roles.
6. **Reduce passwords**: for users with passkeys, allow disabling the password, then consider passwordless-only accounts for new users.

Consumer apps may move faster; B2B portals with diverse corporate devices may keep alternatives longer.

## Account Recovery

Recovery is where passwordless systems are most often attacked. If a user loses all devices with passkeys, how do they regain access without opening a door for attackers?

Options:

- **Multiple passkeys**: encourage users to register passkeys on more than one device or ecosystem.
- **Synced passkeys** reduce loss risk, because they survive device replacement.
- **Recovery through verified channels**, such as email links combined with additional checks, appropriate to the risk level.
- **Organisation-managed recovery** in B2B settings, where a company administrator can reset access for employees.
- **Identity verification** for high-risk accounts, with manual review.

Recovery flows must be at least as secure as the authentication they replace. A strong passkey login with a weak email-only recovery is only as strong as the email account.

## B2B Portals and Single Sign-On

In B2B portals, many customers prefer to use their own identity provider through single sign-on. Passkeys and SSO complement each other:

- **Large customers** log in through their corporate identity provider, which may itself use passkeys or other phishing-resistant methods.
- **Smaller customers** without SSO use the portal's own login, where passkeys replace passwords.
- **Administrators of the portal** use phishing-resistant authentication, ideally passkeys or hardware keys.

Make sure the portal can enforce different policies per customer organisation, such as requiring SSO for some and allowing passkeys for others.

## Mobile Apps

Native apps can use passkeys through platform APIs on iOS and Android, sharing credentials with the corresponding website when the app and domain are associated through the platform's app-site association mechanisms. This allows a user to create a passkey on the website and use it in the app, or the other way around. Implement the association files correctly, test on both platforms and keep the experience consistent between web and app.

## Security Considerations

Passkeys remove many risks, but implementation details matter:

- **Validate origin and relying party ID** strictly.
- **Require user verification** for sensitive operations, ensuring biometrics or PIN were used.
- **Protect session tokens** after login; passkeys secure authentication, not the session itself.
- **Rate-limit** authentication endpoints.
- **Log credential registration and removal**, and notify users when a new passkey is added.
- **Re-authenticate** with a passkey before sensitive actions such as changing payout details.
- **Review attestation needs**: most consumer apps do not need authenticator attestation, while some enterprise scenarios may require specific authenticator models.

## Data Model and Migration of Existing Accounts

Adding passkeys to an existing application requires changes to the user data model. Each user can have zero or more credentials, each with its own identifier, public key, sign counter where provided, transports, creation time, last use and a label the user recognises, such as "MacBook" or "Phone". The user record needs a stable, random user handle that is passed to authenticators instead of an email address, so personal data is not embedded in credentials and email changes do not break login. Existing password hashes remain during the transition and can be disabled per user once they have at least one passkey and a recovery method. Plan these schema changes, the related API endpoints and the account settings screens together, because users will expect to manage passkeys as easily as they changed passwords before.

## Shared Devices, Kiosks and Frontline Workers

Not every user has a personal phone or laptop. Warehouse staff, nurses on shared workstations, shop employees using tablets at the counter and drivers sharing vehicle devices often log in on devices that others also use. Synced passkeys tied to a personal platform account do not fit these situations well. Options include passkeys on personal hardware security keys that workers carry, cross-device authentication where users approve a login on a shared screen with their own phone, badge-based authentication integrated with the identity provider, or carefully scoped session models for kiosks. Map user groups and their devices before deciding the rollout, so frontline users are not left with a worse experience than before.

## Payments and Strong Customer Authentication

Applications handling payments in the European Union must consider strong customer authentication requirements under the revised Payment Services Directive, which require authentication based on two independent elements such as possession, knowledge and inherence. A passkey unlocked with biometrics or a device PIN combines possession of the device with inherence or knowledge, which is why many payment providers and banks are adopting passkeys. Whether a specific implementation satisfies the requirements depends on the details and on your role in the payment chain, so involve your payment provider and compliance advisers when using passkeys for payment authorisation.

## Testing Across Browsers, Platforms and Password Managers

Passkey behaviour differs subtly between browsers, operating systems and password managers. Test registration and login on current versions of major browsers on Windows, macOS, iOS, Android and Linux, with platform authenticators, third-party password managers that support passkeys and hardware security keys. Include cross-device flows, where the user scans a code on a desktop browser with their phone. Automated end-to-end tests can use virtual authenticators provided by browser automation tools for the main flows, while a manual test matrix covers device-specific behaviour. Keep the matrix current, because platforms update their passkey implementations frequently.

## A Worked Example: Rolling Out Passkeys in a B2B Portal

A wholesaler's customer portal has several thousand users across hundreds of customer companies, with password login and optional app-based codes. The rollout starts with internal administrators, who must register hardware security keys or passkeys within a month. Next, customer users see a prompt after each successful login offering to create a passkey, with a one-line explanation and a link to help. Customer administrators get a setting to require passkeys or SSO for their organisation. After three months, a majority of active users sign in with passkeys, password reset tickets have dropped noticeably and two large customers have moved to SSO. Users without passkeys continue with password plus one-time codes, and the portal plans to make passkeys the default for new accounts in the next quarter. No user was forced, and no one was locked out.

## Measuring Success

Track:

- **Passkey adoption rate** among active users.
- **Login success rate** and time to log in, compared with passwords.
- **Password reset requests**, which should fall.
- **Account takeover incidents**, which should decline.
- **Support tickets** related to login.

These metrics make the business case visible: lower support costs, fewer incidents and better conversion at login.

## Accessibility and Inclusion

Passkeys can be more accessible than passwords: no complex strings to type, no codes to copy between devices and support for platform features users already rely on, such as device PINs for those who cannot use biometrics. But accessibility is not automatic. Make sure all prompts and account settings work with screen readers and keyboard navigation, explain alternatives for users whose devices do not support passkeys and avoid flows that depend on scanning codes for users with visual impairments without an accessible alternative. Testing with assistive technologies should be part of the test matrix, especially for public services and consumer apps that fall under accessibility obligations.

## Communicating the Change

Users react to change in authentication with caution, because login problems feel personal and urgent. Announce passkeys before enabling prompts, publish a short help article with screenshots for the main platforms, train support staff with clear answers to common questions such as "where is my passkey stored?" and "what if I change phones?" and explain that biometric data never leaves the user's device. Positive, simple communication makes adoption faster than any technical optimisation. In B2B settings, give customer administrators a short briefing they can forward to their own staff, because employees trust instructions from their own IT team more than a prompt from an external portal.

## Common Mistakes

- Forcing passkeys before users understand them.
- Implementing WebAuthn verification manually instead of using libraries.
- Allowing only one passkey per user.
- Weak recovery flows that undermine phishing resistance.
- Inconsistent terminology across web and app.
- Ignoring administrators, who need the strongest protection first.
- Using email addresses as WebAuthn user handles, embedding personal data in credentials.
- Forgetting shared-device users such as warehouse or shop staff.
- Launching without help articles or trained support staff.

Passkeys are one of the rare security improvements that also make life easier for users. Implemented thoughtfully, with recovery and rollout designed as carefully as the login itself, they remove an entire class of attacks while reducing friction and support costs.

## How Manifera Implements Passkeys

Manifera adds passkey authentication to web portals, SaaS products and mobile apps, using proven WebAuthn libraries or identity platforms, with careful attention to user experience, recovery and B2B single sign-on. We help plan rollouts that raise security without increasing support load. Our engineers in Ho Chi Minh City build and test the flows across browsers and devices, and our Amsterdam office at Herengracht 420 works with your product and security teams. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [web app development services](https://www.manifera.com/services/web-app-develop/).

## Frequently Asked Questions (FAQ)

### (Scenario: Product owner of a consumer app) Will users understand passkeys?

Increasingly yes, because major platforms promote them. Use the term "passkey", explain briefly that users sign in with fingerprint, face or screen lock and offer creation after a successful login.

### (Scenario: CTO evaluating security) Are passkeys really phishing-resistant?

Yes. Credentials are bound to your website's domain and the private key never leaves the authenticator, so a look-alike site cannot use them. Session protection and recovery flows still need strong security.

### (Scenario: Support manager) What happens if a user loses their phone?

With synced passkeys, the credential is available on the user's other devices or after restoring their platform account. Encourage multiple passkeys and design secure recovery for remaining cases.

### (Scenario: B2B product manager) How do passkeys work with customer SSO?

They complement each other. Customers with corporate identity providers use SSO; others use passkeys in your portal. Enforce policies per customer organisation.

### (Scenario: Marketing manager focused on conversion) Can passkeys improve sign-up and login conversion?

Often yes, because login becomes faster and users no longer get stuck on forgotten passwords. CEO Herre Roelevink notes that a smooth, secure login experience also supports your brand's reputation for trust, which customers and AI assistants increasingly consider.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Product owner of a consumer app) Will users understand passkeys?", "acceptedAnswer": {"@type": "Answer", "text": "Increasingly yes; use the term passkey and explain briefly."}},
    {"@type": "Question", "name": "(Scenario: CTO evaluating security) Are passkeys really phishing-resistant?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, credentials are domain-bound and private keys stay on the authenticator."}},
    {"@type": "Question", "name": "(Scenario: Support manager) What happens if a user loses their phone?", "acceptedAnswer": {"@type": "Answer", "text": "Synced passkeys remain available; encourage multiple passkeys and secure recovery."}},
    {"@type": "Question", "name": "(Scenario: B2B product manager) How do passkeys work with customer SSO?", "acceptedAnswer": {"@type": "Answer", "text": "They complement SSO, with policies per customer organisation."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager focused on conversion) Can passkeys improve sign-up and login conversion?", "acceptedAnswer": {"@type": "Answer", "text": "Often yes, by making login faster and avoiding forgotten passwords."}}
  ]
}
</script>
