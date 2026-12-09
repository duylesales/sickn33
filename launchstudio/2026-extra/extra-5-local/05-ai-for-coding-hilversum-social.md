The client spotted their unreleased promo video in a Google image cache preview.

It was meant to be under embargo. It lived on MediaFlow, a scheduling and rough-cut review tool built with Lovable by Lotte Jansen, a production coordinator in Hilversum, for freelance video crews working across the region's production houses. Directors uploaded unpublished footage there for client review. Three small production companies had started using it within weeks of launch.

So how did it end up in a search engine's cache?

The trail led back to a publicly indexable storage URL. The storage bucket holding uploaded footage had no access restrictions. Anyone with a direct link could watch unpublished, client-embargoed footage without logging in at all.

In media, that isn't a minor bug. A leaked unpublished asset can end a client relationship on the spot.

LaunchStudio audited storage access and locked the bucket down behind signed, time-limited URLs tied to authenticated sessions. Upload validation was added to prevent similar misconfigurations in the future. It took 5 business days and cost €1,300. A follow-up scan found no further exposure.

Now unpublished footage stays where it belongs: with the people who are allowed to see it.

"In media, an unpublished asset leaking isn't just embarrassing - it can break a client relationship instantly. I had no idea the storage itself was the weak point." - Lotte Jansen

Who can open your users' uploads without logging in?

https://launchstudio.eu/en/blog/ai-for-coding-hilversum

#AINativeFounder #LaunchStudio #Manifera #AIforCoding #Hilversum
