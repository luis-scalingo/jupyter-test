import os

# --- Use PostgreSQL-backed storage instead of the filesystem ---
c.ServerApp.contents_manager_class = "pgcontents.PGContentsManager"
c.PGContentsManager.db_url = (
    os.environ.get("SCALINGO_POSTGRESQL_URL")
    or os.environ.get("DATABASE_URL")
)
# Optional logical root (directories are modeled in SQL)
c.ServerApp.root_dir = "/"

# --- Server basics for Scalingo ---
c.ServerApp.ip = "0.0.0.0"
c.ServerApp.port = int(os.environ.get("PORT", "8888"))
c.ServerApp.open_browser = False
c.ServerApp.token = os.environ.get("JUPYTER_TOKEN", "")

