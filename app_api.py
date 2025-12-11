# # app_api.py (Complete Final Code with dotenv)
# from flask import Flask, request, jsonify, send_from_directory
# from crew_workflow import run_full_analysis_crew
# from flask_cors import CORS 
# import os
# import uuid
# # Import dotenv to load GOOGLE_API_KEY from .env file
# from dotenv import load_dotenv 

# # Load environment variables (must be called before any service uses the key)
# load_dotenv()

# # Configuration for image uploads
# UPLOAD_FOLDER = './uploads'
# if not os.path.exists(UPLOAD_FOLDER):
#     os.makedirs(UPLOAD_FOLDER)

# app = Flask(__name__)
# app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
# CORS(app) # Enable CORS for all routes

# # --- ROUTE TO SERVE UPLOADED FILES ---
# @app.route('/uploads/<filename>')
# def uploaded_file(filename):
#     """
#     Serves the processed image files, safely removing any cache-buster query 
#     parameter from the filename before searching the disk. (The fix for 404s).
#     """
#     if '?' in filename:
#         filename_only = filename.split('?')[0]
#     else:
#         filename_only = filename
        
#     directory = app.config['UPLOAD_FOLDER']
    
#     try:
#         # Note: We send filename_only to ensure Flask searches for the file 
#         # without the query string appended.
#         return send_from_directory(directory, filename_only)
#     except FileNotFoundError:
#         return jsonify({"error": "Processed image file not found on server"}), 404

# # --- HOME ROUTE (Same) ---
# @app.route('/', methods=['GET'])
# def home():
#     """Provides a simple status check for the root URL."""
#     return "The AI Defect Detection API is running. Send a POST request to /analyze with a file to begin the analysis."

# # --- MAIN ANALYSIS ROUTE ---
# @app.route('/analyze', methods=['POST'])
# def analyze_image():
#     # ... (File upload logic is the same) ...
#     if 'file' not in request.files:
#         return jsonify({'error': 'No file part'}), 400
#     file = request.files['file']
#     if file.filename == '':
#         return jsonify({'error': 'No selected file'}), 400
        
#     unique_filename = str(uuid.uuid4()) + "_" + file.filename
#     file_path = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
#     file.save(file_path)

#     try:
#         # Run the full orchestration, now including Gemini
#         results = run_full_analysis_crew(file_path)
        
#         return jsonify({
#             'success': True,
#             'analysis_results': results
#         })

#     except Exception as e:
#         if os.path.exists(file_path):
#              os.remove(file_path)
#         return jsonify({'error': f"Analysis failed: {str(e)}"}), 500
    
#     finally:
#         pass

# # --- SERVER STARTUP BLOCK ---
# if __name__ == '__main__':
#     app.run(debug=True, port=5000)








# app_api.py (Complete Final Code with dotenv)
from flask import Flask, request, jsonify, send_from_directory
from crew_workflow import run_full_analysis_crew
from flask_cors import CORS 
import os
import uuid
# Import dotenv to load GOOGLE_API_KEY from .env file
from dotenv import load_dotenv 

# Load environment variables (must be called before any service uses the key)
load_dotenv()

# Configuration for image uploads
UPLOAD_FOLDER = './uploads'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
CORS(app) # Enable CORS for all routes

# --- ROUTE TO SERVE UPLOADED FILES ---
@app.route('/uploads/<filename>')
def uploaded_file(filename):
    """
    Serves the processed image files, safely removing any cache-buster query 
    parameter from the filename before searching the disk. (The fix for 404s).
    """
    if '?' in filename:
        filename_only = filename.split('?')[0]
    else:
        filename_only = filename
        
    directory = app.config['UPLOAD_FOLDER']
    
    try:
        # Note: We send filename_only to ensure Flask searches for the file 
        # without the query string appended.
        return send_from_directory(directory, filename_only)
    except FileNotFoundError:
        return jsonify({"error": "Processed image file not found on server"}), 404

# --- HOME ROUTE (Same) ---
@app.route('/', methods=['GET'])
def home():
    """Provides a simple status check for the root URL."""
    return "The AI Defect Detection API is running. Send a POST request to /analyze with a file to begin the analysis."

# --- MAIN ANALYSIS ROUTE ---
@app.route('/analyze', methods=['POST'])
def analyze_image():
    # ... (File upload logic is the same) ...
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
        
    unique_filename = str(uuid.uuid4()) + "_" + file.filename
    file_path = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
    file.save(file_path)

    try:
        # Run the full orchestration, now including Gemini
        results = run_full_analysis_crew(file_path)
        
        return jsonify({
            'success': True,
            'analysis_results': results
        })

    except Exception as e:
        if os.path.exists(file_path):
             os.remove(file_path)
        return jsonify({'error': f"Analysis failed: {str(e)}"}), 500
    
    finally:
        pass

# --- SERVER STARTUP BLOCK ---
if __name__ == '__main__':
    app.run(debug=True, port=5000)