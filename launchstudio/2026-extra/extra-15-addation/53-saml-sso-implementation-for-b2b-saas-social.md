🎬 "One Condition" (dramatized, real facts)

SCENE 1. A hospital group in Zuid-Holland. Around 3,000 employees across several locations.

HOSPITAL IT: We'd like Inwerkplan for all new staff. One condition: login through Microsoft Entra ID, and leavers removed automatically.
TESSA: (thinking) It only supports magic links.

SCENE 2. Tessa Groen's first attempt. Inwerkplan, her Lovable and Supabase onboarding tool, gets a "Sign in with Microsoft" button.

HOSPITAL IT: This accepts any Microsoft account. It doesn't map users to our organisation, ignores our groups and does nothing when someone leaves.
TESSA: And some of your staff already made magic link accounts in the pilot.

CUT TO: LaunchStudio, 16 business days, €6,500.
• The hospital's two email domains verified through DNS records
• SAML SSO through Supabase Auth with the hospital's Entra ID
• First logins provisioned into the hospital's organisation, roles mapped from Entra ID groups for HR, managers and new employees
• Pilot accounts linked by verified email, progress preserved
• Magic links and passwords blocked for the hospital's domains, sessions limited to working-day durations
• SCIM provisioning through a dedicated service, deactivating users when they're disabled in Entra ID
• SSO events and provisioning in an audit log, plus a setup guide with screenshots for IT

SCENE 3. One test session later.
HOSPITAL IT: Approved.

EPILOGUE. Rolled out across all locations. Around 1,100 new employees onboarded in the first year. Leavers lose access within minutes. Two other healthcare organisations signed after hearing about the Entra ID integration.

TESSA: "I thought SSO meant a 'Sign in with Microsoft' button. For the hospital, it meant their IT department staying in control of every account, from the first day to the last."

Selling to enterprises that ask for SSO?

https://launchstudio.eu/en/blog/saml-sso-implementation-for-b2b-saas

#SSO #SAML #EntraID #HealthTech #B2BSaaS #LaunchStudio #Manifera
