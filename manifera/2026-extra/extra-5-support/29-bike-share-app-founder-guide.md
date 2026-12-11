---
title: "What a Non-Technical Founder Should Know About Mobile App Development Before Building a Bike-Share App"
keywords: "bike share app development, bike sharing platform, GBFS feed, shared e-bike fleet management, mobile app development"
buyer_stage: "Awareness"
target_persona: "Non-Technical Founder"
---

# What a Non-Technical Founder Should Know About Mobile App Development Before Building a Bike-Share App

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "What a Non-Technical Founder Should Know About Mobile App Development Before Building a Bike-Share App",
  "description": "A founder's guide to building a bike-share app: docked versus dockless models, municipal permits and data sharing, smart locks and IoT connectivity, parking zones and geofencing, rebalancing and battery operations, pricing and payments, rider data, damage and vandalism, and what to build first.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "inLanguage": "en",
  "about": [{"@type": "Thing", "name": "Bike-share app"}, {"@type": "Thing", "name": "Mobile app development"}],
  "citation": [
    {"@type": "CreativeWork", "name": "General Bikeshare Feed Specification (GBFS), MobilityData", "url": "https://github.com/MobilityData/gbfs"},
    {"@type": "CreativeWork", "name": "General Data Protection Regulation (EU) 2016/679", "url": "https://eur-lex.europa.eu/eli/reg/2016/679/oj"},
    {"@type": "CreativeWork", "name": "OWASP Mobile Application Security Verification Standard", "url": "https://mas.owasp.org/MASVS/"},
    {"@type": "CreativeWork", "name": "Stripe: save and reuse payment methods", "url": "https://docs.stripe.com/payments/save-and-reuse"},
    {"@type": "CreativeWork", "name": "Apple App Review", "url": "https://developer.apple.com/distribute/app-review/"}
  ]
}
</script>

A bike-share app looks simple: find a bike on a map, scan a code, ride, park, pay. Riders expect it to take seconds. Behind those seconds is a fleet of physical assets spread across a city, each with a lock, a battery, a location and a condition, plus rules from the municipality on where bikes may be parked, how many may be deployed and what data must be shared. A bike-share company is an operations business that happens to have an app.

For a non-technical founder, this matters because the costs and risks sit mostly outside the app. Locks that do not open, bikes parked on pavements, empty batteries, vandalism, theft and fines from the city decide your margins and whether you keep your permit. The app and the platform behind it must help you control those things. This guide walks through the decisions to make before development starts.

## Key Takeaways

- **Choose docked, dockless or hybrid** deliberately; the choice affects hardware, permits, operations and app design.
- **The city is a stakeholder.** Permits often include rules on fleet size, parking and data sharing.
- **Open data standards such as GBFS** are widely used to publish real-time availability to cities and trip planners.
- **Lock and connectivity choices** determine reliability, battery life and cost per bike.
- **Operations tooling is as important as the rider app**: rebalancing, battery swaps, repairs and retrieval.
- **Location data is personal data** when linked to a rider, and must be handled with care.

## Choose Your Operating Model

Bike-share systems come in a few variants:

1. **Docked systems.** Bikes are taken from and returned to fixed stations. Parking chaos is limited, and stations can charge e-bikes, but stations are expensive and require space and permits.
2. **Dockless or free-floating systems.** Bikes can be parked anywhere within allowed areas, locked with an integrated lock. Cheaper to deploy and more convenient for riders, but harder to keep orderly.
3. **Hybrid systems with virtual stations.** Bikes are dockless but must be parked in designated zones, enforced by geofencing and incentives. Many cities now prefer this.
4. **Closed fleets** for companies, campuses or residential developments, with access limited to members.

The model affects everything from the data model to the app's map and the end-of-ride rules. Founders often start dockless and later have to adopt mandatory parking zones because the city requires it. If that is likely in your market, design for zones from the start.

## Decide Between Pedal Bikes and E-Bikes

E-bikes attract more riders, cover longer distances and handle hills, but they change the economics and the software. In the EU, pedal-assisted bikes whose motor assistance stops at 25 km/h are generally treated as bicycles, while faster vehicles fall under other rules. E-bikes need battery monitoring, charging or swapping logistics, safe battery storage to limit fire risk and pricing that covers higher costs per ride. The platform must show charge levels to riders, hide bikes with too little range, plan swaps for the operations team and track battery health over time. Many operators start with a mixed fleet and use data from the first months to decide where e-bikes earn their extra cost.

## Treat the Municipality as a Key Customer

In many European cities, shared bikes need a permit or a concession, and the conditions can be detailed: maximum fleet size, areas where bikes may or may not be parked, response times for removing badly parked bikes, requirements for e-bike batteries, user data protection and regular data reporting. Dutch cities, for example, have used permit systems for shared bikes to manage pavement space.

