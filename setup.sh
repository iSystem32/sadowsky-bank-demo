#!/bin/bash
 # Sadowsky Bank Demo – Automatic Setup
 # Usage: bash setup.sh
 # Does not create actual .env, just structure with PLACEHOLDER
 # Hoffman remains as placeholder, without permission to transfer

 set -e

 echo "Creating Sadowsky Bank Demo structure..."

 # Folders
 mkdir -p docs
 mkdir -p frontend
 mkdir -p .github
 mkdir -p tests

 # Root files - if they already exist, don't delete them
 touch README.md
 touch requirements.txt
 touch .env.example
 touch .gitignore
 touch app.py

 # Docs
 touch docs/NOTICE_PRIVACIDAD_DEMO.md
 touch docs/POLITICA_COOKIES_DEMO.md
 touch docs/MANEJO_DATOS_ACCOUNTS_DEMO.md

 #Frontend
 touch frontend/index.html
 touch  frontend/dashboard.html
touch frontend/style.css

# GitHub - issue template, no direct connection to Chromium
touch .github/ISSUE_TEMPLATE.md

# Tests
touch tests/test_demo_accounts.py

echo ""
echo "Done. Structure created:"
find docs frontend .github tests -type f | sort
ls -1 *.md *.txt *.example *.py .gitignore 2>/dev/null | sort
echo ""
echo "Next step: copy the contents of each file from the README."

echo "Remember: DO NOT create a real .env file with tokens. Only use .env.example"

