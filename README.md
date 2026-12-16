# bxqf-var-dashboard

## Left to decide:
- Repo structure
- which datasets we will use

## TO DO: 
- Add project contributors as "collaborator" with writing permissions
- Create a folder dedicted to the math part of the project (Models, Assumptions, etc.)
- Write instructions on how to clone repo and how to push
- General instructions: any change is notified in the telegram GC

--- 

## How to clone (AI Generated):
### Do this **once**
- git clone git@github.com:LouisMoncla/bxqf-var-dashboard.git
- cd bxqf-var-dashboard

## How we work
**One task = one branch = one pull request (PR). Never commit to `main`.**

1. Start from an up-to-date main: `git switch main`, then `git pull`
2. Create your branch: `git switch -c feature/<short-name>`
3. Work in small commits:
   - `git status` to see what changed
   - `git add <files>` to choose what goes in the commit
   - `git commit -m "what you did"`
4. Push it: `git push -u origin feature/<short-name>` (later pushes: just `git push`)
5. Open a PR on GitHub, post it in the Telegram GC, get a teammate to review
6. Once it's merged, go back to step 1