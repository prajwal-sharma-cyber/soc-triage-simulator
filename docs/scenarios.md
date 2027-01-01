# Scenario pack

Ten fictional SOC alerts. Pick the best action for each; every option
carries points and a debrief explaining why. Max score 98 (impossible-travel best answer scores 8) — 78+ is
"SOC-ready", 49+ is "Getting there".

| # | Scenario | Teaches | MITRE |
|---|---|---|---|
| 1 | 4625 burst then 4624 success | Success after brute force = compromise | T1110.001 |
| 2 | User clicked phishing link | Reset + revoke sessions + mailbox rules | T1566 |
| 3 | Impossible travel | Check VPN egress before declaring compromise | T1078 |
| 4 | MFA push bombing | Approval during a burst = attack succeeded | T1621 |
| 5 | Hidden mailbox forwarding rule | Forwarding rules are persistence; kill the access too | T1114.003 |
| 6 | Ransomware note on file server | Isolate, preserve evidence, recover from backups | T1486 |

## How to access / play

- Web: open `index.html` in a browser (or the GitHub Pages site once enabled).
- Data: `data/scenarios.json`; scoring engine: `src/engine.py`.
- Tests: `python3 -m pytest tests/`

Defensive/educational only; all scenarios are fictional.
| 7 | Dormant account wakes up | Verify a human reason; MFA alone is not proof | T1078 |
| 8 | Shadow copies being deleted | Recovery inhibition precedes encryption; isolate now | T1490 |
| 9 | LSASS dump on a workstation | Isolate; every credential used there is exposed | T1003.001 |
| 10 | MFA method changed to SMS | Freeze, verify out-of-band, restore strong MFA | T1556.006 |
