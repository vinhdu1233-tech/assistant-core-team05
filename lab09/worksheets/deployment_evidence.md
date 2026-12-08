# Lab 09 — deployment evidence (Team05)

> Release owner: M3 (tree312-coder). Evidence is marked **verified**, **member-reported**, or **pending**. Do not treat author screenshots as independent reproducibility proof.

| Item | Evidence (link / screenshot / command output) |
|---|---|
| `docker compose up --build` works on a teammate's laptop | **Pending independent teammate laptop verification.** GitHub Actions [#47837206622](https://github.com/vinhdu1233-tech/assistant-core-team05/actions/runs/47837206622) independently built/runs Compose successfully on a hosted runner; M4 reported a successful local Compose build/run in [PR #96](https://github.com/vinhdu1233-tech/assistant-core-team05/pull/96); request a fresh clone and screenshot from M1 or M6, who did not implement the production Dockerfiles. |
| `docker compose ps` shows api healthy | **CI-verified:** GitHub Actions [#47837206622](https://github.com/vinhdu1233-tech/assistant-core-team05/actions/runs/47837206622) reported the API container Healthy. **Member-reported:** M4 attached a `docker compose ps` screenshot to [PR #96](https://github.com/vinhdu1233-tech/assistant-core-team05/pull/96). Repeat after a clean checkout and attach link here. |
| UI answers a question inside containers | **CI-verified:** GitHub Actions [#47837206622](https://github.com/vinhdu1233-tech/assistant-core-team05/actions/runs/47837206622) confirmed the Streamlit UI health endpoint and API chat/feedback persistence via Compose. **Member-reported:** M4 attached a running UI screenshot and reported successful chat in [PR #96](https://github.com/vinhdu1233-tech/assistant-core-team05/pull/96). Independent verification pending. |
| CI green on the last PR | **Verified on integrated CI:** [M3 PR #97 Actions #47837914730](https://github.com/vinhdu1233-tech/assistant-core-team05/actions/runs/47837914730) — both `test` and `docker` jobs succeeded; official Lab09 checker printed `19 OK, 0 to fix`. The CI also ran real Docker Compose API/UI and confirmed feedback survives `docker compose down` / `up -d`. Final teammate approval and release/tag still pending. |
| image tags used for this release (e.g. 0.9) | Production API `study-assistant-api:0.9` can be built per runbook; CI tags production API and UI with `github.sha`. Release Git tag planned: `v0.9-deploy` (**not yet created**). |
| where the secrets live (not in the repo!) | Local untracked `.env` copied from `.env.example`; `compose.yaml` references `env_file: .env`. Secrets must not be committed or appear in screenshots. |
| (if deployed) public / staging URL | Not applicable — optional staging deployment not claimed. |

## Independent teammate verification protocol (Windows PowerShell)

Teammate **not responsible for production Dockerfile / Compose** (prefer M6; M1 also possible):

```powershell
git clone https://github.com/vinhdu1233-tech/assistant-core-team05.git
cd assistant-core-team05
Copy-Item .env.example .env
# Set API_ADMIN_KEY / SESSION_SALT locally if needed. Never commit .env.
docker compose up --build -d
docker compose ps
Invoke-RestMethod http://localhost:8000/health
Start-Process http://localhost:8501
```

1. Ask a question through Streamlit, then submit feedback (thumb up/down). Record a screenshot of UI + response without exposing secrets.
2. Use `docker compose down` (**without `-v`**) then `docker compose up -d`.
3. Confirm feedback or DB state remains persisted; attach verification screenshot/output and name the teammate.
4. Run `python scripts/check_lab9.py` in a venv with `PyYAML` installed. Target: **19 OK, 0 to fix**.
5. Attach the clean-clone output here. Only after final green PR should M3 create `v0.9-deploy`.

## Supporting links

- [PR #93: production API Dockerfile](https://github.com/vinhdu1233-tech/assistant-core-team05/pull/93) — merged
- [PR #95: hello Docker warm-up and real Docker CI evidence](https://github.com/vinhdu1233-tech/assistant-core-team05/pull/95) — merged
- [PR #96: Compose/UI and author evidence](https://github.com/vinhdu1233-tech/assistant-core-team05/pull/96) — merged
- [PR #92: release CI](https://github.com/vinhdu1233-tech/assistant-core-team05/pull/92) — merged; integrated test and Docker jobs passed in [M3 CI #47837914730](https://github.com/vinhdu1233-tech/assistant-core-team05/actions/runs/47837914730)
- [PR #94: failed release H1/H2](https://github.com/vinhdu1233-tech/assistant-core-team05/pull/94) — merged after M3 approval; [RED run #47895429390](https://github.com/vinhdu1233-tech/assistant-core-team05/actions/runs/47895429390) shows test failed/docker skipped and [GREEN #47897036228](https://github.com/vinhdu1233-tech/assistant-core-team05/actions/runs/47897036228) shows both jobs successful
