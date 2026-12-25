# Insecure deserialization
# CWE-502 | Severity: CRITICAL
# File: t/unit/tasks/test_tasks.py line 1190

**Risk:** Deserializing untrusted data with pickle or yaml.load. Attacker executes arbitrary code.

**Fix:** Use json for data, yaml.safe_load() for YAML. Never unpickle untrusted input.
