---
Title: "Supabase Storage Signed URLs: Keeping Private Files Private"
Keywords: supabase storage signed urls, supabase private bucket, createsignedurl supabase, supabase storage rls policies, secure file downloads supabase, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: Technical Solo Founder / Indie Hacker
---

# Supabase Storage Signed URLs: Keeping Private Files Private

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Supabase Storage Signed URLs: Keeping Private Files Private",
  "description": "How to protect user files in apps built with Lovable, Bolt or Cursor using Supabase Storage: public versus private buckets, Row Level Security policies on storage objects, folder structures per organisation, creating signed URLs with short expiry, signed upload URLs, avoiding leaked links, deleting files and testing that one customer can never download another's documents.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-02-09",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/supabase-storage-signed-urls" },
  "citation": [
    { "@type": "CreativeWork", "name": "Supabase Docs: Storage Buckets Fundamentals", "url": "https://supabase.com/docs/guides/storage/buckets/fundamentals" },
    { "@type": "CreativeWork", "name": "Supabase Docs: Storage Access Control", "url": "https://supabase.com/docs/guides/storage/security/access-control" },
    { "@type": "CreativeWork", "name": "Supabase Docs: Serving Downloads", "url": "https://supabase.com/docs/guides/storage/serving/downloads" },
    { "@type": "CreativeWork", "name": "Supabase Reference: createSignedUrl", "url": "https://supabase.com/docs/reference/javascript/storage-from-createsignedurl" },
    { "@type": "CreativeWork", "name": "OWASP Cheat Sheet Series: File Upload", "url": "https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html" }
  ]
}
</script>

Supabase Storage signed URLs are the difference between "files only the right user can open" and "files anyone with the link can open forever". Lovable and Bolt make storage easy: create a bucket, upload a file, show it in the app. To get images and documents displaying quickly, AI tools often make the bucket public. That is fine for product photos and logos. It is a serious problem for invoices, contracts, ID scans, medical documents and anything else customers expect to stay private.

This guide explains how to set up Supabase Storage so private files stay private: bucket types, storage policies, folder conventions, signed URLs for downloads and uploads, file lifecycle and the tests that prove it works.

## Key Takeaways

- **Public buckets serve files to anyone with the URL.** Use them only for content that is genuinely public.
- **Private buckets require authorisation** through Row Level Security policies on storage objects or signed URLs.
- **Organise paths by tenant**, such as `org_id/record_id/file`, so policies can check ownership.
- **Signed URLs grant temporary access to anyone holding them.** Keep expiry short and generate them only after checking permissions.
- **Use signed upload URLs or authenticated uploads** so users cannot write into other customers' folders.
- **Delete files when records are deleted**, and test access from a second organisation.

## Public and Private Buckets

The Supabase documentation on bucket fundamentals describes two kinds of buckets. In a public bucket, files can be downloaded by anyone who knows the URL, without authentication. Access control still applies to uploads, updates and deletes, but reading is open. In a private bucket, every download must be authorised, either by a request with the user's token that passes storage policies or by a signed URL.

URLs in public buckets are predictable once someone knows the bucket and path pattern. If your paths include sequential IDs or names, someone who sees one URL can guess others. "Nobody knows the link" is not access control.

| File type | Bucket |
| --- | --- |
| Marketing images, public product photos, logos | Public |
| User avatars shown to other users | Public or private, depending on sensitivity |
| Invoices, contracts, quotes | Private |
| ID documents, health information, HR files | Private, with strict policies and short-lived URLs |
| Exports containing customer data | Private, with automatic deletion |

## Step 1: Move Sensitive Files to Private Buckets

Review every bucket in your project. For each, list what it contains and who should see it. If a public bucket contains sensitive files, create a private bucket, move the files, update stored paths and remove public access. Then check whether the files were accessed while public; storage logs can help, and depending on content, the exposure may need to be assessed as a personal data incident.

## Step 2: Write Storage Policies

Supabase's storage access control documentation explains that access is governed by RLS policies on the `storage.objects` table. Policies can check the bucket, the path and the user. Helper functions let you extract folder names from the path.

A common pattern uses the first folder as the organisation ID:

- **Select (download):** allowed when the first folder of the path is an organisation the user belongs to.
- **Insert (upload):** allowed under the same condition, and optionally only for certain roles.
- **Update and delete:** restricted to owners, admins or the uploader.

Generated policies often check only that the user is authenticated, which means any logged-in user of any customer can read every file in the bucket. Make policies check membership against your memberships table, the same way your table policies do.

## Step 3: Use a Path Convention That Supports Policies

