Notarize's hosting bill, in numbers.

€40
Sander Willems's usual monthly hosting bill for Notarize, a document e-signature tool for small Dutch businesses built with Cursor and a self-managed backend.

€300+
The bill one billing cycle later, after a feature launch drove a spike in file uploads.

2 things he was watching
Database growth and compute.

1 thing he wasn't
Bandwidth egress, never separated out as its own line item.

Several megabytes
The size of a typical signed document, often downloaded multiple times. That was the real driver.

0 CDN layers
The LaunchStudio infrastructure review found every download served straight from the storage bucket at full bandwidth cost, with nothing caching repeat downloads. Most AI-assisted setups skip it, because it's an infrastructure decision, not a feature.

1 fix
Routing file delivery through a properly configured CDN. Not a bigger budget.

More than half
The cut in monthly bandwidth cost within the first billing cycle after the change.

0 lines of user-facing code changed
No change to the product itself.

5 business days, €1,100
Scoped infrastructure review and CDN configuration.

"I was watching my database bill like a hawk and completely missed that bandwidth was the thing actually spiking. Nobody tells you egress is its own budget line until you're staring at an invoice that doesn't match anything you were tracking." - Sander Willems

Do you know what share of your hosting bill is egress?

https://launchstudio.eu/en/blog/what-hosting-actually-costs-at-100-1000-10000-users

#IndieHacker #SaaS #LaunchStudio #Manifera #ProductionReady #AICoding
