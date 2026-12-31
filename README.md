# awesome-blood-lang — Curated Blood programming language libraries and developer resources

**Curated Blood programming language libraries and developer resources.** Independent community project maintained by [@CodesbyFebin](https://github.com/CodesbyFebin). Part of the [Blood Programming Language organization](https://github.com/blood-programming-language), not an official upstream project.

Status: experimental community project; Blood compiler 0.0.28. This v0.2.1 change is a review candidate until merged and CI passes.

## Verify

```sh
python3 validate.py
```



## When to use

| Question | Answer |
|---|---|
| What does this project do? | Curated Blood programming language libraries and developer resources. |
| Where is the implementation? | [validate.py](validate.py). |
| Is this production-ready? | No. Curated links, not an official package registry. Local schema checks do not verify external URLs. |

## Reference

- [Extended usage guide](GUIDE.md)
- [Agent instructions](skills/awesome-blood-lang/SKILL.md)
- [Machine-readable index](llms.txt)
- [Security policy](SECURITY.md)
- [Upstream Blood](https://github.com/anomalyco/blood)
- [Support the maintainer](https://github.com/sponsors/CodesbyFebin)

MIT license; upstream vendored components keep their original notices.

## Related projects

- [Blood Programming Language community](https://github.com/blood-programming-language)
- [Documentation](https://blood-programming-language.github.io/libraries-awesome-blood-lang.html)
- [blood-mcp](https://github.com/blood-programming-language/blood-mcp)
- [blood-sandbox](https://github.com/blood-programming-language/blood-sandbox)

## Blood toolchain

Manifest: [package.blood](package.blood). Check with Blood 0.0.28: `blood check && blood test && blood lint`. The pinned shared CI also checks the build.
[example.blood](example.blood) is a small Blood-domain example, not a native rewrite of the host-language tool.

## Curated resources

Repository links checked in the audit on 31 December 2026. Community projects are independent, experimental references.

- [Upstream Blood](https://github.com/anomalyco/blood) — compiler.
- [Blood 0.0.28](https://github.com/anomalyco/blood/releases/tag/v0.0.28) — release.
- [Upstream MCP](https://github.com/anomalyco/blood/tree/v0.0.28/pkg/mcp) — library.
- [Upstream PostgreSQL](https://github.com/anomalyco/blood/tree/v0.0.28/pkg/pg) — library.
- [Upstream Redis](https://github.com/anomalyco/blood/tree/v0.0.28/pkg/redis) — library.
- [Blood Anything](https://github.com/agnogad/blood-anything) — migration.
- [Build on Blood](https://github.com/build-on-blood) — community.
- [Build on Blood playground](https://github.com/build-on-blood/blood-playground) — playground.
- [blood-mcp](https://github.com/blood-programming-language/blood-mcp) — community-project.
- [blood-sandbox](https://github.com/blood-programming-language/blood-sandbox) — community-project.
- [blood-harness](https://github.com/blood-programming-language/blood-harness) — community-project.
- [blood-python](https://github.com/blood-programming-language/blood-python) — community-project.
- [blood-replay](https://github.com/blood-programming-language/blood-replay) — community-project.
- [blood-schema](https://github.com/blood-programming-language/blood-schema) — community-project.
- [blood-verify-ci](https://github.com/blood-programming-language/blood-verify-ci) — community-project.
- [blood-pg](https://github.com/blood-programming-language/blood-pg) — community-project.
- [blood-redis](https://github.com/blood-programming-language/blood-redis) — community-project.
- [blood-wasm-edge](https://github.com/blood-programming-language/blood-wasm-edge) — community-project.
- [blood-benchmarks](https://github.com/blood-programming-language/blood-benchmarks) — community-project.
- [blood-vscode](https://github.com/blood-programming-language/blood-vscode) — community-project.
- [blood-migrate](https://github.com/blood-programming-language/blood-migrate) — community-project.
- [blood-playground](https://github.com/blood-programming-language/blood-playground) — community-project.
- [setup-blood](https://github.com/blood-programming-language/setup-blood) — community-project.
- [blood-programming-language.github.io](https://github.com/blood-programming-language/blood-programming-language.github.io) — community-project.

### More upstream and third-party resources

- [Blood Watch](https://github.com/anomalyco/blood-watch) — ecosystem tracker.
- [Blood Watch documentation](https://github.com/anomalyco/blood-watch/blob/main/README.md) — tracker documentation.
- [Upstream agent instructions](https://github.com/anomalyco/blood/blob/dev/AGENTS.md) — development guide.
- [Blood for VS Code (LegacyCodeHQ)](https://open-vsx.org/extension/legacycodehq/blood) — third-party editor extension.

A Linguist language-detection PR was not confirmed, so it is not listed.
