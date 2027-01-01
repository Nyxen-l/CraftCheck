"""Read-only checks for a Minecraft server's server.properties file."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Finding:
    level: str
    code: str
    message: str


def audit_server(server_dir: str | Path) -> list[Finding]:
    root = Path(server_dir)
    props = root / "server.properties"
    findings: list[Finding] = []
    if not props.is_file():
        return [Finding("ERROR", "properties.missing", "server.properties was not found.")]

    values: dict[str, str] = {}
    seen: set[str] = set()
    for number, raw in enumerate(props.read_text(encoding="utf-8-sig").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith(("#", "!")):
            continue
        if "=" not in line:
            findings.append(Finding("WARNING", "properties.malformed", f"Line {number} has no '=' separator."))
            continue
        key, value = (part.strip() for part in line.split("=", 1))
        if not key:
            findings.append(Finding("WARNING", "properties.empty_key", f"Line {number} has an empty key."))
            continue
        if key in seen:
            findings.append(Finding("WARNING", "properties.duplicate", f"'{key}' appears more than once (line {number})."))
        seen.add(key)
        values[key] = value

    if values.get("online-mode", "true").lower() == "false":
        findings.append(Finding("WARNING", "server.offline_mode", "online-mode=false: verify this is intentional and protected by a trusted proxy/authentication setup."))

    try:
        port = int(values.get("server-port", "25565"))
        if not 1 <= port <= 65535:
            raise ValueError
    except ValueError:
        findings.append(Finding("ERROR", "server.invalid_port", "server-port must be an integer from 1 to 65535."))

    for key in ("view-distance", "simulation-distance"):
        if key in values:
            try:
                distance = int(values[key])
                if not 2 <= distance <= 32:
                    findings.append(Finding("WARNING", f"server.{key}.range", f"{key}={distance} is outside the commonly used 2–32 range; verify your server version's limits."))
            except ValueError:
                findings.append(Finding("ERROR", f"server.{key}.invalid", f"{key} must be an integer."))

    eula = root / "eula.txt"
    if eula.is_file():
        accepted = any(
            line.strip()
            and not line.lstrip().startswith(("#", "!"))
            and "=" in line
            and line.split("=", 1)[0].strip().lower() == "eula"
            and line.split("=", 1)[1].strip().lower() == "true"
            for line in eula.read_text(encoding="utf-8-sig").splitlines()
        )
        if not accepted:
            findings.append(Finding("INFO", "eula.not_accepted", "eula.txt does not contain an active eula=true setting."))
    return findings
