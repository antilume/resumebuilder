# Security & Privacy

## Local-First
GitMind is designed to run entirely on your local machine. No data is sent to external servers unless explicitly configured (e.g., via a cloud LLM provider).

## Encryption
All local databases (SQLite) can be encrypted using system-level tools.

## Data Governance
- **Right to Erasure**: `gitmind delete --all` (to be fully implemented in CLI).
- **Portability**: All data is stored in standard formats (JSON, SQLite).
