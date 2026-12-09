---
Title: "Cloudflare R2 vs Supabase Storage: Choosing File Storage for Your AI-Built App"
Keywords: cloudflare r2 vs supabase storage, file storage for saas, supabase storage egress costs, r2 no egress fees, bestandsopslag app, LaunchStudio, Manifera
Buyer Stage: Decision
Target Persona: Technical Solo Founder / Indie Hacker
---

# Cloudflare R2 vs Supabase Storage: Choosing File Storage for Your AI-Built App

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Cloudflare R2 vs Supabase Storage: Choosing File Storage for Your AI-Built App",
  "description": "A decision guide comparing Cloudflare R2 vs Supabase Storage for founders of AI-built apps: how each handles access control, egress costs, S3 compatibility, image transformations and public delivery, which workloads suit each option, how to combine them and how to migrate files safely without breaking links or security.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-02-24",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/cloudflare-r2-vs-supabase-storage" },
  "citation": [
    { "@type": "CreativeWork", "name": "Cloudflare Docs: R2 Overview", "url": "https://developers.cloudflare.com/r2/" },
    { "@type": "CreativeWork", "name": "Cloudflare Docs: R2 Pricing", "url": "https://developers.cloudflare.com/r2/pricing/" },
    { "@type": "CreativeWork", "name": "Cloudflare Docs: R2 Public Buckets", "url": "https://developers.cloudflare.com/r2/buckets/public-buckets/" },
    { "@type": "CreativeWork", "name": "Supabase Docs: Storage", "url": "https://supabase.com/docs/guides/storage" },
    { "@type": "CreativeWork", "name": "Supabase Docs: Storage Access Control", "url": "https://supabase.com/docs/guides/storage/security/access-control" },
    { "@type": "CreativeWork", "name": "Supabase Docs: S3 Compatibility", "url": "https://supabase.com/docs/guides/storage/s3/compatibility" }
  ]
}
</script>

Cloudflare R2 vs Supabase Storage is a comparison founders usually start after their first surprising bill or their first performance problem with files. Your Lovable or Bolt app stores user uploads, images, PDFs or audio in Supabase Storage, because that is what the AI tool set up. Then usage grows: a customer shares a popular video, your marketplace serves thousands of product photos or your AI feature generates large files. Bandwidth adds up, and someone suggests moving files to Cloudflare R2 because it has no egress fees.

Both are good products with different strengths. This guide compares them on the points that matter for a small SaaS: access control, costs, delivery, image handling, developer experience and migration, and shows when to use one, the other or both.

## Key Takeaways

- **Supabase Storage is integrated with Supabase Auth and Postgres**, so access rules use the same RLS policies as your database.
- **Cloudflare R2 is S3-compatible object storage without egress fees**, priced on storage and operations.
- **For private user files with per-user access rules**, Supabase Storage is usually simpler and safer.
- **For large volumes of public or heavily downloaded files**, R2's pricing model can be significantly cheaper.
- **Combining both is common**: private documents in Supabase, public media in R2 behind a custom domain.
- **Migrations need planning**: URLs, access control, signed URLs and metadata all change.

## How Supabase Storage Works

Supabase Storage, described in its documentation, stores files in buckets, with file metadata in your Postgres database. Access is controlled with RLS policies on the storage objects table, as explained in Supabase's access control guide. That means you can write rules like "users can read files in their own folder" or "members of an organisation can read the organisation's documents" using the same patterns as your tables.

Other features:

- Public and private buckets.
- Signed URLs for temporary access to private files.
- Resumable uploads for large files.
- Image transformations on paid plans.
- A CDN in front of public files.
- An S3-compatible API, described in the S3 compatibility documentation, so S3 tools can work with Supabase buckets.

Bandwidth for downloads counts towards your plan's egress quota, with additional usage billed.

## How Cloudflare R2 Works

Cloudflare's R2 documentation describes it as object storage with an S3-compatible API and no egress fees. Pricing, according to the R2 pricing page, is based on stored data and on operations: Class A operations, such as writes and lists, and Class B operations, such as reads, with a free tier. Downloads themselves are not charged as egress.

Files can be served:

- Through a public bucket with a custom domain, which uses Cloudflare's network and caching, as described in the public buckets documentation.
- Through a development URL on r2.dev, which is rate-limited and not intended for production.
- Through presigned URLs for private access.
- Through a Cloudflare Worker that checks authorisation before returning the file.

R2 does not know your Supabase users. Access control for private files is your responsibility, typically via presigned URLs generated by your backend or a Worker that verifies a Supabase JWT.

## Side-by-Side Comparison

| Aspect | Supabase Storage | Cloudflare R2 |
| --- | --- | --- |
| Access control | RLS policies tied to Supabase Auth | Presigned URLs, Workers or public buckets |
| Egress costs | Counted in plan quota, overage billed | No egress fees |
| Operations costs | Included in plan usage | Class A and Class B operations billed beyond free tier |
| S3 API | Yes, S3-compatible endpoint | Yes, S3-compatible |
| Image transformations | Built-in on paid plans | Via Cloudflare Images or a Worker |
| CDN | Built-in for public files | Cloudflare network with custom domain |
| Integration effort in AI-built apps | Minimal, often generated by the AI tool | Requires backend code for uploads and access |
| Data location | Region of your Supabase project | Location hints and jurisdiction options |

