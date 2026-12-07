#Why Git pauses: Every commit permanently records an author (name and email) alongside the snapshot and message. On a fresh install Git has no identity saved, so it won't guess one. It stops with an "Author identity unknown / Please tell me who you are" message and aborts the commit. Nothing is lost: routeHelper.py stays staged.

#Set it once for the whole computer with the --global flag, which saves to the user-level config file (~/.gitconfig):

#bash
#git config --global user.name "Your Name"
#git config --global user.email "you@example.com"

#You can check what's saved with git config --global --list. After that, the commit works and no repository on that laptop will ask again:

#bash
#git commit -m "Add routeHelper"

#(To use a different identity in one repo only, run the same commands inside it without --global.)

#See the saved commits:

#bash
#Use git log --oneline for a compact one-line-per-commit view.