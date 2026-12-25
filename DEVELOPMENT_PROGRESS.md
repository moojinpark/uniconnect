# Development progress

## 25 December 2026
Decision: no UniConnect repository was visible on GitHub, so this is a fresh Django build.
Built: custom user, universities, roles, verification rule with reviewer record, admin, first migration.
Tests: 3 passed (own-university approval, refusal of others, duplicate matric number).
Open: sign-up and login pages, rejection action, decision history, ID upload, PostgreSQL, deployment.
Blocked: GitHub integration cannot create repositories (403). PROJECT_PLAN.md wrongly says GitHub is unavailable.
Next: registration and login.

## Sign-up and login
Built: sign-up (pending student only), login, logout, status page, password rules, clickjacking protection.
Files: accounts/forms.py, views.py, templates, test_web.py; config/urls.py, settings.py.
Tests: 7 in total.
Open before launch: login rate limiting, email verification (sign-up currently reveals taken emails), PostgreSQL, deployment.
Blocked: moojinpark/uniconnect returns 404 to the GitHub integration.
Next: ID upload and the admin review queue.

## Old repository audit and review queue
Audit of moojinpark/uniconnect (main): register/login API and Prisma schema only; API fails at startup (PrismaClient has no options); web app missing (empty gitlink); node_modules committed; a database password in docker-compose.yml. Decision: Django.
Built: /review/ queue, limited to the admin's own university. Tests: 9 in total.
Open: ID upload (needs private file storage).
Next: push to GitHub once repository visibility is settled.

## Campus feed
Built: text posts for verified members, scoped to their university. Tests: 11 in total.
Open: comments, likes, reporting.
Blocked: GitHub write access refused (403).

## Login limit, PostgreSQL, Codespaces
Built: lockout after 5 failed logins, DATABASE_URL support, dev.sh. Tests: 12, on SQLite and PostgreSQL 16.
Open: email verification, client IP handling behind a production proxy, Supabase connection, hosting.
