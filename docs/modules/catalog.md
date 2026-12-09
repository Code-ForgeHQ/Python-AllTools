# Module catalog

This catalog describes implemented functionality in release 0.1.0. Roadmap ideas are not
described as shipped features.

| Package | Implemented capability | Main public API |
|---|---|---|
| core | Config, events, logging, registry, engine, plugins | ToolRegistry, ExecutionEngine |
| development | Static AST inspection | inspect_source, inspect_file |
| automation | Atomic text writes and recursive file iteration | atomic_write_text, iter_files |
| artificial_intelligence | Validated named prompt placeholders | PromptTemplate |
| machine_learning | Binary classification evaluation | classification_metrics |
| data_science | Streaming CSV and numeric column profile | profile_csv |
| databases | SQLite query helpers and nested transactions | SQLiteDatabase |
| web_development | HTML escaping and document builder | escape_text, HTMLDocument |
| api_tools | Timeout- and size-bounded HTTP client | request |
| networking | URL parsing and DNS resolution | inspect_url, resolve_host |
| cybersecurity | File digest and HMAC integrity helpers | sha256_file, verify_hmac_sha256 |
| system_tools | Non-secret runtime metadata | environment_info |
| mathematics | Descriptive statistics | describe, variance |
| visualization | Renderer-neutral chart specs | bar_chart, line_chart |
| testing | Pytest subprocess runner | run_pytest |
| performance | Synchronous callable benchmark | benchmark |
| integrations | Integration entry-point discovery | discover_integrations |
| runtime | Runtime lifecycle | RuntimeSession |
| cli | List, inspect, hash, and CSV summary commands | python-alltools |
| sdk / api | Programmatic application interfaces | Client, Platform |

## Expansion rule

A domain grows when a specific use case has a defined API, validated inputs, meaningful error
behavior, tests, and documentation. A package directory alone does not count as a capability.
