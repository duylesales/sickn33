Picture an IT manager at a company of a hundred-odd employees, asked to approve a new leave tool.

HR has started a trial. The IT manager clicks "Sign in with Google" and Google asks them to "continue to xptlqmvhrzke.supabase.co". A random-looking address, on a tool that will hold employee data. They write back that it "looked exactly like a phishing test". The trial is paused.

That happened twice to Jasper Mulder. He built Verlofzaken with Lovable and Supabase: a leave and absence tool where employees request time off and managers approve it, sold to HR managers at companies of 20 to 150 employees, with sign-up through Google Workspace accounts. Analytics told the rest of the story: about a quarter of people who clicked "Sign in with Google" never finished sign-up. The consent screen was still in testing mode with a default name. The privacy policy was a Google Doc link. And redirect URLs covered only the preview domain and production, so staging sign-ins landed on the live app.

LaunchStudio fixed it in 7 business days, including Google's review time, for €1,600. Privacy policy and terms moved to Jasper's own domain, the domain was verified in Search Console, and the consent screen got the Verlofzaken name, logo and authorised domains, then passed branding verification within four business days. A Supabase custom domain, auth.verlofzaken.nl, went live with DNS records and a new callback in Google, while the old callback stayed active for two weeks. Redirect URLs were set per environment, and authentication emails were rebranded with a sending address on the company domain.

Now the IT manager sees "Sign in to Verlofzaken", with the logo. Completed Google sign-ups rose from about 75% to 93% of attempts, and both paused prospects resumed and became customers after their IT contacts reviewed the new setup.

"I lost deals because of one screen I'd never really looked at. Now the first thing customers see is my brand, not a random address." - Jasper Mulder

What does your sign-in screen say to a sceptical IT manager?

https://launchstudio.eu/en/blog/why-does-google-login-show-a-supabase-url

#GoogleLogin #OAuth #Supabase #B2BSaaS #AIFounder #LaunchStudio #Manifera
