##The state before commit, using the sequence he followed:

#In the staging index (safe in Git): receiptCalc.py exactly as it was at the moment he ran git add. Git stored that snapshot then, so it is intact.

####git status would show receiptCalc.py twice: once under "Changes to be committed" (the staged version) and once under "Changes not staged for commit" (the later edit), with scratchNotes.txt under "Untracked files".

#When he runs git commit: Git commits only what is in the staging index. So the commit contains receiptCalc.py as of the first git add, without his second edit and without scratchNotes.txt. Afterward:

#The second edit is still in his file, now showing as modified and unstaged.
#scratchNotes.txt is still untracked.

#To include the second edit, he'd run git add receiptCalc.py again before committing. If the scratch file shouldn't be tracked, he can leave it alone or list it in .gitignore.