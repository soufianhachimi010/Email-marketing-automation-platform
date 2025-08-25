# High-Level CI/CD Pipeline Plan using GitHub Actions

This document outlines a plan for setting up a Continuous Integration and Continuous Deployment (CI/CD) pipeline for the Email Marketing Automation Platform using GitHub Actions.

## 1. Pipeline Goals

- **Automate Testing:** Automatically run backend tests to ensure code quality and prevent regressions.
- **Automate Linting:** Enforce a consistent code style across the project.
- **Automate Builds:** Create a production-ready artifact (e.g., a Docker image) for the backend.
- **Automate Deployment:** Deploy the application to a staging or production environment automatically after successful tests and builds.

## 2. Pipeline Trigger

The CI/CD pipeline will be triggered on two events:
- **On push to the `main` branch:** This will trigger the full test, build, and deploy pipeline.
- **On pull request to the `main` branch:** This will trigger a validation pipeline that runs only the linting and testing jobs.

## 3. Pipeline Jobs

The pipeline will consist of several sequential jobs. If any job fails, the subsequent jobs will not run.

### Job 1: `lint-and-test`

This job is responsible for code quality checks.

- **Runner Environment:** `ubuntu-latest`
- **Steps:**
    1. **Checkout Code:** Use `actions/checkout@v3` to get the repository code.
    2. **Set up Python:** Use `actions/setup-python@v4` to install the required Python version.
    3. **Install Dependencies:**
        ```bash
        pip install -r backend/requirements.txt
        pip install flake8 pytest # Or other testing/linting tools
        ```
    4. **Run Linter:**
        ```bash
        flake8 backend/
        ```
    5. **Run Tests:**
        - This step assumes that backend unit/integration tests exist in a `tests/` directory.
        ```bash
        pytest backend/
        ```

### Job 2: `build-docker-image`

This job runs only if `lint-and-test` succeeds and the trigger is a push to `main`. It builds a Docker image for the backend.

- **Runner Environment:** `ubuntu-latest`
- **Depends On:** `lint-and-test`
- **Steps:**
    1. **Checkout Code:** `actions/checkout@v3`.
    2. **Set up Docker Buildx:** Use `docker/setup-buildx-action@v2`.
    3. **Log in to Docker Hub (or other registry):**
        - Use `docker/login-action@v2` with a `DOCKERHUB_USERNAME` and `DOCKERHUB_TOKEN` stored in GitHub Secrets.
    4. **Build and Push Docker Image:**
        - A `Dockerfile` would need to be created in the `backend/` directory.
        ```bash
        docker buildx build --push \
          --tag your-dockerhub-repo/email-platform-api:latest \
          --tag your-dockerhub-repo/email-platform-api:${{ github.sha }} \
          backend/
        ```

### Job 3: `deploy`

This job runs only if `build-docker-image` succeeds. It deploys the new Docker image to a hosting environment.

- **Runner Environment:** `ubuntu-latest`
- **Depends On:** `build-docker-image`
- **Steps:**
    - The specific steps depend heavily on the chosen hosting provider (e.g., AWS, Google Cloud, Heroku, DigitalOcean).
    - **Example for a generic cloud server via SSH:**
        1. **SSH into server:** Use a community action like `appleboy/ssh-action` with server credentials stored in GitHub Secrets.
        2. **Run deployment script:** Execute a script on the server that:
            - Pulls the new Docker image from the registry (`docker pull ...`).
            - Stops the old container.
            - Starts a new container with the updated image.

## 4. Secrets Management

- **GitHub Secrets:** All sensitive information will be stored as encrypted secrets in the GitHub repository settings (`Settings > Secrets and variables > Actions`).
- **Examples of secrets:**
    - `DOCKERHUB_TOKEN`: For pushing to Docker Hub.
    - `SSH_HOST`, `SSH_USERNAME`, `SSH_KEY`: For deploying to a server.
    - `EMAIL_SERVICE_API_KEY_PROD`: The production API key for the email service, which would be passed to the Docker container as an environment variable during the deploy step.
