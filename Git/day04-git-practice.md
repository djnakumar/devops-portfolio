Creating the practice repo and first commit

mkdir ~/git-practice && cd ~/git-practice 
git init -b main
echo "line 1" > notes.txt
git add notes.txt
git commit -m "first commit"
git log --oneline


Branches and a deliberate merge conflict

git switch -c feature-a
echo "from feature-a" >> notes.txt
git commit -am "feature-a change"
git switch main
echo "from main" >> notes.txt
git commit -am "main change"
git merge feature-a

Git reports a conflict. Open notes.txt. You'll see <<<<<<<, ======= and >>>>>>> markers. Delete the markers and keep both lines, then finish:

git add notes.txt
git commit -m "resolve conflict"

Rebase

git switch -c feature-b
echo "b1" > b.txt && git add b.txt && git commit -m "b1"
git switch main
echo "update" > m.txt && git add m.txt && git commit -m "main update"
git switch feature-b
git rebase main
git log --oneline --graph --all

Stash, undo and tag

echo "work in progress" >> notes.txt
git stash
git status
git stash pop
git commit -am "wip"
git revert HEAD
git tag v0.1
git tag


run at last 

git reset --soft HEAD~1
git status

echo "*.log" > .gitignore
touch test.log
git status