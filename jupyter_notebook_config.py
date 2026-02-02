import os

# Use PostgreSQL-backed storage instead of the filesystem
# c.NotebookApp.contents_manager_class = "pgcontents.PGContentsManager"
# c.PGContentsManager.db_url = (
#    os.environ.get("SCALINGO_POSTGRESQL_URL")
#    or os.environ.get("DATABASE_URL")
#)

# Typical PaaS settings
#c.NotebookApp.ip = "0.0.0.0"
#c.NotebookApp.port = int(os.environ.get("PORT", "8888"))
#c.NotebookApp.open_browser = False
#c.NotebookApp.token = os.environ.get("JUPYTER_TOKEN", "")

c = get_config()

c.NotebookApp.contents_manager_class = "s3contents.S3ContentsManager"

c.S3ContentsManager.bucket = os.environ.get("S3_BUCKET")
c.S3ContentsManager.prefix = os.environ.get("S3_PREFIX")
c.S3ContentsManager.endpoint_url = os.environ.get("S3_ENDPOINT")
c.S3ContentsManager.access_key_id = os.environ.get("S3_KEY")
c.S3ContentsManager.secret_access_key = os.environ.get("S3_SECRET")

