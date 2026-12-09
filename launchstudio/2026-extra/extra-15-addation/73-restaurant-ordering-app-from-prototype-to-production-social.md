CASE FILE: The Friday night that nearly ended the pilot

SUBJECT: Pesanan, built by Dewi Sutanto with Lovable and Supabase for her Indonesian restaurant in Rotterdam. Pickup and delivery orders, no platform commissions.

THE NIGHT: After three quiet weeks of testing, Dewi promoted the app on social media. The following Friday evening, 63 orders arrived in about forty minutes, almost all for pickup between 18:00 and 19:00. The kitchen couldn't keep up.

EVIDENCE:
- No time slots, so every customer chose "as soon as possible".
- Orders hit the kitchen tablet as soon as checkout started, including several where payment later failed.
- Two customers got orders containing peanuts: the allergen field was free text, some dishes left it empty, and the satay sauce option added peanuts without updating it.
- Duplicate orders printed when Mollie retried webhooks.
- Menu photos of several megabytes slowed the app on mobile networks.

REMEDY (LaunchStudio, 12 business days, €4,800):
- Pickup and delivery slots with capacity per fifteen minutes, enforced in a database function, plus preparation times per dish category and a "pause orders" button.
- Orders reach the kitchen only after a verified Mollie webhook confirms payment, processed idempotently. Unpaid orders release their slot after ten minutes.
- Allergens as structured data per dish and option, shown before adding to the cart, with a change history.
- Compressed, cached images, VAT rates per product for food and alcoholic drinks, and kitchen realtime updates scoped to open orders.

VERDICT: The next Friday promotion brought 81 orders, spread across slots the kitchen could handle. No failed-payment orders in the kitchen. No duplicates. Dewi now saves the platform commission on most of her takeaway revenue, and two neighbouring restaurants have asked to use Pesanan.

STATEMENT: "The app worked perfectly until it worked too well. Now it tells customers when we can actually cook their food." - Dewi Sutanto

Is your ordering app ready for its best night?

https://launchstudio.eu/en/blog/restaurant-ordering-app-from-prototype-to-production

#FoodTech #Restaurants #Mollie #Supabase #AIFounder #LaunchStudio #Manifera
