---
title: "Electronic Signature Integration Under eIDAS: Simple, Advanced and Qualified Signatures in Your Software"
keywords: "electronic signature integration, eidas electronic signature, qualified electronic signature software, e-signature api integration, advanced electronic signature"
buyer_stage: "Consideration"
target_persona: "CTO / Legal Operations Manager"
---

# Electronic Signature Integration Under eIDAS: Simple, Advanced and Qualified Signatures in Your Software

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Electronic Signature Integration Under eIDAS: Simple, Advanced and Qualified Signatures in Your Software",
  "description": "A practical guide to integrating electronic signatures into business software under the EU eIDAS framework: simple, advanced and qualified signatures and seals, choosing the right level per document, trust service providers and trusted lists, signature formats, integration patterns with signing APIs, embedded and remote signing, identity verification, audit trails, long-term validation, eIDAS 2 and the European Digital Identity Wallet, privacy, a worked example and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-03-10",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/electronic-signature-integration-eidas"},
  "about": [{"@type": "Legislation", "name": "eIDAS Regulation"}, {"@type": "Thing", "name": "Electronic signature"}],
  "citation": [
    {"@type": "CreativeWork", "name": "European Commission: eIDAS Regulation", "url": "https://digital-strategy.ec.europa.eu/en/policies/eidas-regulation"},
    {"@type": "CreativeWork", "name": "European Commission: Discover eIDAS", "url": "https://digital-strategy.ec.europa.eu/en/policies/discover-eidas"},
    {"@type": "CreativeWork", "name": "EU Trusted Lists browser", "url": "https://eidas.ec.europa.eu/efda/tl-browser/"},
    {"@type": "CreativeWork", "name": "European Commission: eSignature building block", "url": "https://ec.europa.eu/digital-building-blocks/sites/display/DIGITAL/eSignature"},
    {"@type": "CreativeWork", "name": "Digital Signature Service (DSS) library", "url": "https://github.com/esig/dss"},
    {"@type": "CreativeWork", "name": "Docusign Developer Center", "url": "https://developers.docusign.com/"},
    {"@type": "CreativeWork", "name": "Adobe Acrobat Sign API documentation", "url": "https://developer.adobe.com/acrobat-sign/docs/"},
    {"@type": "CreativeWork", "name": "GDPR Article 5", "url": "https://gdpr-info.eu/art-5-gdpr/"}
  ]
}
</script>

Signing a contract should be the easiest step in a sale. Yet in many organisations it is the slowest: a PDF is generated, emailed, printed, signed, scanned and emailed back, then someone renames the file and uploads it to the right folder, if they remember. Deals stall for days, employment contracts arrive after the first working day and nobody can quickly prove which version was signed.

Electronic signatures solve this, but integrating them well involves more than adding a "sign here" button. In the European Union, the eIDAS framework defines types of electronic signatures with different legal weight, a system of trust service providers and trusted lists, and rules for cross-border recognition. Choosing the right signature level for each document, integrating a signing provider cleanly and preserving evidence for years are engineering decisions with legal consequences. This guide explains how to approach electronic signature integration in business software under eIDAS.

## Key Takeaways

- **eIDAS defines simple, advanced and qualified electronic signatures**, plus electronic seals for organisations. A qualified signature has the equivalent legal effect of a handwritten signature.
- **Choose the signature level per document type**, based on legal requirements and risk, with legal advice.
- **Use a trust service provider** through its API rather than building signing cryptography yourself.
- **Integrate the full lifecycle**: document generation, signer identity, signing ceremony, status events, storage and validation.
- **Preserve evidence**: signed documents, audit trails and validation data for long-term verification.
- **Follow eIDAS 2 developments**, including the European Digital Identity Wallet, which will enable new signing flows.

## The eIDAS Framework in Brief

The eIDAS Regulation, presented by the European Commission on its digital strategy pages, establishes a legal framework for electronic identification and trust services across the EU. For signatures, it distinguishes:

| Type | Description | Legal position |
| --- | --- | --- |
| Simple electronic signature (SES) | Any data in electronic form attached to or associated with other data, used to sign, such as a typed name or a click on "I agree" | Cannot be denied legal effect solely because it is electronic; evidential value depends on circumstances |
| Advanced electronic signature (AdES) | Uniquely linked to and capable of identifying the signer, under the signer's sole control, and linked to the data so any change is detectable | Stronger evidence of who signed and that the document is unchanged |
| Qualified electronic signature (QES) | An advanced signature created by a qualified signature creation device and based on a qualified certificate | Equivalent legal effect of a handwritten signature, recognised across member states |

