---
title: "PostGIS for Geospatial Applications: Building Location-Aware Business Software in the Netherlands"
keywords: "postgis for geospatial applications, location-aware software, gis web application development, pdok bag integration, spatial database postgresql"
buyer_stage: "Consideration"
target_persona: "CTO / Product Manager / GIS Lead in Utilities, Real Estate or Logistics"
---

# PostGIS for Geospatial Applications: Building Location-Aware Business Software in the Netherlands

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "PostGIS for Geospatial Applications: Building Location-Aware Business Software in the Netherlands",
  "description": "A practical guide to building geospatial business applications with PostGIS: what PostGIS adds to PostgreSQL, geometry and geography types, coordinate reference systems including the Dutch RD New system, spatial indexes and queries, open standards from the OGC and GeoJSON, Dutch open data from PDOK and the BAG, web maps with Leaflet and MapLibre, performance, data quality, privacy of location data, a worked example and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-03-30",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/postgis-geospatial-applications"},
  "about": [{"@type": "Thing", "name": "PostGIS"}, {"@type": "Thing", "name": "Geospatial applications"}, {"@type": "Thing", "name": "Geographic information systems"}],
  "citation": [
    {"@type": "CreativeWork", "name": "PostGIS", "url": "https://postgis.net/"},
    {"@type": "CreativeWork", "name": "PostGIS documentation", "url": "https://postgis.net/documentation/"},
    {"@type": "CreativeWork", "name": "PostGIS workshop: Introduction to PostGIS", "url": "https://postgis.net/workshops/postgis-intro/"},
    {"@type": "CreativeWork", "name": "Open Geospatial Consortium: Standards", "url": "https://www.ogc.org/standards/"},
    {"@type": "CreativeWork", "name": "GeoJSON", "url": "https://geojson.org/"},
    {"@type": "CreativeWork", "name": "RFC 7946: The GeoJSON Format", "url": "https://www.rfc-editor.org/rfc/rfc7946"},
    {"@type": "CreativeWork", "name": "PDOK", "url": "https://www.pdok.nl/"},
    {"@type": "CreativeWork", "name": "Kadaster: Basisregistratie Adressen en Gebouwen (BAG)", "url": "https://www.kadaster.nl/zakelijk/registraties/basisregistraties/bag"},
    {"@type": "CreativeWork", "name": "Leaflet", "url": "https://leafletjs.com/"},
    {"@type": "CreativeWork", "name": "MapLibre", "url": "https://maplibre.org/"},
    {"@type": "CreativeWork", "name": "GDPR Article 5: Principles relating to processing of personal data", "url": "https://gdpr-info.eu/art-5-gdpr/"}
  ]
}
</script>

A Dutch company that installs and maintains heat pumps and solar panels manages more than thirty thousand installations across the country. Planning service visits is a daily puzzle: which technician is closest, which installations in a neighbourhood are due for maintenance, which addresses fall within a grid operator's congestion area, which customers are affected by a planned outage. Today, addresses live in the CRM as text, planners use online maps in a browser tab and coordinators copy postcodes into spreadsheets to estimate distances. The operations director wants a planning tool that understands location: show installations on a map, find nearby jobs, filter by region and calculate realistic routes.

Location is part of almost every business process, but many systems treat it as a line of text. Geospatial databases make location queryable. PostGIS, the spatial extension for PostgreSQL, is one of the most widely used open-source foundations for location-aware applications. This guide explains how PostGIS works, how to use Dutch open geodata and how to build reliable, performant map-based business software.

## Key Takeaways

- **PostGIS adds spatial types, functions and indexes to PostgreSQL**, turning a standard database into a geospatial database.
- **Geometry and geography types** store points, lines and polygons, with functions for distance, containment, intersection and more.
- **Coordinate reference systems matter**: the Netherlands commonly uses RD New for precise local measurements alongside WGS 84 for web maps and GPS.
- **Spatial indexes** make queries such as "all installations within five kilometres" fast on large datasets.
- **Dutch open geodata through PDOK and the BAG** provides addresses, buildings, boundaries and more.
- **Open standards** from the OGC and formats such as GeoJSON keep data interoperable.
- **Location data about people is personal data**, requiring purpose limitation, minimisation and security.

## What PostGIS Adds to PostgreSQL

The PostGIS project describes itself as extending PostgreSQL with support for storing, indexing and querying geospatial data. In practice, it adds:

- **Spatial data types** for points, lines, polygons and collections, as well as raster data.
- **Hundreds of spatial functions** for measuring, comparing, transforming and analysing geometries.
- **Spatial indexes** based on GiST and other index types.
- **Support for coordinate reference systems** and transformations between them.
- **Import and export** of common formats, including GeoJSON, well-known text and shapefiles through tooling.

