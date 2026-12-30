# 🛡️ SOC Triage Simulator

Interactive game: you're the SOC analyst. Triage 8 alerts (brute-force success, phishing click, impossible travel, MFA fatigue, hidden mailbox forwarding rule, dormant-account reactivation, shadow-copy deletion, ransomware note), choose actions, get scored with a debrief.

## How to access this project

- **Play in the browser:** open `index.html` locally, or the GitHub Pages site for this repo once Pages is enabled (Settings > Pages > Deploy from a branch > `main` / root).
- **Clone and run:**

  ```bash
  git clone https://github.com/prajwal-sharma-cyber/soc-triage-simulator.git
  cd soc-triage-simulator
  python3 -m http.server 8000   # then open http://localhost:8000
  ```

- **Requirements:** any modern browser; Python 3 only for the tests/scoring engine.
- Scenario data: `data/scenarios.json`; scoring engine: `src/engine.py`; tests: `python3 -m pytest tests/`
- Scenario guide with MITRE mapping: [docs/scenarios.md](docs/scenarios.md)

Sample debrief: `Debrief: 70/78 — SOC-ready 🏆`

Defensive/educational only, fictional scenarios.
Topics: `soc`, `incident-response`, `game`, `mitre-attack`, `python`
