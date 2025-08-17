# Email Marketing Automation - Backend API

This directory contains the backend server for the Email Marketing Automation Platform. It is built using Python and the [FastAPI](https://fastapi.tiangolo.com/) framework.

## Features

*   RESTful API for managing email lists and campaigns.
*   Simple, file-based JSON database for development purposes.
*   Asynchronous sending of campaigns (simulated).
*   Secrets management using environment variables.
*   Automatic, interactive API documentation via Swagger UI and ReDoc.

## Requirements

*   Python 3.10+
*   pip

## Setup and Installation

1.  **Navigate to the backend directory:**
    From the root of the project, run:
    ```bash
    cd backend
    ```

2.  **Create and activate a virtual environment** (this is a best practice to isolate project dependencies):
    ```bash
    python -m venv venv
    source venv/bin/activate
    # On Windows, the activation command is: venv\Scripts\activate
    ```

3.  **Install the required dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure your environment variables:**
    *   Copy the example `.env.example` file to a new file named `.env`:
        ```bash
        cp .env.example .env
        ```
    *   Open the `.env` file in a text editor and replace the placeholder value for `EMAIL_SERVICE_API_KEY` with a real or test key.

## Running the Server

To run the development server, execute the following command from within the `backend` directory:

```bash
uvicorn app:app --reload
```

The server will be available at `http://127.0.0.1:8000`. The `--reload` flag enables hot-reloading, so the server will automatically restart when you make changes to the code.

## API Documentation

Once the server is running, FastAPI provides automatic, interactive API documentation. You can access it in your browser at the following URLs:

*   **Swagger UI**: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
*   **ReDoc**: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

## API Endpoints Overview

*   `/api/lists`: `POST`, `GET`
*   `/api/lists/{list_id}`: `GET`, `PUT`, `DELETE`
*   `/api/campaigns`: `POST`, `GET`
*   `/api/campaigns/{campaign_id}`: `GET`, `PUT`, `DELETE`
*   `/api/analytics/{campaign_id}`: `GET`
*   `/api/campaigns/{campaign_id}/send`: `POST` (simulates sending a campaign)
