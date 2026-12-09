# Security Policy

## Supported versions

Security fixes target the latest supported release on the default branch. Pre-1.0 releases may
introduce breaking changes; pin versions when using this package in production.

## Reporting

Do not publish exploitable details in a public issue. Use GitHub's private vulnerability
reporting feature. Include affected versions, impact, reproduction conditions, and mitigations.

## Security boundaries

Python AllTools is **not a sandbox**. Loading plugins imports and executes installed Python code
in the current process with the current user's permissions. Only install plugins from trusted
sources.

The source inspector parses files with AST and does not execute inspected source. The HTTP client
applies a timeout and response-size cap, but is not an SSRF protection layer. SQLite helpers
support parameterized queries; callers must not interpolate untrusted values into SQL.

Do not commit .env files or secrets. Treat logs and execution output as potentially sensitive.
