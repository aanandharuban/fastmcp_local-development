# FastMCP Analytics Dashboard Server

A Python-based Local Server utilizing the FastMCP framework to render an interactive, Single-Page Application (SPA) corporate dashboard. This server provides real-time data visualization including Bar Charts, Pie Charts, and Data Tables without requiring external frontend frameworks.

## 🚀 Features
* **Interactive SPA Navigation:** Seamlessly drill down from high-level charts to detailed data tables using localized state management.
* **Multi-Series Visualizations:** Dynamic Bar and Pie charts powered by FastMCP's UI rendering engine.
* **Zero-Javascript Frontend:** All UI components, states, and data pipelines are controlled purely via Python.
* **Local Sandbox Execution:** Runs completely locally within a secure iframe developer environment.

## 📋 Prerequisites
* Python 3.10 or higher
* Windows PowerShell / Command Prompt (or Unix Terminal)

## 🛠️ Installation & Setup

**1. Create a fresh Virtual Environment**
It is highly recommended to use a clean virtual environment to avoid pathing issues.
```powershell
python -m venv venv
2. Activate the Virtual Environment

Windows:

PowerShell
.\venv\Scripts\activate
Mac/Linux:

Bash
source venv/bin/activate
3. Install Dependencies
Install the core FastMCP library along with the required UI application extensions.

PowerShell
pip install "fastmcp[apps]" prefab-ui
💻 Running the Server
To launch the developer preview environment, run the following command in the same directory as your server.py file:

PowerShell
fastmcp dev apps server.py
Once the server boots:

Open your web browser and navigate to http://localhost:8080.

Select the master_analytics_workspace tool from the sidebar.

Click the Run Tool (or Execute) button to compile and view the dashboard.

⚙️ Advanced Execution / Troubleshooting
Port Conflicts (Server fails to start)
If you receive a RuntimeError: User server did not start on port 8000, it means a background process is holding the default port hostage. Launch the server on alternate ports:

PowerShell
fastmcp dev apps server.py --mcp-port 8001 --dev-port 8081
(You will then access the dashboard at http://localhost:8081)

Stuck on "Waiting for Content..."
If the browser hangs while trying to load the dashboard:

Verify you have physically clicked the "Run Tool" button in the UI.

Check your terminal for any Python syntax/indentation errors.

Perform a Hard Refresh in your browser (Ctrl + F5 or Shift + F5) to clear the local iframe cache.

📂 Project Structure
Plaintext
/fastmcp-local-demo
│
├── server.py          # Main FastMCP application & UI logic
├── README.md          # Documentation
└── /venv              # Python virtual environment (ignored in version control)