For your platform this means:

- **Configurable service areas and zones**, including no-parking, slow-riding and mandatory-parking zones, editable without a new app release.
- **Data sharing** with the city in agreed formats and frequencies.
- **Response workflows** for complaints about badly parked bikes, with time stamps proving how quickly they were handled.
- **Reporting** on fleet size, utilisation and incidents.

Losing a permit ends the business in that city, so build the features that keep the city satisfied as part of the core product.

## Publish Availability With Open Standards

The General Bikeshare Feed Specification, maintained by MobilityData, is an open data standard for shared mobility systems. It describes how to publish real-time information such as station locations, vehicle availability, pricing plans and service area rules. Trip planning apps and cities use GBFS feeds to show shared bikes alongside public transport and to monitor operators. For cities that need detailed operational data, other specifications, such as the Mobility Data Specification from the Open Mobility Foundation, are used in some markets.

Ask your development partner to plan GBFS output from the beginning. It is relatively easy when the internal data model has clear concepts of vehicles, stations or zones, statuses and pricing, and much harder to retrofit onto a model built only for your own app. Publishing a feed also helps riders discover your bikes in apps they already use.

## Choose Locks and Connectivity Carefully

Every bike in a dockless system needs a smart lock or an IoT module that can report location, receive unlock commands and report the lock state. Decisions here affect reliability and cost for years:

| Choice | Options | Considerations |
| --- | --- | --- |
| Unlock method | Cellular command, Bluetooth from the phone, or both | Cellular works without pairing but fails in poor coverage; Bluetooth works offline but depends on the phone |
| Location | GPS, with cellular or Wi-Fi assistance | Accuracy in dense streets, battery use, update frequency |
| Power | Dedicated battery, e-bike battery, dynamo or solar | How often operations teams must charge or swap |
| Lock state | Sensor confirms closed lock | Needed to end rides reliably and prevent disputes |

A good design uses both cellular and Bluetooth, so rides can start and end even where coverage is poor. It also handles the case where a rider ends the trip in the app but the lock reports open, or the reverse. These edge cases cause many support contacts and unfair charges if not handled well.

Security matters too: unlock commands must be authenticated and not replayable, and the app must protect tokens and keys on the device. The OWASP Mobile Application Security Verification Standard is a useful reference for the mobile side.

## Make Parking Rules Clear and Fair

Badly parked bikes are the main source of public complaints and municipal pressure. Your app can help:

- **Show allowed and forbidden parking areas** on the map, with clear colours and explanations.
- **Check location when the ride ends**, and refuse to end the ride or apply a fee when the bike is outside allowed areas.
- **Ask for a parking photo** at the end of the ride, which helps resolve disputes and encourages care.
- **Use incentives**, such as discounts for parking in preferred zones or for ending rides where bikes are needed.

GPS is not perfect in dense streets, so allow for tolerance and give riders a way to contest a fee. Fair rules applied consistently reduce complaints from both riders and the city.

## Build Operations Tools From Day One

Bike-share margins depend on how efficiently your team keeps bikes available, charged and in good condition. Operations work includes:

- **Rebalancing**: moving bikes from areas where they accumulate to where demand is, often at night.
- **Battery swapping** for e-bikes, planned by charge levels and locations.
- **Repairs and inspections**, triggered by rider reports, sensor data or schedules.
- **Retrieval** of badly parked, damaged or abandoned bikes, sometimes under time limits set by the city.

The operations team needs its own app or interface showing bikes by status, battery level and location, with task lists, optimised routes and the ability to lock, unlock and change status. Each completed task should be recorded with a timestamp and location, which also serves as evidence for the city. Without this tooling, operations become guesswork and costs rise quickly.

## Design Pricing and Payments for Short Trips

Bike-share trips are short and frequent, which shapes payments:

- **Pricing models**: unlock fee plus per-minute rate, ride passes, monthly subscriptions and discounts for students or low-income residents, which some cities require.
- **Payment timing**: the final amount is known only at the end of the ride, so the card must be chargeable without the rider present. Saving payment methods correctly for later charges, as payment providers such as Stripe document, avoids failed payments.
- **Wallets and top-ups**: prepaid balances reduce transaction fees for small amounts.
- **Fees**: for parking outside zones, damage or lost bikes, stated clearly in your terms and backed by evidence.

Keep prices, passes and discounts configurable in the back office, because they will change with competition and city requirements.

## Protect Rider Data

Trip data shows where people go and when, which can reveal home addresses, workplaces, habits and sensitive visits. Under the General Data Protection Regulation, location data linked to a rider is personal data. Good practice includes:

