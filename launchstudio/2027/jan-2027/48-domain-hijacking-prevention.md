---
Title: "Domain Hijacking Prevention: Registrar Lock, DNSSEC and Renewal Discipline for Your SaaS"
Keywords: domain hijacking prevention, registrar lock nl domain, sidn nl control registry lock, dnssec saas domain, subdomain takeover dangling dns, LaunchStudio, Manifera
Buyer Stage: Awareness
Target Persona: AI-Native Founder (Non-Technical)
---

# Domain Hijacking Prevention: Registrar Lock, DNSSEC and Renewal Discipline for Your SaaS

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Domain Hijacking Prevention: Registrar Lock, DNSSEC and Renewal Discipline for Your SaaS",
  "description": "A founder-friendly guide to protecting the domain your app, email and payments depend on: how domains get hijacked or lost, registrar account security, transfer locks and registry locks such as SIDN's .nl Control, DNSSEC, renewal and expiry risks, dangling DNS records and subdomain takeover, CAA records, ownership in the company's name and a checklist for AI-built products.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-01-24",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/domain-hijacking-prevention" },
  "citation": [
    { "@type": "CreativeWork", "name": "SIDN: Extra protection for your domain name can save a lot of trouble", "url": "https://sidn.nl/en/news-and-blogs/extra-protection-for-your-domain-name-can-save-a-lot-of-trouble" },
    { "@type": "CreativeWork", "name": "ICANN: EPP Status Codes", "url": "https://www.icann.org/resources/pages/epp-status-codes-2014-06-16-en" },
    { "@type": "CreativeWork", "name": "MDN: Subdomain takeovers", "url": "https://developer.mozilla.org/en-US/docs/Web/Security/Subdomain_takeovers" },
    { "@type": "CreativeWork", "name": "RFC 8659: DNS Certification Authority Authorization (CAA) Resource Record", "url": "https://www.rfc-editor.org/rfc/rfc8659" }
  ]
}
</script>

Your domain is the most important asset you probably think about least. Your app, your marketing site, your login emails, your password resets, your invoices and your payment provider's webhooks all depend on it. If someone else gains control of it, even for an afternoon, they can send your customers to a fake login page, receive your password reset emails and intercept your business email. If it simply expires, you can lose it permanently. Domain hijacking prevention is a small amount of setup that protects everything else you built.

This guide explains how domains are lost or taken and the specific steps that protect a young SaaS, including options for .nl domains.

## Key Takeaways

- **Most domain incidents start at the registrar account**: weak passwords, no two-factor authentication, an old email address or a former employee's account.
- **Transfer locks stop unauthorised transfers**; **registry locks**, such as SIDN's .nl Control, add a stronger layer for critical domains.
- **DNSSEC** protects visitors from forged DNS answers.
- **Expiry is the silent killer**: enable auto-renewal, keep payment details current and monitor expiry dates.
- **Dangling DNS records** can let attackers take over your subdomains.
- **Register domains in the company's name**, not in a freelancer's or co-founder's personal account.

## How Domains Get Lost or Hijacked

**Registrar account takeover.** An attacker logs into your registrar account through a reused password or a phished login and changes DNS records, contact details or transfers the domain away.

**Social engineering.** Someone convinces the registrar's support team that they are the owner.

**Expiry.** A renewal fails because the card expired or the reminder email went to an old address. After grace periods, the domain can be registered by someone else, including services that specialise in catching expired domains.

**DNS provider compromise.** If DNS is hosted separately from the registrar, that account is another target.

**Subdomain takeover.** A DNS record still points to a service you no longer use, such as an old app on a hosting platform, and an attacker claims that resource and serves content on your subdomain.

**Ownership disputes.** The domain is registered in a freelancer's or former co-founder's name, and they leave.

## Step 1: Secure the Registrar Account

- Use a strong, unique password stored in a password manager.
- Enable two-factor authentication, preferably with an authenticator app or security key rather than SMS.
- Use a company email address that will survive staff changes, ideally a role address like `domains@` that forwards to more than one person, but is not itself on the domain at risk if possible, or at least has a recovery path.
- Remove accounts of people who no longer need access.
- Review registrar notifications and security settings once a quarter.

SIDN, the registry for .nl, has highlighted two-factor authentication on registrar portals as one of the measures that help protect domain owners.

## Step 2: Lock Transfers

Domains have status codes that control what can be changed. ICANN's overview of EPP status codes explains, for example, that a client transfer prohibition prevents the domain from being transferred to another registrar until the lock is removed. Most registrars offer a "transfer lock" or "registrar lock" setting. Turn it on for every production domain.

For country-code domains like .nl, procedures differ, but registrars typically offer equivalent protections.

## Step 3: Consider a Registry Lock for Critical Domains

A registrar lock lives at your registrar, so it can be changed by anyone who controls your registrar account or convinces the registrar's staff. A registry lock sits one level higher, at the registry that operates the top-level domain. For .nl, SIDN offers a registry lock service called .nl Control. As SIDN explains, with a registry lock in place, important changes to a registration require extra verification with the registrant, which protects against hacks of the registrar or DNS operator.

