# SAST Demo Application (v2 - Expanded Secrets & Credentials)

A compact Python/Flask codebase for evaluating Static Application Security Testing (SAST) and Secret Detection tools.

## Vulnerability Categories Included
1. **Hardcoded Secrets & Credentials:** Cloud keys (AWS/Azure), committed `.env` tokens (GitHub PAT, Slack Webhook, Postgres URI), hardcoded admin fallback credentials, and static Bearer tokens.
2. **Injection:** Unsanitized user input flows into SQL queries, OS shell commands, and server-side HTML templates.
3. **Weak Cryptography & Unsafe Deserialization:** Legacy MD5 password hashing, arbitrary YAML loading, and unvalidated file path resolution.
