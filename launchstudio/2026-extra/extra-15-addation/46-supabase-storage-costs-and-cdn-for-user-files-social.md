A family is selling their house. The photographer has been, the photos are in, the listing isn't live yet.

Anyone who guessed the right path could already look inside their living room.

That was one of the findings at Woningfoto, Lieke Mol's tool for estate agents, built with Bolt and Supabase. Agents upload property photos, organise them per listing, share galleries with sellers and export to listing websites. After a year with 60 agencies, her Supabase bill was growing several times faster than revenue, mostly from storage egress.

Why? Photographers uploaded originals of 8 to 15 MB, and those originals were served everywhere, including the thumbnail grid. Everything sat in a public bucket, with paths based on listing addresses. Photos kept their GPS metadata. Photos of sold or withdrawn listings were never deleted. And about 30% of storage was orphaned uploads from abandoned forms.

LaunchStudio's fix (8 business days, €2,900):
🖼️ Browser-side resizing to 2,400 pixels, compression and metadata stripping before upload, with thumbnail and medium variants created at upload
🔐 Gallery and seller photos in a private bucket, with organisation-based storage policies and signed URLs valid for a few hours
🌍 Photos for public listings copied to a public bucket with long cache durations
🗃️ A metadata table linking every file to a listing
🧹 A nightly job removing orphans, and deletion of sold listings' photos after an agreed retention period

Storage dropped about 70%. Egress fell over 80%. The bill went back to a sensible share of revenue. And interior photos of unsold homes are no longer public, something two agencies checked before renewing.

"I was paying to send fifteen-megabyte photos to thumbnails the size of a stamp, and anyone could see inside my clients' homes. Fixing it saved money and my reputation." - Lieke Mol

What is your storage bill really paying for?

https://launchstudio.eu/en/blog/supabase-storage-costs-and-cdn-for-user-files

#Supabase #CloudCosts #CDN #RealEstate #AIFounder #LaunchStudio #Manifera