Registry locks involve manual procedures, so changes take longer and may cost extra. They make most sense for the domain your login, payments and email depend on, once your product has paying customers.

## Step 4: Enable DNSSEC

DNSSEC adds cryptographic signatures to DNS records, so resolvers can verify that answers come from the authoritative source and have not been forged. It protects users against some DNS spoofing attacks. Many registrars and DNS providers support it with a few clicks. The .nl zone has been an early and broad adopter of DNSSEC. If your DNS provider and registrar support it, enable it, and keep it working when you change DNS providers, because a broken DNSSEC configuration can make your domain unreachable.

## Step 5: Never Let It Expire

- Enable auto-renewal.
- Renew for several years at a time for your main domain.
- Use a company card with a long expiry date, and update it before it expires.
- Put the expiry date in a shared calendar with reminders a month ahead.
- Monitor expiry with an external check, many uptime monitoring tools offer domain expiry alerts.
- Make sure renewal emails go to an address someone reads.

## Step 6: Clean Up Dangling DNS Records

MDN's article on subdomain takeovers explains the risk: when a DNS record, often a CNAME, points to a resource at a third-party service that you have deleted, an attacker may be able to create a resource with the same name and serve content on your subdomain. In AI-built products this happens when:

- An old preview or prototype app on a hosting platform was deleted but `beta.yourapp.nl` still points to it.
- A marketing landing page on a site builder was cancelled, but `lp.yourapp.nl` remains.
- A storage bucket or CDN endpoint was removed, but its DNS record was not.

List every DNS record, check what each points to and remove anything that is no longer in use. Make DNS cleanup part of decommissioning any service.

## Step 7: Add CAA Records

Certification Authority Authorization records, standardised in RFC 8659, let you specify which certificate authorities may issue TLS certificates for your domain. Adding CAA records for the authorities your hosting providers use makes it harder for an attacker to obtain a certificate for your domain from another authority. Check which authorities your hosting, CDN and email providers need before adding them.

## Separate Registrar and DNS Thoughtfully

Many founders host DNS at the registrar, others at a CDN or hosting provider. Either can work. What matters is that both accounts are secured equally, that you know which one is authoritative and that changes are documented. When moving DNS between providers, lower record TTLs a day in advance, copy every record including email and verification records, keep DNSSEC consistent and verify after the switch.

## Step 8: Protect Email on Your Domain

Your domain also carries your email. Configure SPF, DKIM and DMARC so others cannot easily send email pretending to be you, and so your transactional emails are trusted. A hijacked domain can redirect your incoming email, so registrar security protects your inbox as well as your website.

## Step 9: Own It Properly

The domain should be registered in your company's name, with company contact details, in an account the company controls. If a freelancer, agency or co-founder registered it personally, transfer it now, while relationships are good. Store the registrar account in the company password manager with at least two people able to access it.

## Look-Alike Domains

Attackers do not always need your domain; a similar one works for phishing. Consider registering common misspellings and the main alternative extensions for your brand, such as the .com and .eu versions of a .nl domain, and redirect them to your site. You cannot register every variation, but owning the obvious ones and monitoring new registrations that contain your brand name reduces the risk. If a look-alike domain is used for phishing, report it to the registrar and, for .nl domains, follow SIDN's information on dealing with malicious domain names.

## Your Hosting and Builder Accounts

Your domain points to hosting: Lovable, Vercel, Netlify or another platform. Whoever controls those accounts controls what visitors see on your domain. Apply the same discipline there: company-owned accounts, two-factor authentication, at least two administrators and access reviews. A secure registrar with an insecure hosting account still leaves the front door open.

## Step 10: Know What to Do If It Happens

If you lose control of your domain or DNS:

1. Contact your registrar's abuse or security team immediately, with proof of ownership.
2. For .nl domains, SIDN provides information and procedures for registrants; contact your registrar first.
3. Revoke and rotate credentials for the registrar, DNS provider and email.
4. Inform customers if they could have been redirected or received phishing emails.
5. Check whether certificates were issued for your domain without your knowledge, using certificate transparency search tools.
6. Document the incident and assess GDPR obligations if personal data could have been intercepted.

## Who Should Hold the Keys

Decide who in your company is responsible for the domain: usually the founder plus one other trusted person. Write down where the registrar and DNS accounts are, how two-factor recovery works and what to do if one of you is unavailable. A domain protected so well that nobody can access it in an emergency is its own kind of risk.

## A Checklist

| Item | Done? |
| --- | --- |
| Domain registered in the company's name | |
| Registrar account with strong password and 2FA | |
| At least two people can access the registrar account | |
| Transfer lock enabled | |
| Registry lock considered for the main domain | |
| DNSSEC enabled and tested | |
| Auto-renewal on, multi-year renewal, valid company card | |
| Expiry monitoring and calendar reminder | |
| All DNS records reviewed, dangling ones removed | |
| CAA records for your certificate authorities | |
| SPF, DKIM and DMARC configured | |
| Incident steps written down | |

