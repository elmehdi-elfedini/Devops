# Django + PostgreSQL DevOps starter

This repository is a learning project for Docker, Django, PostgreSQL, Nginx, GitHub Actions, and a private image registry. It is configured for HTTP on the private network only. Do not use real hospital or patient data until hospital IT has approved the design and provided HTTPS.

## Run locally

1. Copy `.env.example` to `.env`.
2. Start the development database and Django:

   ```powershell
   docker compose up --build
   ```

3. Open <http://localhost:8000/>. Django admin is at <http://localhost:8000/admin/>.

Initialize the local database and create an admin user in another terminal:

```powershell
docker compose exec web python manage.py migrate
docker compose exec web python manage.py createsuperuser
```

The development Compose file mounts your source code and runs Django's development server. It is for local development only.

## Production outline

- Ubuntu runs Nginx, the Django/Gunicorn image, and PostgreSQL with Docker Compose.
- The database is on an internal Docker network and has no published host port.
- Django images are built from commits and published to the private GitHub Container Registry package `ghcr.io/elmehdi-elfedini/devops`.
- Nginx listens on port 80. Restrict that port to the hospital LAN with the hospital firewall.
- PostgreSQL uses a named volume. Arrange encrypted backups to storage outside this server and test restores before storing important data.
- Production settings and passwords live in `/opt/devops/.env.production` on Ubuntu. Keep that file out of Git and limit its permissions.

The workflow builds and publishes after pushes to `main`, then deploys over SSH from a GitHub Actions self-hosted runner labeled `hospital-network`. GitHub-hosted runners cannot route directly to the private `10.0.2.15` address. For safer operations, host that runner on a separate controlled machine inside the hospital network and use a restricted deployment account on the app server.

### One-time Ubuntu setup

Have hospital IT provision Docker Engine and Compose, approve the host/network rules, and create `/opt/devops/nginx`. Make the deployment account the owner of `/opt/devops` so the workflow can update the Compose file. Copy `compose.production.yaml` and `nginx/default.conf` there. Copy `.env.production.example` to `/opt/devops/.env.production`, generate unique random values for `SECRET_KEY` and `POSTGRES_PASSWORD`, then restrict the file:

```bash
sudo chown `deploy-user`:`deploy-group` /opt/devops/.env.production
sudo chmod 600 /opt/devops/.env.production
```

The deployment account must be able to read this file and access Docker. Keep its permissions restricted to that account.

Generate a Django key with `python3 -c "import secrets; print(secrets.token_urlsafe(64))"`. Keep the GHCR package private and grant access only to the deployment account/server.

Log in to GHCR on the Ubuntu host with a dedicated read-only package token, then start the first release after an image has been published:

```bash
cd /opt/devops
IMAGE_TAG=latest docker compose -f compose.production.yaml pull
IMAGE_TAG=latest docker compose -f compose.production.yaml run --rm web python manage.py migrate --noinput
IMAGE_TAG=latest docker compose -f compose.production.yaml up -d
```

The Actions runner needs repository secrets `PROD_HOST`, `PROD_USER`, `PROD_SSH_KEY`, and `PROD_KNOWN_HOSTS`. It needs network access to the Ubuntu server and permission to write the deployment Compose/Nginx files. Configure branch protection on `main` and protect the runner so untrusted pull requests cannot execute on it.

## First deployment checks

From a machine on the hospital LAN, open <http://10.0.2.15/>. Check container status and logs on Ubuntu:

```bash
cd /opt/devops
docker compose -f compose.production.yaml ps
docker compose -f compose.production.yaml logs --tail=100
```

The HTTP configuration sends credentials and session cookies without encryption. Use dummy data only until HTTPS is available.
