import os

# Use PostgreSQL-backed storage instead of the filesystem
c.NotebookApp.contents_manager_class = "pgcontents.PGContentsManager"
c.PGContentsManager.db_url = (
    os.environ.get("SCALINGO_POSTGRESQL_URL")
    or os.environ.get("DATABASE_URL")
)

# Typical PaaS settings
c.NotebookApp.ip = "0.0.0.0"
c.NotebookApp.port = int(os.environ.get("PORT", "8888"))
c.NotebookApp.open_browser = False
c.NotebookApp.token = os.environ.get("JUPYTER_TOKEN", "")