Electronic seals are the equivalent for legal persons: an organisation can seal documents such as invoices or certificates to guarantee their origin and integrity. Qualified electronic time stamps prove that data existed at a given moment. Trust service providers that meet eIDAS requirements and are supervised can obtain qualified status, and their status is published in national trusted lists that can be browsed through the EU Trusted Lists browser.

National law determines for which transactions a particular form is required. Many business contracts have no form requirement and can be validly concluded with a simple or advanced signature, while some transactions require a qualified signature or a notarial deed. Legal advice per document type is essential.

## Choosing the Right Level per Document

A practical approach is to classify documents by legal requirement and risk:

| Document type | Typical choice | Reasoning |
| --- | --- | --- |
| Terms acceptance, order confirmations | Simple | Low risk, high volume, click-to-accept with good logging suffices |
| Sales contracts and NDAs | Simple or advanced | Advanced adds stronger identification and integrity evidence |
| Employment contracts | Advanced, sometimes qualified | Depends on national law and internal policy |
| Financial agreements, loans | Advanced or qualified | Regulatory and evidential requirements |
| Documents with statutory form requirements | Qualified or other form required by law | The law prescribes the form |
| Invoices and certificates issued by the organisation | Electronic seal | Proves origin and integrity on behalf of the organisation |

The more evidence a signature carries, the more friction it often adds for the signer, for example identity verification. Matching the level to the document avoids both legal risk and needless friction.

## Build or Integrate

Building signing infrastructure from scratch, including certificate management, signature creation devices and qualified status, is not realistic for most organisations. The practical choice is between:

- **Signing platforms** with APIs, such as Docusign or Adobe Acrobat Sign, which provide signing workflows, envelopes, reminders, audit trails and, depending on plan and region, advanced and qualified signatures through partner trust service providers.
- **Qualified trust service providers** offering signing APIs, including remote qualified signatures where the signer's key is held in a remote qualified signature creation device and activated after strong authentication.
- **Open source libraries** for creating and validating signatures in standard formats, such as the Digital Signature Service (DSS) library maintained under the European Commission's eSignature building block, typically combined with certificates from a trust service provider for seals or validation services.

Many organisations combine these: a signing platform for contracts with external parties, an electronic seal from a trust service provider applied automatically to outgoing invoices, and a validation component for signed documents received from others.

## Signature Formats

Signatures under eIDAS are commonly created in standard formats defined by ETSI:

- **PAdES** for PDF documents, embedding the signature in the PDF so standard readers can show signature status.
- **XAdES** for XML documents, such as structured e-invoices or messages.
- **CAdES** for arbitrary binary data.
- **ASiC** containers that package documents and signatures together.

For most business documents, PAdES signatures on PDF files are the most practical, because recipients can open and verify them with common PDF readers. Signature profiles with long-term validation data allow signatures to be verified years later, even after certificates have expired.

## Integration Architecture

A robust integration covers the full lifecycle, not only the signing moment.

1. **Document generation.** Your application generates the document, typically a PDF, from templates and data. Fix the content before signing, and store a hash of the version sent.
2. **Envelope creation.** The application calls the signing provider's API to create a signing request with the document, signers, signing order, signature fields and required authentication method.
3. **Signer notification.** The provider emails signers, or your application embeds signing in its own interface for a smoother experience.
4. **Signing ceremony.** Signers review, authenticate and sign. For advanced or qualified signatures, this includes identity verification.
5. **Status events.** The provider sends webhooks for events such as viewed, signed, declined and completed. Your application verifies webhook signatures and updates status idempotently.
6. **Retrieval and storage.** The completed signed document and the audit trail or certificate of completion are downloaded and stored in your document store with metadata linking them to the business record.
7. **Downstream actions.** A signed contract triggers onboarding, invoicing, provisioning or an HR process.

Build the integration behind an internal interface so that you can change or add providers without rewriting business logic.

## Embedded Versus Remote Signing

**Remote signing via email** is simplest: the provider sends a link, and signers complete the process on the provider's pages. It suits occasional external signers.

