Creating the practice repo and first commit

create a directory & move to the directory
mkdir ~/git-practice && cd ~/git-practice 

Use git init -b main to create a new repository whose initial branch is named main
git init -b main

echo "line 1" produces the string line 1.redirects that output into notes.txt. If notes.txt doesn’t exist, it’s created.If it does exist, its previous contents are overwritten.
echo "line 1" > notes.txt

stages notes.txt so it becomes part of your next commit. At this point the file is in Git’s index (the staging area), meaning Git is aware of the change but hasn’t permanently recorded it yet.
git add notes.txt

creates a new commit using everything currently staged in your Git index — in this case, notes.txt. After running it, Git records the file’s contents along with your message “first commit” in the repository’s history.
git commit -m "first commit"

To confirm the commit was created, You should see your new commit at the top of the list.
git log --oneline


Branches and a deliberate merge conflict

creates and switches to a new branch named feature-a. It’s the modern equivalent of git checkout -b feature-a, After running it, you’re now working on that new branch, with your previous commit as its starting point.
git switch -c feature-a

appends the text from feature-a to the end of notes.txt. Because you used >>, the existing content stays intact and the new line is added below it.
echo "from feature-a" >> notes.txt

creates a new commit on feature-a that includes all tracked files with modifications, including your updated notes.txt. The -a flag automatically stages changes to tracked files, so you didn’t need to run git add first.
git commit -am "feature-a change"

switches from feature branch to main branch
git switch main

adds the msg to file without removing old data
echo "from main" >> notes.txt

not these changes are added & commited at the same time, like stage & commit at a time.
git commit -am "main change"

we are in main now & merging the feature branch into main with all the commits in feature branch.
git merge feature-a

Git reports a conflict. Open notes.txt. You'll see <<<<<<<, ======= and >>>>>>> markers. Delete the markers and keep both lines, then finish:

git add notes.txt
git commit -m "resolve conflict"

if wants to abort the changes
git merge --abort

Rebase

created and switched to a new branch
git switch -c feature-b

write b1 in new file & stage that file & commit the changes
echo "b1" > b.txt && git add b.txt && git commit -m "b1"

switching from feature branch to main
git switch main

write update in text file & stage the file & commit in the branch
echo "update" > m.txt && git add m.txt && git commit -m "main update"

switch main branch to feature branch
git switch feature-b

if u make changes in main branch & make same changes in feature at a time, it will raise conflicts.
Rebasing feature‑b onto main is exactly the right move here and because i intentionally created divergent commits, this rebase will rewrite feature‑b so it includes main’s new commit before your feature‑b work.
What happens during this rebase
Git takes the commits that exist only on feature‑b.
Temporarily removes them.
Moves feature‑b forward so it starts at the tip of main (which now includes "main update").
Re‑applies your feature‑b commits on top of main. --rebase conflict
git rebase main

If you want to see exactly which commits were rewritten, run
git reflog

commit graph of all branches, with each branch’s history drawn as ASCII art
git log --oneline --graph --all

Stash, undo and tag

removes all old data & appends new data as mentioned
echo "work in progress" >> notes.txt

The line you appended (work in progress) is now stored in a temporary stash entry.
Your working tree is clean again, as if you never edited the file.
git stash

tells u if any changes are happened, Your working directory has no modified or staged files bc of stash cmd.
git status

Applies the most recent stash entry to your working directory.
Removes that stash entry from the stash stack.
git stash pop

stages & commits the changes we made using git stash
git commit -am "wip"

creates a new commit that undoes the changes introduced by your most recent commit (“wip”), while keeping the history intact
git revert HEAD

git revert keeps history and adds a new commit that undoes the last one.
git reset rewrites history and removes commits.

creates a lightweight tag named v0.1 pointing to the commit you’re currently on
What this tag means
It marks a specific point in your project’s history.
It’s not automatically pushed to the remote.
It doesn’t include metadata like a message or annotation (that would require -a)
git tag v0.1

displays the tag version
git tag


run at last 

moves your branch pointer back one commit while keeping all the changes from that commit staged.

What this does
The revert commit you just made is removed from the branch history.
Its changes are not lost — they are placed in the staging area.
Your previous commit (“wip”) is now the current HEAD.
git reset --soft HEAD~1