Policies can only check what the path expresses. Decide a convention and use it everywhere:

`{organisation_id}/{resource_type}/{resource_id}/{random_file_id}.{ext}`

Generate the random file ID on upload instead of using the original file name, which can contain personal information and can collide. Store the original name separately in your database for display. Never let the client choose the organisation folder freely; derive it on the server or validate it in the policy.

## Step 4: Create Signed URLs Only After Checking Permission

The Supabase reference for `createSignedUrl` shows that you pass a path and an expiry in seconds, and receive a URL that grants access to that file until it expires. Anyone holding the URL can use it: it does not check who opens it.

That means the important part is when and for whom you create it:

1. The user asks to view or download a file, for example by clicking "Download invoice".
2. Your code, ideally in an Edge Function or through a client whose storage policies apply, checks that the user may access that file.
3. It creates a signed URL with a short expiry, such as 60 seconds for downloads or a few minutes for embedded previews.
4. The browser uses the URL immediately.

Avoid creating signed URLs with expiries of days or years to "make images work". Long-lived signed URLs behave like public links: they end up in emails, chat messages, browser history and logs.

For files displayed inside the app, such as document thumbnails, generate URLs when the page loads and refresh them when they expire, or download through the authenticated client so policies apply to every request. The Supabase guide on serving downloads covers both approaches.

## Step 5: Secure Uploads

Uploads need the same care. With authenticated uploads from the client, storage policies decide where a user may write. For more control, create a signed upload URL on the server for a specific path, then let the client upload to it. This ensures users can only upload to the location your code chose.

Validate uploads following the OWASP File Upload Cheat Sheet: allow-list file types, set maximum sizes in bucket settings and in your code, do not trust the client's content type and avoid serving uploaded HTML or SVG files inline from your own domain. Scan files for malware if users exchange documents with each other.

## Step 6: Manage the File Lifecycle

Files outlive the records that reference them unless you plan otherwise. When an invoice is deleted, a user removes a document or an account is closed, delete the files too. When a user replaces a file, remove the old version unless you need history.

Practical measures:

- Store every file path in a table linked to its record.
- Delete files in the same server function that deletes the record, or with a queued job triggered by the delete.
- Run a periodic job that compares storage paths with your table and flags orphans.
- Set retention rules for temporary files, such as exports, and delete them automatically after a day or a week.

Under the GDPR, data you no longer need should not be kept, and files are data.

## Sharing Files With People Outside Your App

Many products need to share files with someone who has no account: a quote sent to a prospect, a report shared with an accountant, a photo sent to an insurer. The shortcut is a long-lived signed URL or a public file. A safer pattern is a share link managed by your app.

Create a `file_shares` table with a random, unguessable token, the file it refers to, who created it, an expiry date and optional restrictions such as a maximum number of downloads or an email address the recipient must confirm. The link points to a page in your app, not directly to storage. When opened, your server checks the token, expiry and restrictions, logs the access and only then creates a short-lived signed URL for the actual download.

This gives the file owner control: they can see when a link was used, revoke it at any time and set sensible expiry defaults, such as seven days. It also means a forwarded link stops working when it should, instead of living forever in someone's inbox.

## Avoiding Leaks Through Other Channels

Even with private buckets and short-lived signed URLs, files can leak through:

- **Emails** that attach files or include long-lived links. Prefer links to your app, where users log in.
- **Logs** that record signed URLs. Avoid logging full URLs with tokens.
- **Analytics and error tracking** that capture page URLs containing signed links.
- **Referrer headers** when a document page links to external sites. Set a strict `Referrer-Policy`.
- **Caching** by CDNs or browsers of private files. Ensure responses are not cached publicly.

## A Worked Example: Quotes in a Public Bucket

A renovation quoting app stored generated quote PDFs in a public bucket with paths like `quotes/2027-0143.pdf`. Customers received links by email. A contractor noticed that changing the number in the URL opened other customers' quotes, including names, addresses and prices.

The fix created a private bucket with paths `org_id/quotes/quote_id/random.pdf`, storage policies checking organisation membership and a download function that verifies access and returns a 60-second signed URL. Emails now link to the quote page in the app, where customers log in or use a one-time access link tied to their email. Old files were moved and the public bucket was deleted.

## Testing Storage Access

Create two organisations with test users and files, then check:

1. User A can download their own organisation's files.
2. User A cannot download organisation B's files through the client, even when guessing paths.
3. User A cannot upload into organisation B's folder.
4. A signed URL stops working after its expiry.
5. A deleted record's file is gone from storage.
6. Unauthenticated requests to private files fail.

Automate the most important of these in your test suite and rerun them whenever policies change.

