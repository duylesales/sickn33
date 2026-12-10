A letter to the founder whose search "is not great"

Dear founder,

Before rebuilding your catalogue, measure your searches.

Wietse Kamphuis runs Onderdeelshop, a catalogue of spare parts for agricultural machinery serving dealers across Friesland and Groningen, built in Lovable, with about 18,000 products. Dealers search by part number, machine model or description. The complaints were vague: "your search is not great".

Logging showed 34% of searches returned zero results. The causes were almost entirely mechanical:
- search was case-sensitive,
- it matched only the product title,
- part numbers written with a hyphen in the catalogue and without one by the dealer never matched,
- model names differing by a space failed,
- any term only in the description was invisible.

Four business days of work:
- a searchable representation combining title, part number, description and machine compatibility, maintained automatically by the database,
- Dutch language configuration for stemming,
- trigram similarity for part numbers, so hyphens and spacing stopped mattering,
- relevance weighting with part number highest, plus proper indexing,
- an empty state suggesting the nearest matches,
- continued logging of failed searches.

Zero-result searches fell from 34% to under 6%. The remaining failures became a useful weekly list of parts dealers wanted that the catalogue genuinely didn't carry, and three were added as stocked lines. €1,900.

"I thought I had a catalogue problem. I had a search problem, and a third of my dealers were being told we didn't sell things we had in stock." - Wietse Kamphuis

Measure before you rebuild,
The LaunchStudio team

P.S. What share of your searches return zero results?

https://launchstudio.eu/en/blog/search-in-ai-built-apps-what-actually-works

#Search #PostgreSQL #Lovable #Supabase #LaunchStudio #Manifera
