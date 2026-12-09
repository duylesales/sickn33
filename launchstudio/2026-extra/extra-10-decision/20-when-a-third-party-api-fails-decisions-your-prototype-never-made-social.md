Myths about third-party APIs in your product.

Anouk Dekker runs Shelfmark, a SaaS inventory and reordering tool for independent bookshops, originally built in Lovable and now serving several hundred paying shops. The dashboard included a "customers also ordered" widget powered by a third-party AI API, called synchronously while loading the main inventory view, with no timeout and no fallback.

MYTH: If a nice-to-have feature fails, only that feature breaks.
FACT: During a partial provider outage of roughly ninety minutes, the recommendation call timed out after the platform's default multi-minute limit instead of failing fast. The dashboard waited on it before rendering anything, so it became unusable for every shop, even though inventory and reordering had nothing wrong with them.

MYTH: You'll know about a provider outage when customers tell you.
FACT: The incident was visible on the provider's own status page the whole time. The team now has that feed routed into their incident Slack channel.

MYTH: Resilience means a big rebuild.
FACT: The recommendation call now loads asynchronously after the core dashboard renders, with a 2-second timeout and a circuit breaker that stops trying for five minutes after three consecutive failures. It's explicitly classed as enhancing, with an empty section shown if it fails. Launch & Grow engagement, dependency resilience review: delivered in 6 business days.

MYTH: The next outage will hurt just as much.
FACT: A comparable incident four weeks later was invisible to customers: the dashboard loaded normally, minus a blank recommendation section. The team got a proactive alert twelve minutes before their first and only related support message.

"We lost ninety minutes of a fully working core product because of a feature that's genuinely nice to have but has never once been the reason someone pays us. That's the moment I understood 'essential' and 'enhancing' weren't a nice-to-have distinction, they were the whole fix." - Anouk Dekker

Which of your API calls could take your whole product down with them?

https://launchstudio.eu/en/blog/when-a-third-party-api-fails-decisions-your-prototype-never-made

#IndieHacker #SaaS #ProductionReady #ScaleUp #LaunchStudio #Manifera
