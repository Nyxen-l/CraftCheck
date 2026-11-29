# CraftCheck

CraftCheck is a small, read-only command-line auditor for Minecraft server configuration. It checks `server.properties` for duplicate or malformed entries, risky `online-mode=false` settings, invalid ports, unusual view/simulation distances, and an unaccepted EULA file.

## Requirements
- Python 3.10+
- No third-party dependencies

## Run
From the project directory:

```bash
python -m craftcheck /path/to/minecraft-server
```

Or run against the current directory:

```bash
python -m craftcheck
```

The command exits with status `1` when an error-level finding is present and `0` otherwise. Findings are advisory; a clean report is not a guarantee that a server is secure or correctly configured.

## Scope and safety
CraftCheck only reads files. It does not edit configuration, start/stop servers, install plugins, or connect to a server. Version-specific Paper, Spigot, Purpur, proxy, and plugin settings are not comprehensively audited yet. Always review findings in the context of your server version and setup. In particular, `online-mode=false` may be appropriate behind a correctly configured trusted proxy, but should not be exposed as an unauthenticated public setup.

## Tests
```bash
python -m unittest discover -s tests -v
```

## Project inspiration
The project was selected after reviewing current developer-tool and open-source activity, including [GitHub Trending](https://github.com/trending), [Trend Radar](https://trend.ondo.sh/github/en.html), and [RepoCharts](https://www.repocharts.com/). CraftCheck is an original, focused tool for Minecraft server administrators, not a clone of those projects.

## Attribution
This project was developed with AI assistance; design decisions, generated code, and test results should be reviewed by maintainers before production use.

## License
MIT. See [LICENSE](LICENSE).