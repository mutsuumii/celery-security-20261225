# Insecure deserialization
# CWE-502 | Severity: CRITICAL
# File: t/unit/utils/test_collections.py line 376

**Risk:** Deserializing untrusted data with pickle or yaml.load. Attacker executes arbitrary code.

**Fix:** Use json for data, yaml.safe_load() for YAML. Never unpickle untrusted input.
