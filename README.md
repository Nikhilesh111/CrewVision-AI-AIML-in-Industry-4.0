Features and Technology Stack

This application is engineered for deterministic, high-impact demonstration, focusing on professional communication and business relevance.

Frontend

1. React.js: Single Page Application (SPA) for the user interface.

2. File Uploads: Handles secure, multi-part form data transmission.

Backend

1. Python: Primary language for all services.

2. Flask: Micro-web framework for the REST API and serving the processed images.

3. OpenCV (cv2): Used for image processing and drawing bounding boxes in the simulation.

4. python-dotenv: Secure management of the Gemini API key.


AI and Orchestration Layer

1. Crew AI Pattern (Simulated): The crew_workflow.py file orchestrates the sequence of specialized services.

2. YOLO Simulation (defect_detector.py): Deterministic logic forces a PASS/FAIL result based on the filename to ensure a reliable demonstration.

3. Google Gemini 2.5 Flash: Multimodal LLM used to provide comprehensive insights, transforming technical data (scratches, pits) into critical business intelligence (Safety, Business Impact, Compliance).

Specialized Business Analysis

The system generates a detailed report based on two critical industrial Part types: 

Part Type (Trigger Keyword in Filename): Aluminum Billet (billet), Aluminum Profile (profile)

Defect Simulated: Deep Dent, Severe Scratch and Surface Scratch, Pit

Focused Output: 

1. High-Impact Safety Alert: Analysis focuses on catastrophic failure during Hot Billet Extrusion, severe injury risk, and regulatory logging necessity.

2. Operational Compliance: Analysis focuses on personnel injury risk (cuts from sharp edges), material write-off costs, and compliance steps for non-critical defects.


Setup and Installation

Follow these steps to get a local copy of the project running.

Prerequisites

1. Python 3.8+

2. Node.js and npm (or yarn) for the React frontend.

3. A Google Gemini API Key.



Backend Setup

1. Clone the Repository:

Bash

git clone [your-repo-url]
cd [your-repo-name]

2. Create and Activate Virtual Environment:

Bash

python -m venv .venv
.venv\Scripts\activate

3. Install Python Dependencies:

Bash

pip install -r requirements.txt 
# Or manually: pip install google-generativeai python-dotenv Pillow flask opencv-python numpy

4. Configure API Key:

 Create a file named .env in the root directory (alongside app_api.py).

 Paste your Gemini API key inside:

# .env
GOOGLE_API_KEY="YOUR_GEMINI_API_KEY_HERE"


Frontend Setup

Navigate to the frontend directory:

Bash

cd frontend

Install Node Dependencies:

Bash

npm install

4. Configure Proxy: Ensure your frontend/package.json file contains the proxy setting to communicate with Flask:

JSON

"proxy": "http://localhost:5000",


▶ How to Run the Application
You must run the backend and frontend simultaneously in separate terminal windows.

Terminal 1: Start Flask Backend
(Ensure your .venv is active)

Bash

python app_api.py

Terminal 2: Start React Frontend
(Ensure you are in the /frontend directory)

Bash

npm start
Open your browser to http://localhost:3000.


Disclaimer

This project and its generated analyses are intended solely for educational, research, and demonstration purposes.
Compliance-related statements (e.g., recommendations to quarantine or log defects) are AI-generated simulations and do not constitute actual regulatory directives, safety instructions, or incident reports.
Any resemblance to real facilities, companies, or events is purely coincidental.
All compliance, safety, and defect statements are simulated for educational purposes only.
The AI-generated analysis is for educational/demo purposes only. It does not represent actual safety instructions or regulatory directives.