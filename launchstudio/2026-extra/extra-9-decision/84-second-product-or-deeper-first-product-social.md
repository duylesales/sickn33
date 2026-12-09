Femke van Dijk was about to announce a second product at a webinar. The architecture review was almost an afterthought.

Femke had strong traction with Boekhoudmaatje, a bookkeeping tool for Dutch freelancers. A companion invoicing product felt like the natural next step, a fast extension of what already existed. She planned to announce it to her existing customers at an upcoming webinar.

Almost in passing, she asked for a pre-announcement architecture review.

It found that Boekhoudmaatje's authentication and billing were tightly coupled to a single-product Stripe integration. There was no concept of a customer holding access to more than one product.

Building the invoicing tool as planned meant one of two things. A fragile workaround. Or, more honestly, six weeks of infrastructure work Femke hadn't budgeted or scheduled before her announced date.

She postponed the public announcement by five weeks.

She used that window to refactor the shared billing and auth layer into a reusable structure, then launched the invoicing product on top of it.

The delay felt bad at the time. Then came product three, eight months later. On the same foundation, it took under two weeks to build.

"I almost announced a launch date to my own customers based on a plan that would have blown up the moment we actually started building. The five-week delay felt bad at the time. It's the reason product three was fast." - Femke van Dijk

Could your billing handle a customer who owns two of your products?

https://launchstudio.eu/en/blog/second-product-or-deeper-first-product

#SaaS #ProductStrategy #ScaleUp #StartupGrowth #LaunchStudio #Manifera