- **Collect location for clear purposes**: finding and unlocking bikes, billing, parking enforcement, safety and theft recovery.
- **Set retention periods** for detailed trip routes, and aggregate or anonymise data used for planning.
- **Share aggregated data** with cities where possible, and be careful with individual trip records, which can be re-identified.
- **Explain clearly** what is collected and why.

Cities sometimes request detailed trip data. Agree on formats and safeguards that meet their needs without exposing riders unnecessarily.

## Plan for Damage, Theft and Vandalism

Every shared fleet faces vandalism and theft. Design for it:

- **Alerts** when a bike moves without an active ride or leaves the service area.
- **Damage reporting** in the rider app, routed to operations.
- **Bike status** that takes damaged bikes out of service automatically.
- **Evidence** for insurance and police reports.

Measure losses per bike and per area, and use them in decisions on fleet placement and hardware.

## Measure What Drives Viability

Track from launch:

- Trips per bike per day, by area and time.
- Unlock success rate and time to unlock.
- Share of rides ended outside allowed areas.
- Battery-related unavailability for e-bikes.
- Operations cost per trip.
- Complaints and their handling time.
- Damage and loss rates.

## Plan for Change

App updates are rarely the bottleneck; Apple states that it typically reviews at least half of submissions within 24 hours and 90 percent within 48 hours. The bottleneck is rules built into the app. Service areas, zones, prices and fees must live on the server.

## What to Build First

A realistic first release for one city:

1. Rider sign-up with payment method and optional identity checks where required.
2. Map with available bikes, zones and prices.
3. Unlock and lock with cellular and Bluetooth, and reliable ride end detection.
4. End-of-ride parking checks with photos and zone rules.
5. Payments with saved methods, passes and transparent fees.
6. An operations app for rebalancing, batteries, repairs and retrieval.
7. GBFS feed and reports for the municipality.

## Common Mistakes

- Designing for free-floating parking when the city will require zones.
- Single-channel locks that fail in poor coverage.
- No operations tooling.
- Hardcoded service areas and prices.
- Keeping detailed trip histories indefinitely.
- Treating the municipality as an afterthought.

## How Manifera Helps Micromobility Founders

Manifera builds mobility platforms: rider apps, IoT lock and telematics integrations, geofencing and zone management, operations apps, payments with passes and later charges, GBFS feeds and municipal reporting. Our project leads in Amsterdam, at Herengracht 420, work with you on scope and European requirements, while our engineering teams in Ho Chi Minh City build and test the platform. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [mobile app development services](https://www.manifera.com/services/mobile-app-development/) or [talk to our team](https://www.manifera.com/contact-us/).

## Frequently Asked Questions (FAQ)

### (Scenario: founder choosing docked or dockless) Which model should I start with?

It depends on the city. Dockless is cheaper to deploy, but many cities now require designated parking zones. A hybrid model with virtual stations is often the safest starting point.

### (Scenario: city asking for data) What is GBFS and do I need it?

The General Bikeshare Feed Specification is an open standard for publishing real-time availability, pricing and service areas. Many cities and trip planners use it, so plan for it from the start.

### (Scenario: founder choosing locks) Should unlocking work over Bluetooth or mobile network?

Both. Cellular commands work without pairing; Bluetooth works where coverage is poor. Combining them avoids stranded riders and failed ride ends.

### (Scenario: complaints about bikes on pavements) How can the app reduce bad parking?

Show zones clearly, check location at ride end, require parking photos, apply fair fees with tolerance and reward parking in preferred areas.

### (Scenario: founder reviewing privacy) Is trip data personal data?

Yes, when linked to a rider. Collect it for clear purposes, set retention periods and share aggregated rather than individual data where possible.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: founder choosing docked or dockless) Which model should I start with?", "acceptedAnswer": {"@type": "Answer", "text": "It depends on the city; a hybrid model with virtual stations is often the safest start."}},
    {"@type": "Question", "name": "(Scenario: city asking for data) What is GBFS and do I need it?", "acceptedAnswer": {"@type": "Answer", "text": "An open standard for publishing availability, pricing and service areas, widely used by cities and trip planners."}},
    {"@type": "Question", "name": "(Scenario: founder choosing locks) Should unlocking work over Bluetooth or mobile network?", "acceptedAnswer": {"@type": "Answer", "text": "Both, so rides can start and end even in poor coverage."}},
    {"@type": "Question", "name": "(Scenario: complaints about bikes on pavements) How can the app reduce bad parking?", "acceptedAnswer": {"@type": "Answer", "text": "Clear zones, location checks at ride end, parking photos, fair fees and incentives."}},
    {"@type": "Question", "name": "(Scenario: founder reviewing privacy) Is trip data personal data?", "acceptedAnswer": {"@type": "Answer", "text": "Yes when linked to a rider; limit purposes, set retention and share aggregated data where possible."}}
  ]
}
</script>
