# Changelog

## 2027-01-01
- Parse active EULA settings by exact key/value instead of substring matching. Commented-out values and similarly named keys no longer produce a false acceptance result; added regression tests.

## 0.1.0
- Initial read-only audit of `server.properties` and `eula.txt`.
- Added CLI output and unit tests for core checks.
