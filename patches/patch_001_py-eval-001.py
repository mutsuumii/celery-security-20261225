# Code injection via eval/exec
# CWE-95 | Severity: CRITICAL
# File: celery/apps/multi.py line 229

**Risk:** User input passed to eval() or exec(). Attacker executes arbitrary Python on the server.

**Fix:** Use ast.literal_eval() for parsing Python literals. Never eval user input.
