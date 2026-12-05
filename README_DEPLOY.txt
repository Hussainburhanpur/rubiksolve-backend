RUBIK SOLVE BACKEND - RENDER DEPLOYMENT

Files included: app.py, validator.py, requirements.txt, render.yaml.
The original solving and validation logic is unchanged. The local virtual environment is intentionally excluded.

Deploy on Render:
1. Push these files to the root of a GitHub repository.
2. In Render, choose New > Blueprint and connect that repository, or create a Python Web Service.
3. For a Web Service, use Build Command: pip install -r requirements.txt
   Start Command: gunicorn app:app --bind 0.0.0.0:$PORT
   Health check path: /health
4. After deployment, test https://YOUR-SERVICE.onrender.com/health and /
5. Update Flutter SolverService baseUrl to https://YOUR-SERVICE.onrender.com (no trailing /solve).

Free Render services can spin down after inactivity; first request after sleeping may be delayed.
