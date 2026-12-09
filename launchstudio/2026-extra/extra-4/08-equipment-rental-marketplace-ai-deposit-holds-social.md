Running a rental marketplace with deposit holds? Tick what's true:

☐ You tested the booking flow and the payment
☐ You never tested what happens days after an item is marked "returned"
☐ "Confirm return" updates a status in your database
☐ You're not sure that same action actually releases the payment hold
☐ When a deposit goes missing, you check Stripe by hand, transaction by transaction

How many did you tick? Sven Bakker ticked all five.

Sven, a founder in Haarlem, built GereedschapDeel with Lovable: a peer-to-peer marketplace for renting power tools and garden equipment between neighbours. Listings, messaging and Stripe checkout worked smoothly in testing. Once real rentals started completing, some deposit holds were released within minutes of a confirmed return. Others sat there for days with no error and no notification. Renters emailed Sven asking where their deposit was.

The cause: the return-confirmation action only updated a status column. The actual Stripe PaymentIntent release lived in a separate admin-only function that was never connected to the button.

What LaunchStudio fixed, in 3 business days for €650:
✔ The UI action and the Stripe release now fire from the same server-side function
✔ A 72-hour auto-release timeout if either party never clicks confirm
✔ A Stripe webhook listener that keeps the database matched to reality, even when a hold changes state outside the app

Deposit releases went from an unpredictable multi-day wait to confirmed within minutes of return.

"I'd tested the booking and the payment. I never thought to test what happens three days after someone clicks 'returned.' That's the part that was actually breaking." - Sven Bakker

Does your "confirm" button actually trigger the payment action, or just update a status?

https://launchstudio.eu/en/blog/equipment-rental-marketplace-ai-deposit-holds

#AINativeFounder #LaunchStudio #Manifera #Marketplace #FinTech
