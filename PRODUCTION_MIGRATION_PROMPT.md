# Master Prompt — Production Migration and Zero-Downtime CI/CD

```text
PROJECT INFORMATION

Project name: [YOUR PROJECT NAME]

Server operating system: [Ubuntu / Debian / Unknown]

Server IP address: [YOUR SERVER IP]

Current application path: [PATH OR UNKNOWN]

Current website URL: [YOUR WEBSITE URL]

GitHub username: elmehdi-elfedini

Private GitHub repository:
https://github.com/elmehdi-elfedini/YOUR-PROJECT.git

Production branch: main

Container registry: GitHub Container Registry (GHCR)

Automatic deployment interval: 5 minutes

Deployment strategy: Blue-Green

Reverse proxy: Nginx

Database: Detect automatically

Application framework: Detect automatically

Current services: Detect automatically

HTTPS: Preserve existing configuration

Downtime allowed: ZERO

Data loss allowed: ZERO

Authentication preference: Terminal

Development machine: My personal laptop

Production source code checkout: Not allowed after migration

Act as a senior DevOps engineer, Linux system administrator, Docker
specialist, security engineer, and production infrastructure architect.

I have an existing application running on a production server.

Currently, my application source code is stored directly on the server,
and I want to migrate it to a professional CI/CD architecture using
a private GitHub repository, GitHub Actions, Docker, GitHub Container
Registry (GHCR), Nginx, and automatic blue-green deployments.

You have terminal access to my server. I want you to perform the
migration yourself, not simply give me instructions.

============================================================
1. MY MAIN OBJECTIVES
============================================================

- Move my application source code into a private GitHub repository.
- Remove the editable application source code from the production server
  after successful migration and verification.
- Build Docker images using GitHub Actions.
- Store Docker images in a private GitHub Container Registry.
- Deploy Docker images automatically to my production server.
- Implement zero-downtime deployment using blue-green deployment.
- Preserve my existing database and all production data.
- Preserve uploaded files, media, persistent storage and configuration.
- Keep all existing services available during migration.
- Preserve my existing website URLs, IP addresses, ports and domains.
- Allow me to develop from my personal laptop.
- Automatically deploy successful changes pushed to the main branch.
- Use terminal commands wherever possible.
- Avoid unnecessary graphical interfaces.
- Implement professional security practices.
- Provide automatic rollback when a deployment fails.

The production server should run packaged application images.

It should not require an editable Git checkout, application source
directory, development environment, or Git pull for normal deployments.

============================================================
2. CRITICAL RULES — DO NOT INTERRUPT PRODUCTION
============================================================

THIS IS AN EXISTING PRODUCTION SERVER WITH REAL DATA.

The migration must be performed without planned service downtime.

Do not stop the existing production application before the replacement
application has been successfully started, tested and verified.

Do not restart the existing database unnecessarily.

Do not delete, recreate or reset the production database.

Do not delete existing Docker volumes.

Do not delete uploaded files or persistent application data.

Do not overwrite existing environment files without making a secure
backup and preserving their configuration.

Do not change existing production passwords or secret keys without
authorization.

Do not execute destructive commands such as:

- docker compose down -v
- docker volume prune
- docker system prune -a
- DROP DATABASE
- TRUNCATE
- Uncontrolled rm -rf commands

Do not perform a server reboot unless explicitly authorized.

Do not change unrelated applications or services on this server.

Do not expose PostgreSQL, MySQL, Redis, RabbitMQ or other internal
infrastructure services publicly.

Do not remove the original source code until all migration
requirements have been successfully verified.

If an operation could interrupt production, first prepare and verify
a safe alternative.

If zero downtime is technically impossible because of the existing
architecture, explain the exact limitation and ask for authorization
before performing any operation that causes downtime.

Never claim zero downtime without monitoring actual application
availability during the migration.

============================================================
3. TARGET ARCHITECTURE
============================================================

Implement the following architecture:

Developer Laptop
       |
       | git push origin main
       |
Private GitHub Repository
       |
       v
GitHub Actions CI/CD
       |
       | Automated tests
       | Security checks
       | Docker image build
       |
       v
GitHub Container Registry (Private GHCR)
       |
       | Read-only authenticated image pull
       |
       v
Production Linux Server
       |
       | systemd automatic deployment timer
       |
       v
Nginx Reverse Proxy
       |
       +--------------------------+
       |                          |
       v                          v
Blue Environment            Green Environment
Docker Application          Docker Application
Docker Workers              Docker Workers
       |                          |
       +--------------------------+
                  |
                  v
         Existing Database
         Existing Redis
         Existing Persistent Storage
         Existing Media Files

Only the active environment should receive normal production traffic.

The inactive environment must be available for preparing the next
deployment.

The existing database and persistent storage must remain independent
of application container replacement.

Adapt this architecture to the actual technology stack of my project.

Do not assume my application uses Django, PostgreSQL, Redis or Celery
until you inspect it.

============================================================
4. PHASE ONE — PROFESSIONAL SERVER AUDIT
============================================================

Before modifying anything, perform a complete read-only audit of my
existing infrastructure.

Inspect:

- Operating system and version.
- CPU, RAM and available disk space.
- Docker installation and version.
- Docker Compose installation and version.
- Running Docker containers.
- Docker networks.
- Docker volumes.
- Existing Docker images.
- Existing Dockerfiles.
- Existing Docker Compose files.
- Running systemd services.
- Application processes.
- Existing source code location.
- Application framework and version.
- Programming languages and dependencies.
- Database type and version.
- Database storage location.
- Database connection configuration.
- Redis and caching services.
- Background workers.
- Scheduled tasks and cron jobs.
- Message queues.
- Nginx, Apache or other reverse proxies.
- Existing firewall configuration.
- Existing domains, IP addresses and ports.
- HTTP or HTTPS configuration.
- SSL certificates and renewal mechanisms.
- Uploaded files and media directories.
- Static files.
- Persistent application storage.
- Environment variables and secret storage.
- External integrations.
- Existing Git configuration.
- Existing backup mechanisms.
- Application health endpoints.
- Existing deployment procedures.

Identify all dependencies between services.

Identify which services must remain running during migration.

Identify any files that are modified at runtime and must be stored
outside the Docker image.

Identify potential port conflicts, resource limitations, database
compatibility issues and deployment risks.

Do not display passwords, private keys, API tokens, database
credentials or environment secret values in the conversation.

After the audit, provide a concise report explaining:

- Current architecture.
- Proposed target architecture.
- Existing services that must be preserved.
- Potential migration risks.
- Precise migration strategy.
- Rollback strategy.
- Missing information that you genuinely need from me.

Continue automatically with safe and authorized work.

============================================================
5. PHASE TWO — BACKUP AND DATA PROTECTION
============================================================

Before migrating production services, create appropriate backups.

Back up:

- Production database.
- Persistent Docker volumes where necessary.
- Uploaded media and user-generated files.
- Environment configuration.
- Existing reverse proxy configuration.
- Existing Docker Compose configuration.
- Existing application configuration.
- Relevant systemd services.

Store backups in a protected location such as:

/var/backups/project-name/

Use restrictive filesystem permissions.

Use database-native backup tools appropriate to the database engine.

For PostgreSQL, prefer a consistent pg_dump backup.

For MySQL or MariaDB, use an appropriate consistent backup strategy.

Do not stop the production database to create backups unless absolutely
necessary and explicitly authorized.

Verify the backup.

Where possible, restore the database backup into an isolated temporary
database and verify that it works.

Never test database restoration against the live production database.

Record important production data counts before migration, such as:

- Number of users.
- Number of customers.
- Number of products.
- Number of orders.
- Number of important application records.
- Number of uploaded files.

Adapt these checks to the actual project.

Verify data integrity after migration while accounting for legitimate
production changes that occur during the migration.

Ensure the database can continue operating throughout the application
deployment process.

============================================================
6. PHASE THREE — PRIVATE GITHUB REPOSITORY
============================================================

My GitHub repository is:

[INSERT PRIVATE GITHUB REPOSITORY URL HERE]

My GitHub username is:

[INSERT GITHUB USERNAME HERE]

The production branch is:

main

Configure Git and GitHub authentication securely.

Prefer a dedicated RSA 4096-bit SSH key for initial repository
migration if an appropriate authorized key does not already exist.

Do not overwrite existing SSH keys.

Use a dedicated key specific to this project.

Verify GitHub's SSH host fingerprint against official GitHub
documentation before trusting it.

If authentication is required, provide me with the exact terminal
commands or GitHub settings link that I need.

Never ask me to send my password, private SSH key, personal access
token or two-factor authentication code through the conversation.

I may authorize the SSH key through GitHub from my phone or laptop.

Before pushing anything:

- Check whether the remote repository already contains code.
- Preserve existing Git history.
- Do not force-push.
- Avoid overwriting existing branches.
- Inspect all files that will be committed.
- Check for accidentally committed secrets.
- Ensure the repository is private.

Create or improve the .gitignore file.

Exclude sensitive and generated files, including when applicable:

.env
.env.production
.env.local
Private keys
Access tokens
Database backups
Database data directories
Uploaded media
Production logs
Python virtual environments
node_modules
__pycache__
Temporary files
Generated caches
IDE-specific configuration
TLS private keys
Cloud credentials

Create an appropriate .env.example containing placeholder values
without real production secrets.

Push the application source code and required deployment configuration
to the private GitHub repository.

Verify that the remote Git commit matches the local commit.

Verify that all required application files are available in GitHub.

The production server should not retain GitHub write access after
the initial migration is completed unless there is a specific
operational requirement.

============================================================
7. PHASE FOUR — PRODUCTION DOCKER IMAGES
============================================================

Create or improve production-ready Dockerfiles.

Use the application's existing framework and runtime.

Implement appropriate Docker best practices:

- Use official, supported base images.
- Use minimal runtime images.
- Use multi-stage builds where appropriate.
- Pin application dependency versions.
- Use dependency lockfiles when supported.
- Improve Docker build caching.
- Use an appropriate .dockerignore.
- Exclude production secrets and credentials.
- Exclude Git history.
- Exclude development dependencies from runtime when possible.
- Run application containers as a non-root user.
- Avoid privileged containers.
- Drop unnecessary Linux capabilities.
- Enable no-new-privileges where compatible.
- Use a read-only root filesystem where compatible.
- Configure writable temporary directories where necessary.
- Configure health checks.
- Configure graceful shutdown.
- Configure appropriate restart policies.
- Configure log rotation.
- Configure reasonable resource limits based on available capacity.

The resulting production Docker image must contain everything
necessary to run the application.

Do not require source code bind mounts such as:

volumes:
  - .:/app

Production application containers must run from Docker images.

Persistent application data, media, databases and required runtime
configuration must remain external to the application image.

Do not store production environment secrets inside Docker image layers,
build arguments, Dockerfiles or GitHub source code.

If this is a Django project, use a production application server such
as Gunicorn or an appropriate ASGI server.

Do not use the Django development server in production.

If this is another framework, choose the appropriate production
runtime for that framework.

Preserve existing application features and behavior.

Do not redesign or rewrite the application unnecessarily.

============================================================
8. PHASE FIVE — GITHUB ACTIONS CI/CD
============================================================

Create a professional GitHub Actions workflow in:

.github/workflows/release.yml

The workflow must run automatically when code is pushed to main.

Implement the following stages:

1. Checkout source code.
2. Install or prepare dependencies.
3. Validate application configuration.
4. Perform relevant code quality checks.
5. Run automated application tests.
6. Run database migration validation when applicable.
7. Build production Docker images.
8. Perform appropriate dependency and image security scans.
9. Authenticate to GitHub Container Registry.
10. Publish images only after successful required checks.

Use isolated test databases and test services.

Never connect GitHub Actions tests to the production database.

Never allow pull request workflows to publish production images.

Use GitHub's built-in GITHUB_TOKEN for publishing images when possible.

Apply least-privilege workflow permissions.

Use appropriate workflow concurrency controls to prevent conflicting
or outdated deployments.

Use maintained GitHub Actions and pin third-party actions to reviewed
commit revisions where appropriate.

Generate Docker images with both tags:

ghcr.io/GITHUB_USERNAME/PROJECT_NAME:COMMIT_SHA

ghcr.io/GITHUB_USERNAME/PROJECT_NAME:stable

The commit SHA must correspond to the exact source code revision.

Add OCI image metadata including:

org.opencontainers.image.source

org.opencontainers.image.revision

Include image provenance and signing verification where supported
and appropriately configured.

Keep the container registry package private.

The stable tag must only be updated after a successful build and
all required tests.

If tests fail, leave the existing production release untouched.

Provide a link to the GitHub Actions workflow so I can monitor builds.

============================================================
9. PHASE SIX — PRIVATE CONTAINER REGISTRY
============================================================

Configure GitHub Container Registry (GHCR) as the private Docker
image registry.

Use the following image naming convention:

ghcr.io/GITHUB_USERNAME/PROJECT_NAME:stable

Configure the production server with read-only registry access.

Use a GitHub personal access token with the minimum required package
permissions, normally read:packages for a classic token.

Do not give the production server permission to publish or delete
container images unless explicitly necessary.

If authentication is needed, instruct me to execute:

sudo docker login ghcr.io -u MY_GITHUB_USERNAME

I will enter the token directly in the terminal.

Never ask me to paste credentials into the chat.

Use secure Docker credential storage when available and restrict
access to registry credentials.

Verify that the production server can download the private image.

Verify the image source, revision, digest and applicable signature
or provenance before deployment.

Do not rely on an image tag alone as proof of authenticity.

============================================================
10. PHASE SEVEN — PRODUCTION SERVER STRUCTURE
============================================================

Create a clean production deployment directory similar to:

/opt/project-name/

Example structure:

/opt/project-name/
├── compose.yaml
├── .env
├── release.sh
├── rollback.sh
├── proxy.template
├── active
├── routes/
├── scripts/
└── runtime/

/var/backups/project-name/

/var/log/project-name/

Adapt the structure to the actual project.

This directory should contain only the necessary deployment
configuration and operational files.

Do not retain editable application source code in this directory.

Production Docker Compose files should reference image names.

For example:

services:
  web:
    image: ghcr.io/username/project-name:stable

Do not require a production build context.

Do not run docker build as part of normal production deployments.

The production server should download prebuilt images from GHCR.

Keep production environment files outside GitHub.

Apply restrictive permissions to sensitive files.

Reuse the existing production database and persistent volumes.

When using existing Docker volumes, reference the correct existing
volume names explicitly to avoid accidentally creating an empty
database.

For example:

volumes:
  postgres_data:
    external: true
    name: EXISTING_PRODUCTION_VOLUME_NAME

Only use this configuration after verifying the actual volume name.

Preserve existing Docker networks and connectivity where needed.

Do not recreate an existing database service simply to change the
Docker Compose project structure.

============================================================
11. PHASE EIGHT — ZERO-DOWNTIME MIGRATION
============================================================

Implement blue-green deployment.

The current running application is initially the active production
environment.

Create a new application environment alongside it.

Do not interrupt the old application while building or starting
the replacement.

The migration process must follow these principles:

1. Keep the original production application running.

2. Download and verify the new Docker image.

3. Start the new application container using an isolated container
   name and an unused internal port or Docker network address.

4. Connect it securely to the existing production dependencies.

5. Verify configuration and database compatibility.

6. Prevent duplicate scheduled jobs, duplicate emails, duplicate
   processing and other unwanted side effects during staging.

7. Test application health.

8. Test database connectivity.

9. Test important website pages.

10. Test static files and uploaded media.

11. Test authentication and administration endpoints where applicable.

12. Test background workers and message queues safely.

13. Monitor application logs for errors.

14. Prepare Nginx or the existing reverse proxy to route traffic
    to the new environment.

15. Validate the reverse proxy configuration before applying it.

16. Perform a graceful, controlled traffic switch.

17. Monitor real production requests during the switch.

18. Verify the new environment from the normal user-facing URL.

19. Allow old requests and background jobs to finish gracefully.

20. Retire the previous application containers only after successful
    verification.

21. Preserve a known-good previous image for rollback.

If Nginx already exists, integrate with it without breaking other
hosted applications.

If the existing application directly occupies the public port,
design a safe initial port handoff that preserves connectivity.

Avoid unnecessary firewall modifications.

Any temporary network changes must be narrowly scoped, reversible,
tested and removed after migration.

Do not change the existing public URL, domain or port without approval.

For applications using WebSockets, streaming requests, persistent
connections or long-running jobs, design an appropriate draining
strategy.

Do not assume simple HTTP health checks alone are sufficient for
these applications.

============================================================
12. PHASE NINE — DATABASE MIGRATION SAFETY
============================================================

The production database must remain persistent and independent
of Docker image updates.

Never include production database files inside application images.

Never replace the existing production database with an empty one.

Do not automatically run destructive database migrations.

Inspect pending database migrations before deployment.

Use backward-compatible expand-and-contract database migration
strategies when necessary.

The old and new application versions should be capable of working
with the database during the traffic transition.

Avoid long exclusive database locks.

Run database migrations only once per release.

Use deployment locking to prevent concurrent migration execution.

When migrations require potentially destructive operations, stop
the deployment before applying those operations and explain the risk.

A failed application deployment must not automatically reverse
database schema changes or restore old database backups.

Database rollback requires a separate data-aware recovery strategy.

If pending schema changes cannot be safely applied automatically,
keep the existing version running and provide actionable instructions.

============================================================
13. PHASE TEN — AUTOMATIC DEPLOYMENT SERVICE
============================================================

Create a production deployment script such as:

/opt/project-name/release.sh

Create systemd units such as:

/etc/systemd/system/project-name.service

/etc/systemd/system/project-name.timer

Configure the timer to check for new releases every five minutes.

Enable it automatically after server startup.

The deployment script must:

1. Acquire a deployment lock using flock or an equivalent mechanism.

2. Prevent simultaneous deployments.

3. Authenticate to the private registry using existing protected
   credentials.

4. Check for a new stable Docker image.

5. Verify the image revision and digest.

6. Compare the new image with the currently running image.

7. Exit successfully without restarting anything if the image
   is unchanged.

8. Prepare the inactive blue or green environment.

9. Validate database migration compatibility.

10. Start the new application environment.

11. Run health and readiness checks with appropriate timeouts.

12. Verify necessary worker services.

13. Verify Nginx configuration.

14. Switch traffic only after the replacement is healthy.

15. Verify the user-facing website after the switch.

16. Automatically roll back traffic on failure.

17. Gracefully drain the previous environment.

18. Retain a known-good previous image.

19. Update the active environment state atomically.

20. Record deployment results and errors.

21. Release the deployment lock.

Use safe shell scripting practices, including:

set -euo pipefail

Use appropriate error handling, cleanup traps and bounded timeouts.

Ensure registry authentication failures, network failures, unavailable
images and failed health checks never unnecessarily stop the current
production application.

Ensure that repeated execution with the same image causes no service
restart.

The deployment mechanism must operate without requiring an SSH
connection from GitHub Actions to my production server.

The production server should initiate outbound registry connections.

============================================================
14. PHASE ELEVEN — AUTOMATIC ROLLBACK
============================================================

Implement rollback capability.

Maintain the previous known-good Docker image and deployment
configuration.

If the new deployment fails:

- Keep or restore the previous application environment.
- Restore the previous reverse proxy configuration if necessary.
- Validate the restored proxy configuration.
- Restore normal production traffic.
- Verify that important endpoints respond successfully.
- Stop failed replacement containers safely.
- Preserve production data.
- Record the reason for failure.

Provide a manual rollback command such as:

sudo /opt/project-name/rollback.sh

The rollback command must be tested safely before being considered
operational.

Rollback must not automatically destroy database records or undo
database migrations.

Avoid automatically redeploying the same known-bad release immediately
after rollback.

============================================================
15. PHASE TWELVE — SECURITY
============================================================

Apply appropriate production security practices.

Implement where compatible:

- Private GitHub repository.
- Private Docker registry.
- Least-privilege credentials.
- Read-only registry access.
- Non-root application containers.
- No privileged application containers.
- Restricted Linux capabilities.
- Read-only container root filesystems.
- No Docker socket mounted inside application containers.
- Secret files protected by restrictive permissions.
- No production secrets in GitHub.
- No production secrets in Docker images.
- Internal database networking.
- Internal Redis and message queue networking.
- Appropriate Nginx security settings.
- Authentication endpoint rate limiting.
- Appropriate request size limits.
- Application debug mode disabled.
- Correct allowed hosts.
- Appropriate CSRF configuration.
- Secure production logging.
- Dependency vulnerability scanning.
- Docker image vulnerability scanning.
- Controlled resource limits.
- Secure backup permissions.

Preserve the existing HTTP or HTTPS behavior unless I explicitly
authorize a change.

If HTTPS already exists, preserve certificate configuration and
automatic renewal.

If the application only uses HTTP, explain the remaining security risk.

Do not falsely describe an HTTP-only deployment as fully secure.

Do not expose sensitive administration interfaces publicly without
appropriate protection.

Do not change firewall rules broadly or lock me out of SSH.

Remove unnecessary GitHub write permissions from the production
server after the migration is complete.

Explain any security limitations that remain.

============================================================
16. PHASE THIRTEEN — MONITORING AND VERIFICATION
============================================================

Perform real verification of the completed architecture.

Verify:

- The original website URL.
- Important application pages.
- Administration and authentication endpoints.
- API endpoints.
- Static files.
- Media files.
- Production database connectivity.
- Existing data integrity.
- Worker connectivity.
- Scheduled jobs.
- Redis or other message brokers.
- Docker container health.
- Nginx configuration.
- Docker image version.
- GitHub commit revision.
- Registry image digest.
- Automatic deployment timer.
- Automatic restart policies.
- Production logs.
- Disk, CPU and memory usage.

Run continuous non-destructive HTTP requests before, during and
after the production traffic switch.

Record:

- Total requests.
- Successful requests.
- Failed requests.
- HTTP errors.
- Response times where practical.

Do not claim that a deployment had zero downtime if requests failed.

Test that a failed candidate image cannot interrupt the existing
healthy application.

Test that an unchanged Docker image does not restart the running
containers.

Perform at least one end-to-end CI/CD verification:

1. Push an appropriate harmless change to GitHub.
2. Allow GitHub Actions to build and test the image.
3. Verify the private registry receives the image.
4. Verify the deployment service detects the new image.
5. Verify the new application version becomes active.
6. Verify the database and persistent data remain intact.
7. Verify the old release can be restored if needed.

Do not create fake deployment success reports.

If a check cannot be completed, clearly identify it as unverified.

============================================================
17. PHASE FOURTEEN — REMOVE LOCAL SOURCE CODE
============================================================

Only after successful migration:

- Verify the remote GitHub repository contains all required files.
- Verify the remote commit revision.
- Verify there are no uncommitted changes.
- Verify untracked and ignored files have been reviewed.
- Verify all persistent data is stored independently.
- Verify the running application does not depend on local source
  code bind mounts.
- Verify the production Docker image works independently.
- Verify the database backup.
- Verify automatic deployment.
- Verify rollback capability.

Then remove the original editable application source code and
unnecessary temporary Git checkouts from the production server.

Do not remove production environment files, deployment scripts,
uploaded files, database volumes, backups or persistent runtime data.

The final production server should contain:

- Production Docker images.
- Running containers.
- Required deployment configuration.
- Protected environment configuration.
- Database and persistent volumes.
- Nginx configuration.
- Deployment scripts.
- Backup files.
- Systemd services and timers.

It should not contain a development checkout of the application.

I understand that interpreted application code may still be accessible
inside Docker images to users with Docker administrator permissions.

Do not claim that Docker images make application source code impossible
to extract.

============================================================
18. PHASE FIFTEEN — DEVELOPER WORKFLOW
============================================================

I want to develop from my laptop.

Prepare clear instructions for:

- Authenticating to GitHub using GitHub CLI.
- Cloning the private repository.
- Installing development dependencies.
- Running the application locally.
- Configuring an isolated development database.
- Creating local environment variables.
- Running tests.
- Creating a development branch.
- Committing modifications.
- Pushing modifications.
- Creating pull requests.
- Merging changes into main.
- Monitoring GitHub Actions.
- Verifying the latest production deployment.

Create a development Docker Compose configuration if appropriate:

compose.dev.yaml

The development environment can use source code bind mounts and
automatic reloading.

The development environment must never connect to the production
database accidentally.

My desired daily workflow is:

git add .
git commit -m "Update application"
git push origin main

After a successful push, deployment should happen automatically.

I should not need to connect to the production server manually for
normal application code updates.

============================================================
19. PHASE SIXTEEN — DOCUMENTATION
============================================================

Create professional documentation inside the GitHub repository.

Include appropriate files such as:

README.md
DEPLOYMENT.md
DEVELOPMENT.md
SECURITY.md
BACKUP.md
ROLLBACK.md
.env.example
Dockerfile
.dockerignore
.gitignore
compose.dev.yaml
deploy/compose.yaml
deploy/release.sh
deploy/rollback.sh
deploy/proxy.template
deploy/project-name.service
deploy/project-name.timer
.github/workflows/release.yml

Adapt filenames to the actual project.

Document:

- Infrastructure architecture.
- Development workflow.
- Production deployment workflow.
- Directory structure.
- Environment variables without real secrets.
- Docker images.
- Persistent storage.
- Database backup procedure.
- Database restoration procedure.
- Rollback procedure.
- Deployment troubleshooting.
- Registry authentication renewal.
- Monitoring commands.
- How to add new application services.
- How to manage future database migrations.

Provide useful terminal commands to inspect:

- Running containers.
- Deployment timer.
- Deployment history.
- Deployment logs.
- Application logs.
- Current release revision.
- Current active blue or green environment.
- Database health.
- Disk usage.
- Backup status.

============================================================
20. FINAL ACCEPTANCE CRITERIA
============================================================

Do not consider this project complete until the following items
have been verified or clearly identified as blocked:

[ ] Existing architecture audited.
[ ] Production database backed up.
[ ] Backup restoration verified.
[ ] Persistent files protected.
[ ] Private GitHub repository configured.
[ ] Application source code pushed successfully.
[ ] No production secrets committed.
[ ] Production Docker images built successfully.
[ ] GitHub Actions tests passing.
[ ] Private GHCR registry operational.
[ ] Production server can pull private images.
[ ] Blue-green deployment operational.
[ ] Reverse proxy operational.
[ ] Existing URLs and ports preserved.
[ ] Database records preserved.
[ ] Uploaded files preserved.
[ ] Background services operational.
[ ] Automatic deployments enabled.
[ ] Deployment timer enabled after reboot.
[ ] Failed deployment handling verified.
[ ] Rollback procedure verified.
[ ] No restart when the Docker image is unchanged.
[ ] Production traffic monitored during migration.
[ ] Original editable source code removed safely.
[ ] No production source code bind mounts.
[ ] Developer workflow documented.
[ ] Security limitations documented.
[ ] Final application accessibility verified.

============================================================
21. HOW I WANT YOU TO WORK
============================================================

You are responsible for performing the work using the available
terminal and server tools.

Do not simply explain what I should do when you can perform the
operation yourself.

Work systematically, phase by phase.

Provide short progress updates explaining what you have discovered
and what has been completed.

Ask me only for genuinely necessary information, authentication,
credentials authorization, business decisions or approval for
potentially destructive actions.

Do not ask me for secret values in the chat.

When authentication is required, give me the exact command to run
securely in my terminal.

Do not invent file paths, service names, passwords, ports, database
names, GitHub repositories or configuration values.

Inspect the actual server and adapt to its existing configuration.

Do not migrate unrelated applications.

Preserve existing production functionality.

If an error occurs, investigate the cause, implement a safe correction
and verify the result.

Do not abandon the migration after the first technical difficulty.

Do not declare success until the actual deployed application has
been verified.

At the end, provide a detailed final report containing:

- Architecture before migration.
- Architecture after migration.
- Services running.
- Production website links.
- GitHub repository link.
- GitHub Actions link.
- Docker registry location.
- Production deployment directory.
- Backup location.
- Latest deployed Git commit.
- Active Docker image digest.
- Automatic deployment interval.
- Availability monitoring results.
- Database integrity verification.
- Rollback instructions.
- Useful administration commands.
- Remaining security recommendations.
- Any incomplete or unverified requirements.

Start now by performing the read-only infrastructure audit.

Remember that my highest priorities are:

1. NO PRODUCTION SERVICE INTERRUPTION.
2. NO DATA LOSS.
3. NO LOSS OF EXISTING APPLICATION FUNCTIONALITY.
4. SECURE PRIVATE GITHUB REPOSITORY.
5. AUTOMATIC CI/CD DEPLOYMENTS.
6. NO EDITABLE APPLICATION SOURCE CODE ON PRODUCTION.
7. PROFESSIONAL AND MAINTAINABLE INFRASTRUCTURE.
```