## When Supabase Storage Is the Better Choice

- **Private user documents**: contracts, invoices, medical forms, ID documents, where access must follow your auth rules.
- **Moderate volumes**: a few gigabytes of files and modest download traffic.
- **Speed of development**: the AI tool already generated the integration, and RLS covers security.
- **Consistency**: one backend, one set of policies, one place to manage data protection obligations.

## When R2 Is the Better Choice

- **Public media at scale**: product photos, avatars, thumbnails, podcast episodes or video files downloaded many times.
- **Large file distribution**: software downloads, datasets, exports.
- **AI-generated assets**: images or audio generated by AI features and served to many users.
- **Cost predictability**: when egress would otherwise become the largest line on your bill.

## Combining Both

A pragmatic architecture for many SaaS products:

| File type | Storage | Access |
| --- | --- | --- |
| Private documents | Supabase Storage, private bucket | RLS policies and signed URLs |
| User avatars | R2, public bucket on custom domain | Public, unguessable file names |
| Product or listing images | R2, public bucket | Public, cached via Cloudflare |
| Generated reports | Supabase Storage or R2 with presigned URLs | Short-lived links |
| Backups and exports | R2, private bucket | Backend access only |

Keep a column in your database that records where each file lives, so the app can generate the right URL.

## Security Considerations

Moving files to R2 moves security work to you:

- **Never expose R2 access keys** in frontend code. Generate presigned URLs in an Edge Function or backend route after checking the user's permissions.
- **Keep private buckets private.** Only make buckets public for files that are truly public.
- **Use unguessable file names** for public files that should not be enumerable.
- **Validate uploads**: file type, size and content, regardless of which storage you use.
- **Set lifecycle rules** for temporary files.

In Supabase Storage, the most common mistake is a public bucket or a permissive policy generated by the AI tool that allows any logged-in user to read all files. Review policies whichever storage you use.

## Cost Thinking Without Guesswork

Prices change, so calculate with current pricing pages rather than blog posts. Gather three numbers from your current usage:

1. Total stored data in gigabytes.
2. Monthly downloads in gigabytes (egress).
3. Monthly number of uploads and downloads (operations).

If egress is small, the difference is minor and Supabase's integration wins. If egress is large and growing, especially for public media, R2's model often wins clearly.

## Migrating Files Safely

A migration plan:

1. **Inventory**: list buckets, file counts, sizes and which tables reference them.
2. **Decide per bucket**: stay, move or split.
3. **Copy files** with an S3-compatible tool, since both sides support the S3 API.
4. **Update references**: change the stored paths or add a storage location column.
5. **Implement access**: presigned URL generation or Worker-based authorisation for private files moved to R2.
6. **Redirect old URLs** for public files if they were shared externally.
7. **Verify** with sample downloads and permission tests.
8. **Delete old copies** only after a monitoring period.

Run the copy while the app is live, then do a final sync of new files before switching.

## Data Protection Aspects

Both providers process personal data if users upload documents or photos. Make sure both are covered by data processing agreements, list them as sub-processors, choose storage locations deliberately and record them in your processing register. If you promise EU data residency to customers, check the location settings and jurisdiction options for each bucket.

## Image Handling Compared

Images deserve special attention because they often dominate storage and bandwidth. Supabase Storage offers image transformations on paid plans: you request an image with width, height and quality parameters, and Supabase returns a resized version. This is convenient for avatars and thumbnails in AI-built apps, because the AI tool can simply add parameters to the URL.

With R2, image resizing is not built in. Options include Cloudflare Images, a Cloudflare Worker that resizes on the fly with caching, or generating fixed sizes at upload time in a background job. Generating sizes at upload is simple and predictable: store a thumbnail, a medium version and the original, and serve the right one. For marketplaces with thousands of images, this approach combined with R2's free egress is often the most economical.

Whichever option you choose, never serve original phone photos of several megabytes in lists and grids. That hurts performance more than any storage choice.

## Developer Experience in AI-Built Apps

For founders who rely on AI coding tools, the integration effort matters. Supabase Storage is well known to tools like Lovable and Bolt: ask for "upload a profile picture" and you get working code with the Supabase client. R2 requires more explicit instructions: an Edge Function that creates presigned upload URLs, frontend code that uploads directly to R2 and backend logic for access control. AI tools can generate this, but review it carefully, especially for leaked credentials and missing permission checks. Write down the pattern once in your project's AI rules so later features follow it consistently.

## Upload Patterns Compared

How files get into storage matters as much as where they live. Three patterns are common:

