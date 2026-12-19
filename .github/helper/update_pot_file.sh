#!/bin/bash
set -e
cd ~ || exit

echo "Setting Up Bench..."

pip install frappe-bench
bench init frappe-bench --frappe-branch "${BASE_BRANCH}" --skip-assets --skip-redis-config-generation --python "$(which python)"
cd ./frappe-bench || exit

echo "Get OpenLedger..."
bench get-app --skip-assets openledger "${GITHUB_WORKSPACE}"

echo "Generating POT file..."
bench generate-pot-file --app openledger

cd ./apps/openledger || exit

echo "Configuring git user..."
git config user.email "129563891+Slayknoxx@users.noreply.github.com"
git config user.name "OpenLedger Release Bot"

echo "Setting the correct git remote..."
# Here, the git remote is a local file path by default. Let's change it to the upstream repo.
git remote set-url upstream https://github.com/Slayknoxx/ERP.git

echo "Creating a new branch..."
isodate=$(date -u +"%Y-%m-%d")
branch_name="pot_${BASE_BRANCH}_${isodate}"
git checkout -b "${branch_name}"

echo "Commiting changes..."
git add openledger/locale/main.pot
git commit -m "chore: update POT file"

gh auth setup-git
git push -u upstream "${branch_name}"

echo "Creating a PR..."
gh pr create --fill --base "${BASE_BRANCH}" --head "${branch_name}" --reviewer ${PR_REVIEWER} -R Slayknoxx/ERP
