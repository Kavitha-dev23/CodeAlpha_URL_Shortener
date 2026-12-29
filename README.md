# CodeAlpha Backend Internship - Task 1: Simple URL Shortener

A beginner-friendly URL shortener built with Python, Flask, SQLite, HTML, CSS and JavaScript.

## Features
- Accepts a long URL and generates a unique 6-character short code.
- Saves short-code/original-URL mappings in SQLite.
- Redirects a short URL to its original destination.
- Provides a JSON API at `POST /api/shorten`.
- Includes a simple web interface and copy button.
- Validates that submitted URLs use `http://` or `https://`.

## Requirements
- Python 3.10 or newer
- Visual Studio Code
- Internet connection for the first-time Flask installation

## Run in VS Code (Windows)

1. Extract the ZIP file.
2. Open Visual Studio Code.
3. Select **File → Open Folder** and choose the extracted `CodeAlpha_URL_Shortener` folder.
4. Open **Terminal → New Terminal**.
5. Create a virtual environment:

   ```powershell
   py -m venv .venv
   ```

6. Activate it:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, use Command Prompt terminal and run:

   ```cmd
   .venv\Scripts\activate.bat
   ```

7. Install the required package:

   ```powershell
   py -m pip install -r requirements.txt
   ```

8. Start the application:

   ```powershell
   py app.py
   ```

9. Open this address in your browser:

   `http://127.0.0.1:5000`

Keep the VS Code terminal running while you use the website. Press `Ctrl + C` in the terminal to stop the server.

## API details

### Create a short URL
- Method: `POST`
- Endpoint: `/api/shorten`
- Content-Type: `application/json`
- Request body:

  ```json
  {
    "url": "https://www.example.com/a/long/page"
  }
  ```

- Successful response contains `success`, `short_code`, `short_url`, and `original_url`.
- Invalid URLs receive HTTP status `400`.

### Redirect
- Method: `GET`
- Endpoint: `/<short_code>`
- Redirects the browser to the saved original URL.

### Health check
- Method: `GET`
- Endpoint: `/api/health`

## Database
The SQLite database file `urls.db` is created automatically the first time the application starts. The `urls` table stores:
- `id`
- `short_code` (unique)
- `original_url`
- `created_at`

## Test checklist
1. Start the application and open the home page.
2. Submit a valid URL such as `https://www.wikipedia.org/`.
3. Confirm that a short URL appears.
4. Open the short URL in a new tab and confirm that it redirects.
5. Submit the same URL again and confirm that the existing short link is reused.
6. Try entering plain text instead of a URL and confirm that a validation message appears.
7. Stop and restart the server; confirm that previously created links still work.

## GitHub repository
Suggested repository name: `CodeAlpha_URL_Shortener`

Do not upload the generated `urls.db` file or your `.venv` folder. Keep this README and all source files in the repository.
