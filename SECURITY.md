# Security Policy

This repository is an educational, local-first demonstration and is not hardened for direct internet exposure.

- Never commit `.env` files, cloud credentials, tokens, private keys, database dumps, or personal data.
- The default `test` AWS values are LocalStack-only placeholders and are not real credentials.
- Change all database credentials and introduce secret management before deploying outside an isolated development environment.
- Add authentication, authorization, upload validation, TLS, rate limiting, and a production database migration strategy before public use.

If you discover a vulnerability, report it privately to the repository owner instead of opening a public issue with exploit details.
