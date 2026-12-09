BestelBeheer and the negative quantity, stage by stage.

STAGE ONE: The build
Wesley Verbeek, a former warehouse supervisor in Tilburg, built BestelBeheer with Bolt. It helps small wholesale distributors manage bulk order quantities and pricing calculations for their business customers. In his own testing, the quantity field always got reasonable, positive numbers.

STAGE TWO: The input
A business customer, apparently trying to correct an earlier order, typed what they meant as an adjustment: a negative quantity, straight into the order form.

STAGE THREE: The gap
The field only verified that the input was numeric. Nothing checked whether it was a sensible, positive order quantity. The negative value flowed into the order total calculation and silently produced an incorrect total.

STAGE FOUR: The confusion
When the customer's invoice looked wrong, it took Wesley several confused hours to trace it back to its source.

STAGE FIVE: The fix
LaunchStudio added business-rule-specific validation that rejects negative or otherwise nonsensical quantities at the point of entry, and reviewed validation across BestelBeheer's other input fields. Generic framework-level protection was never designed for this: a negative number is perfectly valid in the abstract, just not as an order quantity. Input validation review and business-rule hardening: 4 business days, €1,050.

"The field technically only needed to accept a number, and negative four is technically a number. Nothing checked whether it made sense for what the field was actually supposed to represent, and by the time the wrong total showed up on an invoice, tracing it back to one customer entering a value nobody had thought to specifically block was genuinely confusing." - Wesley Verbeek

Which of your input fields accepts values that make no sense for your business?

https://launchstudio.eu/en/blog/input-validation-first-line-defense-ai-tools-skip

#IndieHacker #LaunchStudio #Manifera #VibeCoding #AISecure