| Pattern | How it works | Pros | Cons |
| --- | --- | --- | --- |
| Direct upload with Supabase client | Browser uploads with the user's session, RLS decides | Simple, secure if policies are right | Tied to Supabase Storage |
| Presigned upload URL | Backend checks permissions and returns a temporary URL; browser uploads directly | Works with R2 and S3, no file passes through your server | Requires backend endpoint |
| Upload through backend | Browser sends file to your API, which stores it | Full control, easy scanning | Server bandwidth and timeouts |

For large files, presigned or direct uploads are preferable, because serverless functions often have request size and time limits. For files that need virus scanning or content checks, upload to a quarantine location first, scan in a background job and then move the file to its final bucket.

## Monitoring Storage Usage

Whatever you choose, monitor usage monthly: stored volume, egress and operations per bucket. Set billing alerts with both providers. Sudden growth in egress often points to hotlinking, where another site embeds your public images, or to a bug that downloads the same file repeatedly. Cloudflare's caching and hotlink protection features can help with the first; logging and analytics help find the second.

## Common Mistakes

- Moving private files to a public R2 bucket.
- Putting R2 credentials in frontend environment variables.
- Using the r2.dev development URL in production.
- Supabase Storage policies that allow all authenticated users to read all files.
- Forgetting to update database references after migration.
- Comparing costs based on storage size only, ignoring egress and operations.

## How LaunchStudio Helps

In a Launch Ready project, we analyse your file storage usage and costs, review storage policies, design a storage architecture with Supabase Storage, R2 or both, implement secure upload and download flows with presigned URLs or Workers and migrate files with verification and rollback options.

LaunchStudio is backed by Manifera's 120+ engineers, who design storage and delivery for media-heavy platforms. Visit us at Herengracht 420 in Amsterdam, or at Manifera's offices on Tras Street in Singapore and Pho Quang Street in Ho Chi Minh City. Learn more [about Manifera](https://www.manifera.com/about-us/) or [book a free 15-minute call](https://launchstudio.eu/en/).

## Real example

### An AI-Native Founder in Action: Splitting Storage for a Photo-Heavy Marketplace

Hugo Ravensberg built a marketplace for vintage furniture dealers in Bolt with Supabase. Dealers uploaded high-resolution photos, and buyers browsed thousands of listings a day. Within a year, egress from Supabase Storage became the largest part of his infrastructure bill, and listing pages loaded slowly on mobile because original photos of 5 to 8 MB were displayed in grids.

LaunchStudio analysed usage. Over 90% of egress came from public listing photos, while invoices and dealer verification documents, which needed strict access control, accounted for a small fraction. The storage policies also allowed any logged-in dealer to read other dealers' verification documents.

The team kept private documents in Supabase Storage and fixed the policies so only the owner and admins could access them. Listing photos moved to an R2 bucket on a custom domain, with resized versions generated at upload and served through Cloudflare's cache. Uploads went through presigned URLs created in an Edge Function after checking the dealer's account. Existing photos were copied in batches and listing records were updated with a storage location column.

**Result:** File delivery costs dropped by more than 80%, listing pages loaded noticeably faster and the document access issue was closed.

> *"I did not need to choose one storage. I needed the right storage for each kind of file."*
> - **Hugo Ravensberg, Founder, Brocante Direct (Deventer)**

**Cost & Timeline:** €2,700 Launch Ready project, completed in 7 working days.

## Frequently Asked Questions

### Is Cloudflare R2 cheaper than Supabase Storage?

It depends on egress. R2 has no egress fees, so it is often cheaper for heavily downloaded public files. For private files with modest traffic, the difference is small and Supabase's integration is a strong advantage.

### Can R2 use Supabase RLS policies?

No. R2 does not know Supabase users. Private access requires presigned URLs or a Worker that verifies the user's token and permissions.

### Can I use both R2 and Supabase Storage?

Yes. A common setup keeps private documents in Supabase Storage and serves public media from R2 on a custom domain.

### Can Manifera migrate my file storage?

Yes. Manifera's engineers design storage architectures, implement secure upload and download flows and migrate files with verification. LaunchStudio offers this to founders of AI-built apps.

### Does file delivery speed affect AI search visibility?

Indirectly. CEO Herre Roelevink notes that fast-loading pages with optimised images improve user experience and crawlability, supporting visibility in search and AI assistants.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Is Cloudflare R2 cheaper than Supabase Storage?",
      "acceptedAnswer": { "@type": "Answer", "text": "Often for heavy downloads; not much for modest traffic." }
    },
    {
      "@type": "Question",
      "name": "Can R2 use Supabase RLS policies?",
      "acceptedAnswer": { "@type": "Answer", "text": "No, use presigned URLs or a Worker for access control." }
    },
    {
      "@type": "Question",
      "name": "Can I use both R2 and Supabase Storage?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, private documents in Supabase, public media in R2." }
    },
    {
      "@type": "Question",
      "name": "Can Manifera migrate my file storage?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, architecture, secure flows and verified migration." }
    },
    {
      "@type": "Question",
      "name": "Does file delivery speed affect AI search visibility?",
      "acceptedAnswer": { "@type": "Answer", "text": "Indirectly, through speed and crawlability." }
    }
  ]
}
</script>