## How LaunchStudio Helps

Domain and DNS setup is part of every Launch Ready project: we move domains into company ownership, secure registrar and DNS accounts, enable locks and DNSSEC, review and clean DNS records, add CAA, configure email authentication and set up expiry monitoring. For Launch & Grow customers, DNS and certificate monitoring are included in the €49 monthly plan.

LaunchStudio brings Manifera's enterprise-grade engineering to the founder economy, with 11+ years of experience operating production systems for clients such as Vodafone and TNO. Meet us at Herengracht 420 in Amsterdam; operations work is done at Manifera's development centre on Pho Quang Street in Ho Chi Minh City. See [Manifera's about page](https://www.manifera.com/about-us/) or [book a 15-minute call](https://launchstudio.eu/en/).

## Real example

### An AI-Native Founder in Action: A Sailing School and a Subdomain Nobody Remembered

Erik Lammers runs an online booking site for a sailing school on the IJsselmeer near Hoorn, built in Lovable. Students book courses and pay a deposit; instructors see their schedule. The .nl domain had been registered years earlier by a friend who built the school's first website, under his personal registrar account, with renewal reminders going to his email.

Erik discovered the problem when a student emailed a screenshot of `zomer.zeilschool...nl`, an old summer campaign subdomain, showing a page advertising a dubious online casino. The DNS record still pointed to a deleted page on a website builder, which someone else had claimed. A week later, Erik's friend mentioned that he had nearly missed the domain renewal because his card had expired.

LaunchStudio helped Erik transfer the domain into the sailing school's company name at a registrar account protected by two-factor authentication, with access for Erik and his business partner. The team removed the dangling campaign record and four other unused records, enabled DNSSEC and the registrar's transfer lock, added CAA records for the certificate authorities used by the hosting provider, configured SPF, DKIM and DMARC and set up multi-year auto-renewal with expiry monitoring. Erik discussed SIDN's .nl Control registry lock with the registrar and decided to apply it once online bookings made up most of the school's revenue.

**Result:** The casino page disappeared the same day the record was removed, and a scan of all DNS records found no other dangling entries. Erik now receives an alert a month before any expiry and knows exactly who controls the domain.

> *"I never thought of the domain as something that could be taken. A forgotten campaign page turned into a casino ad on our own address. Now the domain is ours, locked and watched."*
> - **Erik Lammers, Owner, Zeilschool Westfriesland (Hoorn)**

**Cost & Timeline:** €900 Launch Ready project, completed in 2 working days, with the dangling record removed on day one.

## Frequently Asked Questions

### What is the difference between a registrar lock and a registry lock?

A registrar lock is set at your registrar and prevents transfers until you remove it in your account. A registry lock, such as SIDN's .nl Control for .nl domains, is set at the registry and requires extra verification for important changes, protecting you even if your registrar account or the registrar is compromised.

### Is DNSSEC necessary for a small SaaS?

It is a valuable layer that protects visitors against forged DNS answers, and it is easy to enable with most providers. Test it after enabling and keep it in mind when changing DNS providers, because a broken configuration can make the domain unreachable.

### What is a subdomain takeover?

A DNS record points to a third-party resource you no longer use, and someone else claims that resource and serves content on your subdomain. Removing unused DNS records when you decommission services prevents it.

### How does Manifera manage domains for clients?

Manifera's operations teams keep domains in clients' names, secure registrar and DNS accounts, enable locks and DNSSEC, monitor expiry and certificates and clean up DNS when services are retired. LaunchStudio applies this routine to founders' products.

### Can a domain incident affect SEO and AI visibility?

Yes. Spam on a hijacked subdomain, redirects to malicious sites or a domain that briefly expires can damage rankings and trust, and AI answer engines may avoid citing affected pages. CEO Herre Roelevink calls the domain "the foundation every other investment stands on", and protecting it is cheap compared to rebuilding reputation.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What is the difference between a registrar lock and a registry lock?",
      "acceptedAnswer": { "@type": "Answer", "text": "A registrar lock sits at the registrar; a registry lock such as .nl Control sits at the registry with extra verification." }
    },
    {
      "@type": "Question",
      "name": "Is DNSSEC necessary for a small SaaS?",
      "acceptedAnswer": { "@type": "Answer", "text": "It is a valuable, easy layer; test it and maintain it when changing providers." }
    },
    {
      "@type": "Question",
      "name": "What is a subdomain takeover?",
      "acceptedAnswer": { "@type": "Answer", "text": "Someone claims a third-party resource your dangling DNS record still points to." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera manage domains for clients?",
      "acceptedAnswer": { "@type": "Answer", "text": "Client-owned domains, secured accounts, locks, DNSSEC, monitoring and DNS cleanup." }
    },
    {
      "@type": "Question",
      "name": "Can a domain incident affect SEO and AI visibility?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes; spam, redirects or expiry damage rankings and trust." }
    }
  ]
}
</script>