Running git status right now will show the state created by your last command. your branch pointer moved back one commit, but all the changes from the reverted commit are still staged.
git status

Any file ending in .log will now be ignored by Git
echo "*.log" > .gitignore

testing for ignore files
touch test.log

checks for changes
git status

git fetch - downloads updates from the remote without modifying our current working directory
git pull - performs a git fetch followed by an automatic merge (or rebase) into your current branch.


graph

$ git log --oneline --graph --all
* be0e09d (tag: v0.1) Revert "wip"
* c92ef1d (HEAD -> feature-b) wip
* 1111ca9 b1
* c85b54f (main) main update
*   9a55a90 resolve conflict
|\
| * d462c16 (feature-a) feature-a change
* | 35606a9 main change
|/
* 007515a first commit





-----------------------------------------------------------------------------------------

merge - merges two branches
rebase- during merge conflicts we use rebase to commit the main branch changes & later commit the feature changes & can work from there.
git revert we use for reverting a commit that already pused
git fetch downloads updates from the remote without modifying our current working directory
git pull performs a git fetch followed by an automatic merge (or rebase) into your current branch.
resolve a comflict - first check with git status for which files have not yet merged & now open the file & remove the conflict markers as it shows <, >, = now save the changes & move this to stage & commit & push the changes.

Your graph and your answers are mostly right. One answer needs correcting.

**Reading your graph**

- The diamond (`9a55a90 resolve conflict`, with `feature-a` and `main change` joining) is the merge. Both histories are kept.
- `feature-b` is a straight line sitting on top of `main update`. That is what rebase does.
- The `v0.1` tag landed on the revert commit, which is on `feature-b`, because that was your current branch when you tagged. Tags go on whatever commit you're on.

Paste this graph into `git/day04-git-practice.md` with those three notes.

**Your answers**

- **merge:** correct. Add that it creates a merge commit and keeps both histories, so you get the diamond you see above.
- **rebase:** this one is not right. Rebase isn't something you use *during* merge conflicts. It's an **alternative to merging**. It replays your branch's commits on top of another branch (here, `feature-b` on top of `main`), so the history becomes a straight line. Conflicts can happen in a rebase too. The rule for the interview: never rebase a branch others already pulled, because it rewrites history.
- **revert:** correct. Add that it creates a **new** commit that undoes the old one, so history is kept and it's safe on shared branches. `reset --hard` rewrites history and needs a force push.
- **fetch vs pull:** correct. More precisely, fetch updates your remote-tracking branches (like `origin/main`) and leaves your own branch and files untouched.
- **resolving a conflict:** correct. Add the finishing step, which depends on the situation: after `git add`, use `git commit` for a merge, or `git rebase --continue` for a rebase. Then run the tests before you push.

**Finish Day 4**

how cherry pick works
cherry-pick used when we need to similar changes commited in another branch into our required branch, we use it in these situations when we dont need to merge the whole branch instead we merge the specific commit.

git log --oneline -1 --> reflects last commit id
example: 0b008da (HEAD -> hotfix) hotfix: add fix

git switch main
git cherry-pick HASH
example: git cherry-pick 0b008da

graph after cherry-pick

 git log --oneline --graph --all
* b38fea7 (HEAD -> main) hotfix: add fix
| * 0b008da (hotfix) hotfix: add fix
|/
| * be0e09d (tag: v0.1) Revert "wip"
| * c92ef1d (feature-b) wip
| * 1111ca9 b1
|/
* c85b54f main update
*   9a55a90 resolve conflict
|\
| * d462c16 (feature-a) feature-a change
* | 35606a9 main change
|/
* 007515a first commit

--soft removes the commit but keeps your changes staged
echo "temp" >> notes.txt
git commit -am "temp"
git reset --soft HEAD~1


--hard removes the commit and discards the changes. Only use it on commits you haven't pushed, because it can lose work.
git commit -m "temp again"
git reset --hard HEAD~1
git status

When do you use cherry-pick? (apply one specific commit, for example a hotfix, to another branch)
Trunk-based vs GitFlow? 
trunk-based: short-lived branches merged to main often, with feature flags. 
GitFlow: long-lived develop and release branches, heavier but suits scheduled releases