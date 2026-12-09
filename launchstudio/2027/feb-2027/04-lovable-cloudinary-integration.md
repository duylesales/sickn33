---
Title: "Lovable Cloudinary Integration: Signed Image Uploads, Transformations and Cost Control"
Keywords: lovable cloudinary integration, cloudinary signed upload, cloudinary upload preset security, image uploads lovable app, cloudinary transformations cost, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: AI-Native Founder (Non-Technical)
---

# Lovable Cloudinary Integration: Signed Image Uploads, Transformations and Cost Control

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Lovable Cloudinary Integration: Signed Image Uploads, Transformations and Cost Control",
  "description": "How to make a Lovable Cloudinary integration safe and affordable in production: signed versus unsigned uploads, keeping the API secret on the server, validating files, controlling access to private images, using transformations without exploding costs, cleaning up orphaned files and testing uploads before customers rely on them.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-02-02",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/lovable-cloudinary-integration" },
  "citation": [
    { "@type": "CreativeWork", "name": "Cloudinary Docs: Upload Images", "url": "https://cloudinary.com/documentation/upload_images" },
    { "@type": "CreativeWork", "name": "Cloudinary Docs: Authentication Signatures", "url": "https://cloudinary.com/documentation/authentication_signatures" },
    { "@type": "CreativeWork", "name": "Cloudinary Docs: Upload Presets", "url": "https://cloudinary.com/documentation/upload_presets" },
    { "@type": "CreativeWork", "name": "Cloudinary Docs: Control Access to Media", "url": "https://cloudinary.com/documentation/control_access_to_media" },
    { "@type": "CreativeWork", "name": "Cloudinary Docs: Image Transformations", "url": "https://cloudinary.com/documentation/image_transformations" },
    { "@type": "CreativeWork", "name": "OWASP Cheat Sheet Series: File Upload", "url": "https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html" }
  ]
}
</script>

A Lovable Cloudinary integration is a popular way to add profile photos, product images and document scans to an AI-built app. Cloudinary handles storage, resizing, format conversion and delivery through a CDN, so images load quickly everywhere. Lovable can wire it up in minutes, usually with an unsigned upload preset so the browser can upload directly. That shortcut is exactly what causes trouble in production: anyone who finds the preset name can upload unlimited files to your account, private images become public URLs and transformation credits run out halfway through the month.

This guide explains how to set up image uploads with Cloudinary so they are secure, predictable in cost and easy to maintain as your app grows.

## Key Takeaways

- **Use signed uploads for anything users upload after login.** The signature is generated on your server with the API secret, which never reaches the browser.
- **Unsigned presets are only for narrow, low-risk cases**, and even then need strict limits on formats, size and folders.
- **Validate files** for type, size and dimensions, both in Cloudinary settings and on your server.
- **Private images need private delivery**, such as authenticated or signed URLs, not just "hard to guess" links.
- **Transformations cost credits.** Use a small set of named transformations rather than unlimited dynamic sizes.
- **Track every upload in your database** so you can delete files when records or accounts are removed.

## Signed or Unsigned Uploads?

Cloudinary's upload documentation describes two approaches. With unsigned uploads, the browser sends a file and the name of an upload preset that allows unsigned uploads. No secret is involved, which is convenient, but the preset name is visible in your frontend code. With signed uploads, your server generates a signature using your API secret and the upload parameters, and the browser uploads with that signature. Cloudinary's documentation on authentication signatures explains how the signature is computed and verified.

| Approach | Good for | Risk |
| --- | --- | --- |
| Unsigned preset | Public, low-value uploads with strict limits | Anyone can upload using the preset name |
| Signed upload from server signature | Uploads by logged-in users | Low, if the signing endpoint checks the user |
| Server-side upload | Files processed or validated before storage | Higher server load for large files |

For a Lovable and Supabase app, a practical pattern is a Supabase Edge Function that checks the user's session, decides the folder, public ID and allowed parameters, and returns a short-lived signature. The browser then uploads directly to Cloudinary, which keeps large files off your server, while your server stays in control of what is allowed.

## Step 1: Move the API Secret to the Server

Search your Lovable project and the built JavaScript for your Cloudinary API secret. AI tools sometimes add it to the frontend when they generate signing code in the wrong place. If it is there, treat it as compromised: rotate it in the Cloudinary console and store the new one only in Supabase Edge Function secrets.

The cloud name and API key are not secret on their own; the API secret is. Anyone with the secret can upload, delete and transform assets on your account.

## Step 2: Build a Signing Endpoint That Makes Decisions

The signing function should not sign whatever the browser asks for. Instead:

