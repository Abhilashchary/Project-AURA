# Permanent repository setup
The available GitHub connector cannot create a new repository. No unrelated repository was modified. A portable Git bundle and ZIP are supplied. To host privately, install Git/GitHub CLI if absent and authenticate on your own machine (do not share tokens). Clone the bundle, then create an empty private repository:

```sh
git clone Project-AURA.bundle Project-AURA
cd Project-AURA
gh auth login
gh repo create Project-AURA --private --source=. --remote=github --push
```

Alternatively create an empty private repo at https://github.com/new and push to its URL using a new remote named github. Do not initialize it with a README. Verify privacy and the commit SHA on GitHub. Do not enable public Pages until release approval. https://cli.github.com/manual/gh_repo_create
