# How to Run This Project (Step-by-Step Setup Guide)

This guide will walk you through setting up and running the AI-Powered Pharma CRM on your local machine, even if you've never set up a python virtual environment or a web application before.

---

## Prerequisites (What you need installed first)
Before starting, make sure you have the following installed on your computer:
1. **Python** (version 3.10 or higher): [Download Python](https://www.python.org/downloads/)
2. **Node.js** (includes `npm`): [Download Node.js](https://nodejs.org/)
3. **Git** (for cloning the repository): [Download Git](https://git-scm.com/)
4. A **Groq API Key**: Go to [Groq Console](https://console.groq.com/), sign up/in, and create an API Key (it's free).

---

## Step 1: Clone the Code
Open your terminal (macOS/Linux) or Command Prompt/PowerShell (Windows) and run:
```bash
git clone <YOUR_GITHUB_REPO_URL>
cd project-umaiz
```

---

## Step 2: Set Up the Backend (Python FastAPI)

We need to create a "virtual environment" (venv). This keeps the project's Python libraries separated from the rest of your system.

### 1. Navigate to the backend folder
```bash
cd backend
```

### 2. Create the virtual environment
* **macOS / Linux:**
  ```bash
  python3 -m venv .venv
  ```
* **Windows:**
  ```cmd
  python -m venv .venv
  ```

### 3. Activate the virtual environment
* **macOS / Linux:**
  ```bash
  source .venv/bin/activate
  ```
* **Windows (Command Prompt):**
  ```cmd
  .venv\Scripts\activate.bat
  ```
* **Windows (PowerShell):**
  ```powershell
  .venv\Scripts\Activate.ps1
  ```
*(Once activated, you should see `(.venv)` at the beginning of your terminal line).*

### 4. Install the backend dependencies
We use a modern tool called `uv` for lightning-fast installs, but you can also install standard packages:
```bash
pip install --upgrade pip
pip install -r requirements.txt
# OR if using uv:
# pip install uv
# uv sync
```

### 5. Setup your Environment Variables (`.env`)
You need to add your Groq API key so the AI assistant can think:
1. Duplicate the `.env.example` file and rename the copy to `.env`.
2. Open `.env` in a text editor (like VS Code or Notepad).
3. Replace `your_key_here` with your actual Groq API Key:
   ```env
   GROQ_API_KEY=gsk_your_actual_key_here
   ```
*(Leave the other lines as they are).*

### 6. Start the Backend Server
Make sure you are still inside the `backend` folder with `(.venv)` activated, then run:
```bash
uvicorn app.main:app --reload --port 8000
```
*You should see a message saying `Uvicorn running on http://127.0.0.1:8000`.*

---

## Step 3: Set Up the Frontend (React + Vite)

Now we will start the user interface. Open a **NEW terminal window/tab** (leave the backend terminal running!).

### 1. Navigate to the frontend folder
From the root project directory, run:
```bash
cd frontend
```

### 2. Install the frontend dependencies
```bash
npm install
```

### 3. Start the Frontend Dev Server
```bash
npm run dev
```
*You should see a message with a link like `Local: http://localhost:5173/`.*

---

## Step 4: Access and Test the App
1. Open your web browser and go to: `http://localhost:5173`
2. You will see the **Log Interaction** screen.
3. In the chat box on the right side, type or copy-paste this prompt:
   > "I just met with Dr. Sharma. We discussed the latest clinical trial data and she seemed very positive about it. I gave her the CardioSafe Overview PDF and also left her with a CardioSafe 10mg sample. The outcome was great, and I need to schedule a follow-up call next week."
4. Press **Send**.
5. The AI will reply asking you to confirm. Just reply **"Yes"** or **"Confirm"**.
6. Watch the form on the left instantly update and highlight the selections in blue!

---

## Step 5: How to Stop
When you are done testing:
* Press `Ctrl + C` in both terminal windows to shut down the servers.
* Type `deactivate` in your backend terminal to turn off the virtual environment.