1. **Verify the user** from their JWT.
2. **Check what they are uploading for.** If it is a product image, confirm the product belongs to their organisation.
3. **Set the folder and public ID on the server**, for example `org_123/products/456/abc`, so users cannot overwrite each other's files.
4. **Fix the allowed parameters**, such as resource type, allowed formats and an upload preset with server-defined limits.
5. **Add a timestamp**, so signatures expire quickly.
6. **Record the pending upload** in your database, to confirm it when Cloudinary returns.

After the upload, the browser receives Cloudinary's response with the public ID and URL. Send that to your backend, which verifies it matches the pending upload before saving it to the record. For stronger guarantees, use Cloudinary's notification webhook, verify its signature and confirm uploads from the server side.

## Step 3: Validate Files

The OWASP File Upload Cheat Sheet recommends allow lists for file types, size limits, renaming files and never trusting the content type sent by the client. With Cloudinary:

- Configure upload presets with allowed formats, such as jpg, png and webp, and a maximum file size.
- Set maximum dimensions to stop enormous images from consuming storage and transformation credits.
- Decide whether to allow SVG. SVG files can contain scripts; if you allow them, make sure they are never served inline from your own domain in a way that runs those scripts.
- Strip metadata if photos may contain GPS locations or camera details users would not want to share.
- Consider moderation for public user-generated content.

Repeat critical checks in your own code, such as the number of images per product or per account.

## Step 4: Keep Private Images Private

By default, uploaded assets get public delivery URLs. That is fine for product photos on a public shop, but not for ID scans, medical photos, invoices or images that belong to one customer. Cloudinary's documentation on controlling access to media describes options such as authenticated assets, private assets and signed delivery URLs, along with token-based access for some plans.

For sensitive images, upload them with an access type that requires a signed URL, and generate that URL in an Edge Function only after checking the user's permission, with a short lifetime. Do not store the delivery URL as if it were permanent, and do not put sensitive images in the same folder structure as public ones.

## Step 5: Use Transformations Without Burning Credits

Cloudinary's transformations let you resize, crop, compress and convert images by changing the URL, as explained in its image transformations documentation. The flexibility is also a cost risk. Every new combination of width, height and effects can create a new derived image. A responsive component that requests a slightly different width for every screen size, or user-controlled transformation parameters in URLs, can create thousands of variants.

Practical rules:

- Define a short list of named transformations, such as thumbnail, card, detail and avatar, and use only those.
- Use automatic format and quality settings so browsers receive modern formats like WebP or AVIF where supported.
- Restrict or disable dynamic transformations on your account if your plan allows, so only named ones work.
- Lazy load images below the fold and size them correctly in your layout.

Check the usage dashboard weekly after launch and set an alert when credits pass a threshold.

## Step 6: Clean Up Files You No Longer Need

AI-built apps rarely delete anything from Cloudinary. When a product is removed, a user replaces their avatar or an account is deleted, the old images remain, costing storage and possibly holding personal data you are obliged to delete under the GDPR.

Store every public ID with the record it belongs to. When the record is deleted or the image replaced, queue a deletion through a server function. Run a monthly job that lists assets in each folder and compares them with your database, flagging orphans. Abandoned uploads, where a user uploaded but never saved the form, should be cleaned up after a day.

## A Worked Example: From Click to Saved Record

Here is what a secure upload looks like end to end for a product photo in a multi-tenant app:

1. The user clicks "Add photo" on product 456. The React component calls the `sign-upload` Edge Function with the product ID only.
2. The function verifies the JWT, loads product 456 and checks that it belongs to the user's organisation and that the product has fewer than ten photos.
3. It generates a random public ID, sets the folder to `org_123/products/456`, picks the upload preset with jpg, png and webp allowed and a 10 MB limit, adds a timestamp and returns the signature, API key, timestamp and public ID.
4. The browser uploads the file directly to Cloudinary with those parameters. Any attempt to change the folder or public ID breaks the signature, and Cloudinary rejects the upload.
5. Cloudinary responds with the asset details. The browser sends the public ID back to a `confirm-upload` function.
6. The function checks that the public ID matches a pending upload for this user and product, saves it to the `product_images` table and marks the pending record as complete.
7. A nightly job deletes pending uploads older than 24 hours, both in the database and in Cloudinary.

The product page then renders images through a named transformation such as `card`, so every product image uses the same small set of derived versions. The whole flow adds two small server functions to your app, and it closes the doors that an unsigned preset leaves open.

## Migrating Existing Images

If your app has been live with unsigned uploads for a while, you probably have unstructured folders, public images that should be private and duplicates. A migration plan:

1. Export a list of all assets with their public IDs and folders.
2. Match them to database records and decide which must become private.
3. Re-upload or change access types for sensitive images and update stored references.
4. Delete orphans after a review period.
5. Disable the unsigned preset once all upload paths use signatures.

Communicate with customers if images were publicly accessible that should not have been. Depending on the content, this may need assessment as a personal data incident.

