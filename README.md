# Security audit: celery/celery

Date: 2026-12-25 | Auditor: [mutsuumii](https://github.com/mutsuumii)

## Summary

Found 7 issue(s): 5 critical, 2 high.

## Findings

### 1. [CRITICAL] Code injection via eval/exec

**CWE-95** | `celery/apps/multi.py` line 229

User input passed to eval() or exec(). Attacker executes arbitrary Python on the server.

```
def _waitexec(self, argv, path=sys.executable, env=None,
```

**Fix:** Use ast.literal_eval() for parsing Python literals. Never eval user input.
---

### 2. [CRITICAL] Insecure deserialization

**CWE-502** | `t/unit/utils/test_collections.py` line 356

Deserializing untrusted data with pickle or yaml.load. Attacker executes arbitrary code.

```
assert pickle.loads(pickle.dumps(s)) == s
```

**Fix:** Use json for data, yaml.safe_load() for YAML. Never unpickle untrusted input.
---

### 3. [CRITICAL] Insecure deserialization

**CWE-502** | `t/unit/utils/test_collections.py` line 376

Deserializing untrusted data with pickle or yaml.load. Attacker executes arbitrary code.

```
assert s == pickle.loads(pickle.dumps(s))
```

**Fix:** Use json for data, yaml.safe_load() for YAML. Never unpickle untrusted input.
---

### 4. [CRITICAL] Insecure deserialization

**CWE-502** | `t/unit/utils/test_collections.py` line 384

Deserializing untrusted data with pickle or yaml.load. Attacker executes arbitrary code.

```
assert pickle.loads(pickle.dumps(s)) == s
```

**Fix:** Use json for data, yaml.safe_load() for YAML. Never unpickle untrusted input.
---

### 5. [CRITICAL] Insecure deserialization

**CWE-502** | `t/unit/tasks/test_tasks.py` line 1190

Deserializing untrusted data with pickle or yaml.load. Attacker executes arbitrary code.

```
assert pickle.loads(pickle.dumps(xxx)) is xxx.app.tasks[xxx.name]
```

**Fix:** Use json for data, yaml.safe_load() for YAML. Never unpickle untrusted input.
---

### 6. [HIGH] Hardcoded credentials

**CWE-798** | `celery/app/builtins.py` line 137

Credentials hardcoded in source. Anyone with repo access can extract them.

```
claim_status, claim_token = 'claimed', None
```

**Fix:** Use os.environ.get('SECRET') or a secrets manager. Never commit credentials.
---

### 7. [HIGH] Hardcoded credentials

**CWE-798** | `t/unit/worker/test_control.py` line 424

Credentials hardcoded in source. Anyone with repo access can extract them.

```
self.mytask.injected_secret = 'TOPSECRET'
```

**Fix:** Use os.environ.get('SECRET') or a secrets manager. Never commit credentials.
---
