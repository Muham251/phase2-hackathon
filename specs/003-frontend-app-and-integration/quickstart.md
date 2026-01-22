# Quickstart Guide: Frontend Application & Full-Stack Integration

This document will provide a quick guide on how to set up, run, and interact with the Frontend Application.

## Prerequisites

*   Node.js (LTS version)
*   npm or Yarn
*   Running backend services (Spec-1 and Spec-2)

## Setup

1.  **Clone the repository:**
    ```bash
    git clone [repository-url]
    cd [project-root]
    ```

2.  **Navigate to the frontend directory:**
    ```bash
    cd frontend
    ```

3.  **Install dependencies:**
    ```bash
    npm install
    # or yarn install
    ```

4.  **Configure Environment Variables:**
    Create a `.env.local` file in the `frontend/` directory based on `.env.example`.
    ```
    # Example .env.local
    NEXT_PUBLIC_BACKEND_API_URL=http://localhost:8000/api/v1
    ```

## Running the Application

1.  **Start the development server:**
    ```bash
    npm run dev
    # or yarn dev
    ```

2.  **Access the application:**
    Open your web browser and navigate to `http://localhost:3000` (or the port specified in your terminal).

## Key Functionalities

*   **Authentication**: Sign Up, Sign In, Sign Out.
*   **Task Management**: Create, View, Update, Delete, Complete tasks.

## Troubleshooting

*   If you encounter issues, ensure your backend services are running and accessible at the configured `NEXT_PUBLIC_BACKEND_API_URL`.
*   Check the browser console and your terminal for error messages.