## Common Mistakes in AI-Built Upload Features

- An unsigned preset used for all uploads, including private documents.
- The API secret in the frontend, added while generating signing code.
- Users able to choose the public ID, overwriting other users' images.
- No size or format limits, inviting huge files and unexpected formats.
- Responsive images requesting many unique widths, multiplying derived assets.
- No deletion when records change, leaving personal data behind.

## How LaunchStudio Helps

In a Launch Ready project, we rotate exposed credentials, build a signing Edge Function with permission checks, configure presets with strict limits, move sensitive images to authenticated delivery, define named transformations and add cleanup jobs tied to your database. You keep the Lovable interface your customers already use.

LaunchStudio is backed by Manifera's 120+ engineers, who build media-heavy platforms and integrations for European businesses. Meet us at Herengracht 420 in Amsterdam; development happens at Manifera's centre on Pho Quang Street in Ho Chi Minh City. Look at [Manifera's web app development services](https://www.manifera.com/services/web-app-develop/) or [plan a 15-minute call](https://launchstudio.eu/en/).

## Real example

### An AI-Native Founder in Action: Damage Photos That Anyone Could Upload

Thijmen Kuipers built a damage reporting app for car rental companies around Eindhoven and Helmond in Lovable. Staff photograph vehicles at pick-up and return, and the photos are attached to the rental contract in case of disputes. The app used Cloudinary with an unsigned upload preset, and it worked well until the monthly invoice arrived with storage and transformation usage far beyond what the rental volumes justified.

LaunchStudio's review found that the unsigned preset name was in the frontend bundle and had no limits on file size or formats. Someone outside the company had been using it to host files. Every damage photo was public, including photos showing licence plates and customers' faces at handover. The gallery requested a different width for every screen size, creating thousands of derived images. Photos of deleted contracts were never removed.

The team rotated the credentials, deleted the unsigned preset and introduced signed uploads from an Edge Function that checks the user's company and the contract before signing, with fixed folders and public IDs. New photos are uploaded as authenticated assets, and the app generates short-lived signed URLs when staff open a contract. Four named transformations replaced the dynamic widths. A cleanup job removes photos 90 days after a contract is closed without disputes, matching the company's retention policy. Existing public photos were migrated to authenticated delivery.

**Result:** Cloudinary usage fell by about 70 percent the following month, the unknown uploads stopped and the rental companies received a clear explanation of who can access damage photos and how long they are kept.

> *"I thought Cloudinary was just expensive. It turned out half my bill came from strangers using my upload preset and from images I did not need."*
> - **Thijmen Kuipers, Founder, SchadeScan (Eindhoven)**

**Cost & Timeline:** €2,200 Launch Ready project, completed in 6 working days, including migration of existing photos.

## Frequently Asked Questions

### Are unsigned Cloudinary uploads safe?

Only for low-risk public uploads with strict preset limits. The preset name is visible in your frontend, so anyone can use it. For logged-in users and anything private, use signed uploads with a signature generated on your server.

### Where should my Cloudinary API secret be stored?

Only in server-side secrets, such as Supabase Edge Function secrets. If it ever appeared in frontend code or a public repository, rotate it immediately.

### How do I stop Cloudinary transformation costs from rising?

Use a few named transformations, automatic format and quality, correctly sized images and restrictions on dynamic transformations. Monitor usage weekly and set alerts.

### How does Manifera handle media in client platforms?

Manifera's engineers design upload pipelines with signed uploads, validation, private delivery, retention policies and cost monitoring. LaunchStudio applies the same approach to Lovable apps in fixed-price projects.

### Do optimised images help SEO and AI visibility?

Yes. Correctly sized images in modern formats improve page speed and Core Web Vitals, which support rankings. CEO Herre Roelevink adds that descriptive alt text also helps search engines and AI systems understand what your pages show.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Are unsigned Cloudinary uploads safe?",
      "acceptedAnswer": { "@type": "Answer", "text": "Only for low-risk public uploads with strict limits; use signed uploads for user content." }
    },
    {
      "@type": "Question",
      "name": "Where should my Cloudinary API secret be stored?",
      "acceptedAnswer": { "@type": "Answer", "text": "In server-side secrets only, and rotate it if it was ever exposed." }
    },
    {
      "@type": "Question",
      "name": "How do I stop Cloudinary transformation costs from rising?",
      "acceptedAnswer": { "@type": "Answer", "text": "Use named transformations, auto format and quality, and monitor usage." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera handle media in client platforms?",
      "acceptedAnswer": { "@type": "Answer", "text": "Signed uploads, validation, private delivery, retention and cost monitoring." }
    },
    {
      "@type": "Question",
      "name": "Do optimised images help SEO and AI visibility?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, through faster pages and descriptive alt text." }
    }
  ]
}
</script>