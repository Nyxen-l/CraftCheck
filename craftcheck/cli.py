"""Command-line interface for CraftCheck."""
import argparse
from .audit import audit_server


def main() -> int:
    parser = argparse.ArgumentParser(description="Read-only Minecraft server.properties auditor")
    parser.add_argument("server_dir", nargs="?", default=".", help="Minecraft server directory (default: current directory)")
    args = parser.parse_args()
    findings = audit_server(args.server_dir)
    for item in findings:
        print(f"[{item.level}] {item.code}: {item.message}")
    if not findings:
        print("[OK] No issues found by the checks included in CraftCheck.")
    return 1 if any(item.level == "ERROR" for item in findings) else 0
