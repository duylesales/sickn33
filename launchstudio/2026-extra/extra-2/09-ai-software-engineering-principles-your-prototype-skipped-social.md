MakerLink and the negative quantity, by the numbers.

One marketplace
Niels Kramer, a former print-shop manager in Nijmegen, built MakerLink with v0: an AI-assisted freelance marketplace connecting small manufacturers with custom-order clients. Order totals come from a quantity field and a per-unit price.

One curious client
Testing edge cases, they submitted a negative quantity on a custom order.

One wrong total
The calculated total credited the account instead of charging it.

Zero positivity checks
LaunchStudio's review confirmed the order endpoint treated quantity as a required field, but never checked that it was a positive number. Not on the form. Not on the server.

Every order endpoint
Now has consistent server-side validation, rejecting negative, zero or unreasonable quantity and price values, whichever entry point submits them.

7 business days, €2,000
Input validation audit across order and pricing endpoints.

"A client found this by accident while testing something unrelated and mentioned it almost as a joke. It genuinely could have gone unnoticed a lot longer than it did." - Niels Kramer

What does your checkout do with a negative number?

https://launchstudio.eu/en/blog/ai-software-engineering-principles-your-prototype-skipped

#IndieHacker #LaunchStudio #Manifera #AISecure #SoftwareEngineering
