A letter to the founder running a closed beta on Supabase

Dear founder,

Turn on Row Level Security before your beta testers upload real data, and index what they'll search.

Jun Wei, a former teacher in Singapore, saw a gap in how tutoring centres matched students with specialised tutors. With Cursor he built a tutor-matching platform: detailed tutor profiles, student performance tracking and scheduling, all on Supabase. Three tutoring centres joined a closed beta.

What happened:
- on day two, a tutor could see performance reviews of students at completely different centres,
- the AI-generated tables had no RLS enabled,
- as the centres uploaded thousands of historical records, dashboard load time went from 1 second to over 12, because no foreign keys or search fields were indexed.

What LaunchStudio did:
- enabled RLS across all 15 tables, with policies so tutors see only their assigned students and centre managers only their own centre,
- analysed the slow queries and added targeted PostgreSQL indexes, bringing the dashboard back under 1 second,
- moved the app from direct database connections to Supabase's pooled connection string,
- moved the sensitive tutor-payment calculation from the frontend into a secure Supabase Edge Function.

€1,900 with the Launch Ready package, in 6 business days. The beta finished with no further leaks or performance problems. The platform now serves 12 tutoring centres across Singapore and over 5,000 student records.

"Cursor helped me build the vision, but I didn't know what I didn't know about database security. LaunchStudio bulletproofed the backend just in time." - Jun Wei

Policies first, testers second,
The LaunchStudio team

P.S. How many of your tables have RLS switched on right now?

https://launchstudio.eu/en/blog/ai-database-setup-supabase-founders

#LaunchStudio #Manifera #AISaaS #SupabaseSecuritySetu #TechFounders
