# Email Marketing Automation Platform

This project is a full-stack, browser-based platform that allows users to create, manage, and automate email marketing campaigns. It was developed following a phased, agent-driven methodology.

## Features

- **Backend API (FastAPI):** A robust backend providing RESTful endpoints for managing campaigns and lists.
- **Frontend UI (HTML & Tailwind CSS):** A clean, responsive user interface with three main views:
    - A **Dashboard** to display key analytics and recent campaign activity.
    - A **Campaign Builder** to create new email campaigns.
    - A **List Management** page to view, create, and delete subscriber lists.
- **Dynamic Frontend-Backend Integration:** The frontend is connected to the backend API to fetch and manipulate data in real-time.
- **File-Based Database:** Uses a simple JSON file for data persistence, suitable for development.
- **CI/CD Plan:** Includes a detailed plan for setting up a CI/CD pipeline with GitHub Actions.

---

## Project Setup and Running Instructions

This project is divided into a Python backend and a plain HTML/JavaScript frontend. You need to run the backend server first, then open the HTML files in your browser.

### 1. Backend Setup

The backend is built with FastAPI.

1.  **Navigate to the backend directory:**
    ```bash
    cd backend
    ```

2.  **Create and activate a Python virtual environment:**
    ```bash
    python -m venv venv
    source venv/bin/activate
    # On Windows: venv\Scripts\activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure environment variables:**
    -   Copy the `.env.example` file to a new `.env` file:
        ```bash
        cp .env.example .env
        ```
    -   Edit the `.env` file to add your own secret key for the `EMAIL_SERVICE_API_KEY`.

5.  **Run the backend server:**
    ```bash
    uvicorn app:app --reload
    ```
    The server will start on `http://127.0.0.1:8000`. Keep this terminal window open.

### 2. Frontend Setup

The frontend consists of static HTML files that use JavaScript to communicate with the backend.

1.  **No installation is required.**
2.  Simply open the following HTML files from the root directory directly in your web browser:
    -   `dashboard.html`
    -   `list_management.html`
    -   `campaign_builder.html`

The pages will automatically connect to the backend server running at `http://127.0.0.1:8000`.

---

## Data Model and API

### Data Model Structure

The application uses three core data models, defined in `data_schema.json`:

-   **User:** Represents a user account.
-   **EmailList:** A list of subscribers, belonging to a user.
-   **Campaign:** An email campaign, linked to a user and an email list.

### API Endpoints

The backend provides a RESTful API with interactive documentation. Once the server is running, you can explore the full API at:

-   **Swagger UI:** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
-   **ReDoc:** [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

---

## Security and Monitoring

### Security Best Practices

-   **Secrets Management:** All secrets (like API keys) are managed via a `.env` file and are not checked into version control. The `.env.example` file serves as a template. For production, these would be managed by the deployment environment (e.g., GitHub Secrets, AWS Secrets Manager).
-   **Authentication:** The current implementation uses a placeholder user ID. A production-ready version would implement JWT (JSON Web Token) based authentication, as outlined in the comments of `backend/app.py`.

### Recommended Monitoring Tools

For a production deployment, the following tools are recommended for monitoring application health, errors, and performance:

-   **Error Tracking:**
    -   **Sentry:** Excellent for capturing and diagnosing errors in both the Python backend and JavaScript frontend.
    -   **Rollbar:** Another strong alternative for real-time error monitoring.
-   **Performance Monitoring (APM):**
    -   **Datadog:** Provides deep insights into application performance, tracing requests from frontend to backend.
    -   **New Relic:** A comprehensive observability platform for monitoring performance and infrastructure.
-   **Uptime Monitoring:**
    -   **UptimeRobot:** A simple and reliable tool to get alerts if the application becomes unavailable.
    -   **Pingdom:** Offers uptime monitoring along with page speed and transaction monitoring.
