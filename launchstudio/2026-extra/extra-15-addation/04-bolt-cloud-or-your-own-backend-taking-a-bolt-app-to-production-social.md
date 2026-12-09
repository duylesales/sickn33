📸 BEFORE ➜ AFTER: one wedding photo app, one venue chain contract

Ruben Smits, a wedding photographer in 's-Hertogenbosch, built Fotodeel in Bolt. Guests scan a QR code, upload photos to a shared gallery and download the best ones afterwards. A dozen weddings ran on Bolt's built-in hosting and database. Then a venue chain in Brabant wanted to offer it to every couple.

BEFORE: storage location unknown to the customer
AFTER: a Supabase project in Frankfurt

BEFORE: galleries protected only by an unguessable-looking link, while the file listing could be queried for any event
AFTER: around 41,000 photos in private buckets, Row Level Security per event for guests and the couple, signed URLs for downloads

BEFORE: photos kept indefinitely
AFTER: a scheduled function deleting photos 90 days after each event, as the contract required

BEFORE: a Stripe key in a frontend file
AFTER: the key moved into an edge function and rotated

BEFORE: no usage data for invoicing
AFTER: a monthly usage export for the venue chain

UNCHANGED: Ruben still edits the interface in Bolt, now pointed at his own backend.

The project: €4,900, Launch & Grow, 12 business days from first call to live. First season: around 140 events. The deletion job even became a selling point with other venues.

"Bolt Cloud was perfect for my first weddings. The moment a company asked where photos were stored, I needed my own answer." - Ruben Smits

Bolt Cloud or your own backend? The full comparison:

https://launchstudio.eu/en/blog/bolt-cloud-or-your-own-backend-taking-a-bolt-app-to-production

#BoltNew #Supabase #GDPR #EventTech #AIFounder #LaunchStudio #Manifera