Because PostGIS is an extension of PostgreSQL, spatial data sits alongside business data in the same database. A query can join installations, customers, contracts and service history with spatial conditions, in one SQL statement, with transactions and constraints. This integration is a major advantage over separate GIS systems that must be synchronised with business databases.

## Geometry and Geography

PostGIS offers two main ways to store spatial data.

| Type | Model | Strengths | Considerations |
| --- | --- | --- | --- |
| Geometry | Planar coordinates in a chosen coordinate reference system | Fast, rich function support, precise in a projected local system | Distances in degrees are meaningless; use a projected system for measurements |
| Geography | Coordinates on the earth's spheroid, longitude and latitude | Correct distances over long ranges without projection | Fewer functions, somewhat slower |

For applications focused on the Netherlands, storing data as geometry in the Dutch national system, or storing in WGS 84 and transforming to RD New for precise calculations, are both common. The PostGIS introduction workshop explains these concepts with practical examples and is a good starting point for developers new to spatial data.

## Coordinate Reference Systems in the Netherlands

A coordinate reference system defines how coordinates relate to locations on earth. Two systems are especially relevant:

- **WGS 84**, used by GPS devices, smartphones and web mapping libraries, with coordinates in degrees of longitude and latitude.
- **RD New**, the Dutch national grid based on the Rijksdriehoeksstelsel, with coordinates in metres, commonly used by Dutch government datasets and for precise measurements within the Netherlands.

Many Dutch datasets, including those from PDOK, are available in RD New and often also in other systems. Applications should store each geometry with its correct system identifier, transform deliberately and avoid mixing systems in calculations. A classic error is calculating distances on WGS 84 coordinates as if they were metres, which produces nonsense.

## Spatial Queries

PostGIS makes common location questions straightforward in SQL:

- **Proximity**: find all installations within five kilometres of a technician's location.
- **Nearest neighbours**: find the ten closest service technicians to a fault.
- **Containment**: which installations lie within a municipality, postcode area or grid congestion zone?
- **Intersection**: which assets intersect a planned roadworks area?
- **Aggregation**: count installations per neighbourhood for capacity planning.
- **Buffering**: create an area around a cable route or pipeline for impact analysis.

These queries combine naturally with business conditions, such as "installations within this region whose maintenance is due next month and whose customer has a premium contract".

## Spatial Indexes and Performance

Without an index, a proximity query compares every row with the search location. With a spatial index, PostGIS quickly narrows candidates using bounding boxes before precise calculations. For tables with tens of thousands or millions of features, indexes make the difference between milliseconds and minutes.

Performance practices include:

- **Create spatial indexes** on geometry columns used in queries.
- **Use index-aware functions**, such as distance-within functions rather than computing exact distances for every row and filtering afterwards.
- **Simplify complex polygons** for display and for coarse filtering, keeping detailed versions for precise analysis.
- **Subdivide very large polygons**, such as national boundaries or large administrative areas, to improve index efficiency.
- **Analyse query plans** with EXPLAIN to verify index usage.
- **Generate vector tiles** for map display of large datasets instead of sending all features to the browser.

## Open Standards and Formats

Interoperability matters because geospatial data comes from many sources and must be shared with many tools. The Open Geospatial Consortium publishes widely adopted standards, including Simple Features for geometry models, Web Map Service and Web Feature Service for publishing maps and features and the newer OGC API standards that use modern web conventions. PostGIS implements the Simple Features model and supports these interoperability standards through compatible server software.

GeoJSON, specified in RFC 7946, is the standard JSON format for geographic features in web applications. It uses WGS 84 coordinates, which is why transformation from RD New is often needed when serving data to web maps. PostGIS can output GeoJSON directly from queries.

## Dutch Open Geodata: PDOK and the BAG

The Netherlands has rich open geodata. PDOK, the Dutch public service for geodata, provides access to datasets from government organisations through standardised services and downloads, including topographic maps, aerial imagery, administrative boundaries, cadastral parcels, postcode areas and many thematic datasets.

The Basisregistratie Adressen en Gebouwen, known as the BAG, managed by the Kadaster, contains all addresses and buildings in the Netherlands, including building footprints, construction years and functions. For business applications, the BAG is invaluable: it allows geocoding addresses to precise coordinates, validating addresses, enriching customer data with building characteristics and linking installations to buildings. PDOK offers location services for searching and geocoding addresses based on these registers.

Using authoritative open data improves data quality and reduces dependence on commercial geocoding services. Licensing and terms of use of each dataset should be checked, and data should be refreshed regularly because registers change.

## Web Maps