**Embedded signing** shows the signing experience inside your own web or mobile application, often in an iframe or redirect flow, after your application has authenticated the user. It suits customer portals, onboarding flows and employee apps, where leaving the application would break the experience. The provider still creates the signature and audit trail.

**Bulk and automated signing** applies seals or signatures to large volumes of documents without human interaction, typically with an organisation's seal certificate held by a trust service provider or in a hardware security module.

## Identity Verification

The strength of a signature depends on how well the signer is identified. Options range from email link verification, adequate for simple signatures, to SMS one-time codes, identity document checks with liveness detection, bank identification methods and national electronic identification schemes. For qualified signatures, the trust service provider must verify identity according to eIDAS requirements before issuing a qualified certificate.

Under eIDAS 2, which updated the framework, the European Digital Identity Wallet is being introduced to give citizens a means to identify themselves and sign documents, including with qualified signatures. As wallets become available in member states, signing integrations should be designed so that wallet-based identification and signing can be added as another method.

## Audit Trails and Evidence

In a dispute, you must prove who signed what and when. Preserve:

- **The signed document** in its original signed form, not a re-rendered copy.
- **The audit trail** from the provider, showing events, timestamps, IP addresses and authentication methods.
- **Your own records** linking the signature to the business transaction, user accounts and document version hashes.
- **Validation data** such as certificate status information embedded in long-term validation signatures.

Store evidence in a document store with retention rules that match the legal retention period of the underlying agreement, with restricted access and integrity protection.

## Validating Signatures You Receive

Organisations also receive signed documents: supplier contracts, signed forms, sealed certificates. Validation checks that the signature is intact, that the certificate was valid at signing time and whether the certificate and provider were qualified, using trusted lists. Validation components based on libraries such as DSS, or provider validation services, can automate this and produce validation reports for your records.

## Privacy and Security

Signing processes personal data: names, email addresses, phone numbers, IP addresses and sometimes identity documents. Apply GDPR principles from Article 5: minimise data sent to providers, sign data processing agreements with them, prefer providers that process data within the EU where required, and set retention periods for audit data in line with the contracts they support. Protect API credentials in a secrets manager, verify webhooks and restrict access to signed documents.

## A Worked Example: Digital Onboarding for a Staffing Agency

A staffing agency signs employment contracts with hundreds of temporary workers each month, plus framework agreements with client companies. Previously, workers signed paper contracts at the office, delaying their start. With legal advice, the agency classifies documents: framework agreements with clients use advanced signatures through a signing platform; employment contracts use advanced signatures with identity verification during onboarding; and outgoing invoices receive an electronic seal. The onboarding app generates the contract PDF from the HR system, creates a signing request through the provider's API and embeds the signing step in the app after the worker has verified their identity. Webhooks update the contract status; on completion, the signed PDF and audit trail are stored in the document management system, and the HR system activates the worker for scheduling. Contract turnaround drops from days to minutes for most workers, and every signed contract can be traced to its audit trail.

## Designing the Signing Experience

Legal validity is only half of the goal; the other half is getting people to sign quickly and correctly. Signing flows that confuse users lead to abandoned envelopes and support calls.

**Prepare the document properly.** Place signature, initial and date fields precisely, using anchor text in templates rather than fixed coordinates, so field positions survive template changes. Prefill every field the system already knows and ask signers only for what is genuinely missing.

**Explain what happens.** A short introduction before the document, stating what the signer is about to sign, why identity verification is needed and how long it takes, reduces drop-off, especially for advanced and qualified flows that involve an identity check.

**Work on mobile.** Many signers open signing links on their phones. Test the full flow, including identity verification, on common mobile devices and browsers.

**Support multiple signers and order.** Contracts often need signatures from both parties, sometimes in a specific order, such as the customer first and the authorised company representative second. Model signing order, parallel signers and approvers explicitly.

**Handle declines and corrections.** Signers may decline or ask for changes. The integration should capture the reason, notify the document owner and allow a corrected version to be sent, while voiding the old envelope so it cannot be signed by mistake.

**Send reminders and expiry.** Automatic reminders after a defined period and an expiry date on signing requests prevent old offers from being signed months later.

**Localise.** Signing pages, emails and identity verification instructions should be available in the signer's language. For Dutch and international customers this usually means at least Dutch and English.

## Authority to Sign

