Database myths, from a Noordoostpolder farmer who let the AI design his schema.

Gijs Veenstra, a farmer with a software background, built Perceelbeheer with Bolt: land parcel management tracking soil data, crop history and lease agreements for farmers across the polder. He wrote most of the application logic himself, but let the AI tool generate the initial database schema and never reviewed it structurally.

MYTH: The AI knows how to design a production schema.
FACT: LaunchStudio's schema audit found three of the four common issues.

MYTH: Foreign keys make lookups fast.
FACT: The parcels table had a foreign key to farmers with no index, so lookups slowed noticeably once test data passed a few thousand rows.

MYTH: Sequential IDs are harmless.
FACT: Parcel IDs were sequential integers exposed in the API. A farmer could guess neighbouring parcel IDs and view lease details for parcels that weren't theirs.

MYTH: Schema changes through the AI chat are good enough.
FACT: There was no migration history at all. Every change had been applied ad hoc.

The fix, in 8 business days for €1,550: the missing indexes added, parcel identifiers migrated to non-sequential UUIDs with authorisation checks at the query level, and a version-controlled migration workflow using Prisma.

The result: Perceelbeheer now handles over 3,000 land parcels with query response times under 100ms, and Gijs can push schema updates without risking data integrity.

"I could write the application code, but I'd never actually designed a production database schema before - I just let the AI figure it out and assumed it knew what it was doing. It didn't, not really. LaunchStudio fixed the foundation without touching anything I'd built on top of it." - Gijs Veenstra

Has anyone reviewed the schema your AI tool designed?

https://launchstudio.eu/en/blog/ai-in-database-emmeloord

#AINativeFounder #LaunchStudio #Manifera #Emmeloord #DatabaseDesign
