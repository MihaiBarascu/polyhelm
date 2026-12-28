# 2026-12-28 Check a preview button after filling the form
- Task was to shorten a preview beside a form on small screens.
- Setup used two visual reviewers and a browser audit. Type a long business name into the form, wait for the suggested web address, then audit the preview button with axe at 390 and 1440 pixels in each theme.
- The baseline was a button with a fixed accessible label after the visible title and suggested address had moved inside it.
- Evidence from one comparison showed a mismatch between the visible and accessible names in all four cases. Letting the button take its name from the text inside it removed the mismatch in all four. An automated test checks the typed name, suggested address and enlarge action together.
- Source is a private browser audit log.
- The four cases exercise one component. They do not establish how often this happens in other products.
- Status is a hypothesis.