Users interact with spatial data through maps. Common open-source libraries include:

- **Leaflet**, a lightweight JavaScript library for interactive maps, easy to use for many business applications.
- **MapLibre**, an open-source library for rendering vector tiles with high performance and flexible styling, suited to large datasets and modern map designs.

Background maps can come from PDOK services, OpenStreetMap-based providers or commercial providers, each with its own terms. Business data is typically served from PostGIS through an API, as GeoJSON for small datasets or as vector tiles for large ones. Good map interfaces combine the map with lists, filters and detail panels, because users often need to switch between spatial and tabular views.

## Routing and Travel Times

Straight-line distance is a poor proxy for travel time in a country with rivers, canals and road networks. For planning, routing engines calculate travel times over road networks. Open-source routing engines can be self-hosted with OpenStreetMap data, and pgRouting extends PostGIS with routing functions for networks stored in the database. Commercial routing services offer traffic-aware travel times. A common architecture uses PostGIS for candidate selection, such as all technicians within a region, and a routing engine for precise travel times and route optimisation.

## Serving Spatial Data Through APIs

Most applications should not let browsers or partners query PostGIS directly. An API layer between the database and clients enforces authorisation, limits result sizes and offers stable contracts. Typical endpoints return features within a bounding box, features near a point, features within an administrative area or details of a single feature, as GeoJSON with properties needed by the interface. For large datasets, a vector tile endpoint generates tiles on demand from PostGIS or serves pre-generated tiles from storage, letting the map render hundreds of thousands of features smoothly.

For integration with GIS professionals and partners, publishing data through OGC-compliant services or OGC API endpoints allows desktop GIS software and other platforms to consume the data without custom work. Open-source map servers can publish PostGIS tables as standard services with styling and access control. Choosing standards here saves effort when a grid operator, municipality or customer asks for data in a format their tools understand.

## Spatial Analysis for Business Decisions

Beyond operational maps, spatial data supports strategic decisions. A service company can analyse coverage: how many customers live within thirty minutes' travel of each depot, and where a new depot would reduce travel time most. A real estate investor can combine building data from the BAG with energy labels and market data to identify buildings with renovation potential. A retailer can analyse catchment areas around stores. A utility can overlay asset locations with flood risk, soil types or planned infrastructure works.

Such analyses combine PostGIS functions for areas, distances and overlaps with business data and, often, external datasets. Results are best presented as maps alongside clear tables and conclusions, because decision makers need both the spatial picture and the numbers. Analyses should document the data sources, dates and assumptions used, since spatial datasets change and decisions may be revisited later.

## Testing Spatial Features

Spatial logic deserves automated tests just like other business logic. Tests can use small, hand-crafted geometries with known answers: a point just inside and just outside a boundary, two locations at a known distance, a polygon with a hole. Coordinate transformation tests verify that a known location in RD New transforms to the expected WGS 84 coordinates within tolerance. Performance tests on realistic data volumes ensure that indexes are used as expected. Visual checks remain useful too: plotting test results on a map quickly reveals swapped coordinates or misaligned layers that numeric tests might miss.

## Mobile and Field Use

Location-aware software is often used in the field: technicians navigating to installations, inspectors recording defects at precise locations, sales staff visiting prospects. Mobile apps can capture GPS positions and photos, show nearby assets on a map and work offline with cached map tiles and data for the day's route. Positions captured by phones have limited accuracy, typically several metres and worse near tall buildings or indoors, so applications should store the reported accuracy with each position and avoid treating rough positions as exact. For assets that need precise locations, such as underground cables, professional surveying equipment or reference data from authoritative registers remains necessary.

Synchronising field edits back to PostGIS requires conflict handling, for example when two inspectors update the same asset. Recording who changed which geometry and when supports both quality control and audit requirements.

## Scaling and Operations

PostGIS runs wherever PostgreSQL runs, including managed database services from major cloud providers, which usually support the extension. Large spatial datasets benefit from the same practices as other PostgreSQL workloads: sufficient memory for indexes, regular vacuuming and analysis, partitioning very large tables, read replicas for heavy map traffic and backups tested by restoring. Upgrading PostGIS versions alongside PostgreSQL upgrades should be planned and tested, because spatial functions occasionally change behaviour or performance between versions.

## Data Quality

Spatial data has its own quality issues: addresses that do not geocode, coordinates swapped between latitude and longitude, geometries in the wrong coordinate system, invalid polygons with self-intersections and duplicate features. PostGIS includes functions to validate and repair geometries. Pipelines should check validity, coordinate ranges and system identifiers on import, and geocoding results should be reviewed when confidence is low. Linking records to authoritative identifiers, such as BAG address identifiers, makes data more robust than relying on free-text addresses.

