## FastAPI Tasks API

Simple FastAPI app with in-memory tasks and deployment scaffolding.

### Run locally

```bash
uvicorn main:app --reload
```

Open `http://127.0.0.1:8000/` and `http://127.0.0.1:8000/docs`.

### Deploy via GitHub + Render

1. Create a new GitHub repository in your profile (no template needed).
2. Push this project to that repository.
3. On Render, create a New → Web Service, connect your GitHub repo, and use:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `uvicorn main:app --host=0.0.0.0 --port=$PORT`
   - Environment: `Python`
4. Deploy. Enable Auto-Deploy from Git if desired.

Alternatively, use the blueprint file `render.yaml` in this repo to set up a service from a Render Blueprint.

### Files added for deployment

- `.gitignore` to ignore virtualenvs, caches, and secrets
- `Procfile` for platforms expecting a process declaration
- `render.yaml` for Render blueprint deployments

