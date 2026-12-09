A letter to the founder proud of a clean, minimal design

Dear founder,

Try tabbing through your own signup flow, without the mouse.

Esmee van Dijk built Taallink, a language-exchange matching platform for adult learners, with v0 for the interface and Supabase for the backend. She was proud of how clean it looked: soft gray text, minimal borders, custom-styled dropdowns for language and level.

Then a university partner, considering Taallink for its international student services, asked whether the platform met EN 301 549. Public-sector-adjacent partnerships in several EU member states carry accessibility obligations that flow down to vendors.

The LaunchStudio accessibility review found:
- the soft gray text failed contrast requirements across nearly every page,
- the custom language dropdown couldn't be operated by keyboard at all; a mouse click was the only way to open or select from it,
- none of the focus states had survived the CSS reset applied during initial styling.

None of this showed up in a normal sighted, mouse-driven demo. That's exactly why it went unnoticed through months of development and user testing.

The engineers fixed contrast ratios, rebuilt the dropdown with native keyboard support and proper ARIA attributes, and restored visible focus states across the app in under a week. Esmee passed the university partner's accessibility review on the next submission.

"I'd tested Taallink with real users for months and nobody caught this, because everyone who tested it used a mouse. The first time I tabbed through my own signup flow, I couldn't even find where I was." - Esmee van Dijk

Put the mouse away for five minutes,
The LaunchStudio team

P.S. Can every dropdown in your app be opened with the keyboard alone?

https://launchstudio.eu/en/blog/accessibility-what-eu-founders-need-at-launch

#AINativeFounder #Accessibility #LaunchStudio #Manifera #WCAG #EUStartups