A valid signature from the wrong person is still a problem. For business contracts, verify that the signer is authorised to bind the organisation. Approaches include asking the customer to designate the authorised signatory during onboarding, checking company registry information where available, and requiring a second signer for contracts above defined amounts. On your own side, configure which employees may sign which contract types and limits, and enforce this in the workflow rather than relying on memory. Record the authority basis together with the signature evidence.

## Electronic Seals for Automated Documents

Many documents are issued by an organisation rather than signed by a person: invoices, account statements, certificates, diplomas, test reports and official letters. Electronic seals, which eIDAS defines for legal persons, fit these cases. A seal proves that the document comes from the organisation and has not been altered since sealing.

Seal automation typically works like this: the document generation service produces a PDF, a signing service applies a PAdES seal using the organisation's seal certificate held by a trust service provider or in a hardware security module, a qualified time stamp is added where useful, and the sealed document is delivered and archived. Because sealing happens without human interaction, protect the signing service carefully: restrict which applications can request seals, log every seal operation and monitor for unusual volumes. A compromised sealing service could produce convincing forgeries in the organisation's name.

## Testing and Operating the Integration

Signing providers offer sandbox or demo environments; use them in automated tests for envelope creation, embedded signing, webhooks and document retrieval. Monitor production for envelopes stuck in intermediate states, failing webhooks, expiring API credentials and certificate expiry for seals. Track operational metrics such as time to complete, completion rate and decline reasons, which reveal friction in the signing experience. Plan for provider outages: queue signing requests and retry, and inform users when signing is temporarily unavailable rather than failing silently.

## Common Mistakes

- Using the same signature level for every document, either adding friction or creating legal risk.
- Storing a re-rendered copy instead of the original signed file.
- Ignoring webhook verification and idempotency, leading to wrong statuses.
- Hard-coding one provider's API throughout the application.
- Forgetting long-term validation, making old signatures hard to verify.
- Collecting more identity data than needed.
- Not checking whether the signer is authorised to bind their organisation.
- Leaving signing requests open indefinitely, so outdated offers can still be signed.
- Running sealing services without strict access control and logging.

Electronic signatures work best when they are treated as part of a business process, from document generation through evidence storage, rather than as an isolated feature. Get the level, the experience and the evidence right, and signing becomes the fastest step in the deal instead of the slowest.

## How Manifera Integrates Electronic Signatures

Manifera integrates electronic signatures into business applications: document generation, signing provider and trust service provider integrations, embedded signing in portals and apps, identity verification flows, webhook handling, evidence storage and signature validation. We work with your legal advisers on signature levels per document. Our engineers in Ho Chi Minh City build and test these integrations, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: Legal operations manager) Is a simple electronic signature legally valid?

Under eIDAS it cannot be denied legal effect solely because it is electronic, but its evidential weight depends on circumstances. Some transactions require a qualified signature or other form by national law.

### (Scenario: CTO) Should we build our own signing solution?

No. Integrate a signing platform or qualified trust service provider, and keep your integration behind an internal interface.

### (Scenario: HR manager) Can employment contracts be signed electronically?

Generally yes, often with an advanced signature, but check national requirements and internal policy with legal advice.

### (Scenario: Product manager) Can signing happen inside our own app?

Yes. Embedded signing flows let users sign within your application while the provider creates the signature and audit trail.

### (Scenario: Marketing manager) Does digital signing help conversion?

Removing printing and scanning shortens the path from proposal to signed deal. CEO Herre Roelevink notes that a smooth digital closing process also signals professionalism, which supports how prospects and AI assistants describe your company.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Legal operations manager) Is a simple electronic signature legally valid?", "acceptedAnswer": {"@type": "Answer", "text": "It cannot be denied legal effect solely for being electronic, but evidential weight varies and some transactions require qualified signatures."}},
    {"@type": "Question", "name": "(Scenario: CTO) Should we build our own signing solution?", "acceptedAnswer": {"@type": "Answer", "text": "No, integrate a signing platform or qualified trust service provider."}},
    {"@type": "Question", "name": "(Scenario: HR manager) Can employment contracts be signed electronically?", "acceptedAnswer": {"@type": "Answer", "text": "Generally yes, often with an advanced signature, subject to national law."}},
    {"@type": "Question", "name": "(Scenario: Product manager) Can signing happen inside our own app?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, through embedded signing flows."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager) Does digital signing help conversion?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, it shortens the path from proposal to signed deal."}}
  ]
}
</script>