## Privacy of Location Data

Location data about people is personal data under the GDPR and can be highly revealing: home addresses, movement patterns of employees and customers' presence at specific places. The principles of purpose limitation and data minimisation apply directly.

- **Track employees' locations only for clear purposes**, such as dispatching during working hours, with transparency and, in the Netherlands, works council involvement where required.
- **Reduce precision** where exact locations are not needed, for example aggregating to postcode areas for analytics.
- **Limit retention** of location histories.
- **Restrict access** to maps and data showing individuals' locations.
- **Be careful with combined datasets**, as combining location with other data can make individuals identifiable even when names are removed.

## A Worked Example: Planning Heat Pump Maintenance

Return to the installation company. The team adds PostGIS to the existing PostgreSQL database. Customer addresses are geocoded against the BAG through PDOK location services and linked to BAG address identifiers, with low-confidence matches reviewed manually. Installations are stored as points in RD New, with spatial indexes. Grid congestion areas and municipal boundaries are imported from open data sources and refreshed monthly. The planning tool shows installations on a MapLibre map with vector tiles generated from PostGIS, filtered by maintenance due date, contract type and region. When a fault is reported, the system finds the nearest available technicians using a spatial query and calculates travel times with a self-hosted routing engine. Technicians' locations are shared only during working hours and kept for a limited period. Planners now assign jobs in minutes instead of half an hour, and the company can tell a grid operator within seconds which customers are affected by a planned outage.

## Common Mistakes

- Storing addresses only as text without coordinates or authoritative identifiers.
- Calculating distances in degrees as if they were metres.
- Mixing coordinate reference systems without transformations.
- No spatial indexes on large tables.
- Sending tens of thousands of features to the browser instead of using vector tiles.
- Using straight-line distance for planning where road travel time matters.
- Ignoring invalid geometries from imported data.
- Tracking employee locations without clear purpose, transparency and retention limits.
- Using open datasets without checking licences and refreshing them.
- Treating phone GPS positions as exact without recording their accuracy.

## How Manifera Builds Geospatial Applications

Manifera builds location-aware business software: PostGIS data models, geocoding with Dutch open data from PDOK and the BAG, spatial APIs, interactive maps with Leaflet and MapLibre, vector tiles, routing integration and privacy-conscious handling of location data. We help utilities, real estate, logistics and service companies turn addresses into actionable insight. Our engineers in Ho Chi Minh City design, build and maintain these applications, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [web application development services](https://www.manifera.com/services/web-app-develop/).

## Frequently Asked Questions (FAQ)

### (Scenario: CTO) Do we need a separate GIS system, or is PostGIS enough?

For many business applications, PostGIS alongside your business data is enough and simpler to maintain. Specialised GIS software remains useful for advanced cartography and analysis by GIS professionals.

### (Scenario: GIS lead) Which coordinate system should we use?

Store each geometry with its correct system. RD New suits precise measurements in the Netherlands; WGS 84 suits GPS and web maps. Transform deliberately between them.

### (Scenario: Product manager) Can we use Dutch government address data in our product?

Yes. The BAG and other datasets through PDOK are open data; check the terms of each dataset and refresh regularly.

### (Scenario: Works council member) Is tracking technicians' locations allowed?

Only for clear, legitimate purposes, with transparency, limited retention and, where required, works council involvement.

### (Scenario: Marketing manager) Can location data improve our marketing?

Yes, for example by analysing coverage and potential by region. CEO Herre Roelevink notes that accurate service area and location information on your website also helps customers, search engines and AI assistants find you for local searches.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CTO) Do we need a separate GIS system, or is PostGIS enough?", "acceptedAnswer": {"@type": "Answer", "text": "Often PostGIS is enough; specialised GIS suits advanced professional analysis."}},
    {"@type": "Question", "name": "(Scenario: GIS lead) Which coordinate system should we use?", "acceptedAnswer": {"@type": "Answer", "text": "RD New for Dutch measurements, WGS 84 for GPS and web maps."}},
    {"@type": "Question", "name": "(Scenario: Product manager) Can we use Dutch government address data in our product?", "acceptedAnswer": {"@type": "Answer", "text": "Yes; check dataset terms and refresh regularly."}},
    {"@type": "Question", "name": "(Scenario: Works council member) Is tracking technicians' locations allowed?", "acceptedAnswer": {"@type": "Answer", "text": "Only with clear purpose, transparency, limited retention and consultation."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager) Can location data improve our marketing?", "acceptedAnswer": {"@type": "Answer", "text": "Yes; regional analysis and accurate service area information help."}}
  ]
}
</script>