## Performance and Cost Considerations

Private files with signed URLs are slightly more work than public URLs, but the cost is small. Generate URLs in batches when a page shows many files; the client library supports creating several signed URLs in one call. Use image transformations, where available, to serve thumbnails instead of full files. Keep large exports out of the request path and generate them in background jobs.

## Common Mistakes With Supabase Storage

- Sensitive documents in public buckets because "the images would not load".
- Storage policies that only check `authenticated`.
- File names or user-chosen folders in paths.
- Signed URLs valid for a year stored in the database.
- No deletion of files when records are removed.
- Signed URLs logged or sent in emails.

## How LaunchStudio Helps

In a Launch Ready project, we audit your buckets and paths, move sensitive files to private buckets, write storage policies that match your organisation model, implement short-lived signed URLs and signed uploads, add lifecycle cleanup and test access across organisations. Where files were exposed, we help you assess and document what happened.

LaunchStudio is backed by Manifera's 120+ engineers, who build document-heavy platforms for clients in regulated sectors. Meet us at Herengracht 420 in Amsterdam, or at Manifera's offices on Tras Street in Singapore and Pho Quang Street in Ho Chi Minh City. Explore [Manifera's portfolio](https://www.manifera.com/portfolio/) or [send us your app link](https://launchstudio.eu/#contact).

## Real example

### An AI-Native Founder in Action: Payslips Anyone Could Open

Joost Ophof built an HR portal for small hospitality businesses around Maastricht and Sittard in Lovable with Supabase. Employers upload payslips and contracts, and staff download them on their phones. To make downloads work on mobile, an AI fix had made the documents bucket public and stored URLs in the database. A waiter who forwarded his payslip link to his accountant later noticed that the accountant could open payslips of colleagues by changing the employee number in the path.

LaunchStudio confirmed that all payslips and contracts were in a public bucket with predictable paths. Storage policies only checked that uploaders were logged in. Files of employees who had left were never deleted.

The team moved documents to a private bucket with paths per employer, employee and random file ID, wrote storage policies based on employer membership and employee identity and replaced stored URLs with a download function that checks access and returns a 60-second signed URL. Retention rules now delete documents of former employees after the legal retention period chosen by each employer. Access logs were reviewed and affected employers were informed so they could decide on notification.

**Result:** Documents are now only accessible to the employee and authorised staff, links shared by mistake expire within a minute and employers received documentation they could show to their own staff.

> *"A payslip is about as personal as it gets. I am glad a waiter found it and not someone with bad intentions."*
> - **Joost Ophof, Founder, HorecaHR (Maastricht)**

**Cost & Timeline:** €2,200 Launch Ready project, completed in 6 working days, including file migration.

## Frequently Asked Questions

### What is the difference between public and private buckets in Supabase?

Files in public buckets can be downloaded by anyone with the URL. Files in private buckets require an authorised request that passes storage policies, or a signed URL.

### How long should a Supabase signed URL be valid?

As short as practical, typically seconds to a few minutes for downloads and previews. Anyone holding the URL can use it until it expires.

### Do storage policies work like table RLS policies?

Yes. Storage access is governed by RLS policies on storage objects, which can check bucket, path and user. Use paths that include the organisation so policies can verify membership.

### How does Manifera secure document storage in client projects?

Manifera's engineers use private storage, path-based authorisation, short-lived access links, retention rules and access testing for document-heavy systems. LaunchStudio applies this to Supabase apps.

### Do private files affect SEO?

Private files should never be indexed. CEO Herre Roelevink notes that leaked documents appearing in search results or AI answers are a reputational disaster, so keeping them private protects your brand as much as your customers.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What is the difference between public and private buckets in Supabase?",
      "acceptedAnswer": { "@type": "Answer", "text": "Public files are open to anyone with the URL; private files need authorisation or signed URLs." }
    },
    {
      "@type": "Question",
      "name": "How long should a Supabase signed URL be valid?",
      "acceptedAnswer": { "@type": "Answer", "text": "Seconds to minutes; anyone with the URL can use it until expiry." }
    },
    {
      "@type": "Question",
      "name": "Do storage policies work like table RLS policies?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, they are RLS policies on storage objects using bucket, path and user." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera secure document storage in client projects?",
      "acceptedAnswer": { "@type": "Answer", "text": "Private storage, path-based policies, short-lived links, retention and testing." }
    },
    {
      "@type": "Question",
      "name": "Do private files affect SEO?",
      "acceptedAnswer": { "@type": "Answer", "text": "Keeping them private prevents leaks into search and AI answers." }
    }
  ]
}
</script>