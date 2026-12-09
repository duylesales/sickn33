CASE FILE: What "almost done" actually meant

SUBJECT: BijnaKlaar ("almost done" in Dutch, a name picked half-jokingly), an appointment and intake management tool for small allied-health practices, built with Lovable by Marthe IJsselstijn, a physiotherapy clinic manager turned founder in Hellevoetsluis.

CONTEXT: Marthe had tested every flow dozens of times: booking, rescheduling, intake forms, patient records. All worked as designed. For two weeks she had been telling people it was "basically ready".

TRIGGER: During a demo, a colleague at another practice asked: could one practice's staff account, if guessed or leaked, ever see another practice's patient records?

EVIDENCE:
- Marthe didn't know.
- She had never tested it. Every test session used her own practice's data, from her own account, exactly as the interface intended.
- Her "basically ready" estimate had only ever covered the features she could see, never the layer underneath.

FINDINGS (LaunchStudio audit, before the question came up with an actual prospective client): Authorisation checks existed only in the frontend routing, not in the API. A request crafted with a different practice's ID would return that practice's patient data.

REMEDY (Launch Ready Package, multi-tenant authorisation hardening, live in 8 business days, €1,600): Proper multi-tenant authorisation implemented at the API layer.

VERDICT: Gap closed before BijnaKlaar's next practice demo. Marthe can now answer the exact question that exposed the risk with a specific, verified answer.

STATEMENT: "I thought 'almost done' meant a few weeks of polish. It actually meant the entire security layer hadn't started yet - I just couldn't see that from inside my own testing." - Marthe IJsselstijn

Does your "almost done" include the layer you can't see?

https://launchstudio.eu/en/blog/why-almost-done-prototypes-riskiest

#AINativeFounder #StartupRisk #LaunchStudio #Manifera #ProductionReady #SaaS
