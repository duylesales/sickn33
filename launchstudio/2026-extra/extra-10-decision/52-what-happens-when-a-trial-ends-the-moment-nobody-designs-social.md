Wouter Claessens spent a month making his product more convincing. Nine customers had already been convinced.

Wouter runs Dossierly, a document-organisation tool for small legal practices, built in Bolt. A 14-day trial, card details collected at signup. Conversion sat at 9%, and he assumed the product just wasn't compelling enough.

Two behaviours in his own code were responsible.

The first: an hourly expiry check. When it fired, the account was redirected to a subscribe page with no access to anything. Including the documents the customer had spent two weeks uploading. Several firms assumed their files had been deleted.

The second: failed charges were caught and the subscription marked inactive. No retry. No notification.

Three months of payment provider logs showed 11 declined first charges. Nine were soft declines that a standard retry would very likely have cleared.

Nine customers had tried to pay, and been silently treated as churned.

The rebuild changed expiry to a read-only state enforced at database level. It added a three-message notification sequence, a 3-day grace period with a retry schedule, and card-failure emails linking straight to a card-update page.

Over the next two months, trial-to-paid conversion rose from 9% to 21%. The recovered soft declines accounted for roughly half the increase. Trial and billing lifecycle rebuild: 4 business days, fixed price.

"I spent a month trying to make the product more convincing. The problem was that nine people had already been convinced and my own code turned them away." - Wouter Claessens

What does your product do when a customer's first charge fails?

https://launchstudio.eu/en/blog/what-happens-when-a-trial-ends-the-moment-nobody-designs

#SaaS #Billing #ChurnPrevention #FounderLife #LaunchStudio #Manifera
