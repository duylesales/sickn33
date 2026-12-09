Does your app offer "view-only" sharing? Tick what's true:

☐ Users can share documents as view-only or editable
☐ View-only mostly means the edit buttons are hidden
☐ The update endpoint doesn't check the share permission for that user
☐ You've never tried saving changes as a view-only user
☐ You'd assume an unexpected edit was user error

How many did you tick? Luuk Timmermans could have ticked all five.

Luuk, a former HR career transition consultant in Harderwijk, built LoopbaanPad with Lovable: an AI-assisted career coaching platform where coaches share planning documents with clients, either view-only or editable. A coach noticed that a client's supposedly view-only career plan had been modified. The client insisted they'd only clicked around, without realising edits were even possible.

LaunchStudio's review confirmed the document-update endpoint accepted and saved edits regardless of the sharing permission recorded for that user. "View-only" existed only in which buttons the interface showed.

What was fixed, in 6 business days for €2,000:
✔ Server-side permission verification on every document-update request
✔ A view-only share genuinely can't modify content, however the request is made
✔ No change to how coaches configure sharing permissions

"The client wasn't even trying to do anything wrong, near as we can tell - some UI action just happened to trigger a save that should never have been allowed to go through in the first place. It really could have been a much less innocent situation." - Luuk Timmermans

Does your server enforce "view-only", or just your buttons?

https://launchstudio.eu/en/blog/ai-software-programming-gets-you-80-percent-whats-the-other-20

#AINativeFounder #LaunchStudio #Manifera #AISecure #VibeCoding
