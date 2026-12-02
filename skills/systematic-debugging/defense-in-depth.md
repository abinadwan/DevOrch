# Defense in depth

Validate data at external input, business logic and the actual sensitive operation. Apply independent relevant controls; avoid redundant checks that obscure ownership. For filesystem effects, resolve canonical paths, verify exact allowed root and component boundaries (not string prefixes), reject unsafe links and unknown ownership, and use safe atomic operations where supported. A path check alone does not eliminate races.

Use authenticated identity and per-operation authorization, not untrusted metadata. Fail closed when required observations are missing. Minimize diagnostic evidence; never log secrets, raw sessions or full sensitive payloads. Test representative bypasses and directly affected regressions using isolated synthetic fixtures. State remaining limitations rather than claiming a bug is impossible.
