import os
c = get_config()

# JupyterLab -> Jupyter Server
c.ServerApp.contents_manager_class = "s3contents.S3ContentsManager"

c.S3ContentsManager.bucket = os.environ.get("S3_BUCKET")
c.S3ContentsManager.prefix = os.environ.get("S3_PREFIX", "")
c.S3ContentsManager.endpoint_url = os.environ.get("S3_ENDPOINT")

# Credentials
c.S3ContentsManager.access_key_id = os.environ.get("S3_KEY")
c.S3ContentsManager.secret_access_key = os.environ.get("S3_SECRET")
