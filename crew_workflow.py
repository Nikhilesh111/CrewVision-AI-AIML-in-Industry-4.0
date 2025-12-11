# # crew_workflow.py 
# from defect_detector import run_defect_detection
# from defect_formatter import format_defect_results
# from gemini_service import get_gemini_analysis
# import os

# def run_full_analysis_crew(uploaded_file_path):
#     """
#     Simulates the Crew AI orchestration, ensuring part_type is collected.
#     """
    
#     detection_results = run_defect_detection(uploaded_file_path)
#     final_report = format_defect_results(detection_results)
    
#     processed_image_path = detection_results.get('processed_image_path')
#     part_type = detection_results.get('part_type', 'profile') # <--- Get part type here
    
#     final_report['processed_image_path'] = processed_image_path
#     final_report['part_type'] = part_type # <--- Forward part type
    
#     # Run Gemini AI Analysis
#     gemini_analysis = get_gemini_analysis(uploaded_file_path, final_report)
    
#     final_report['gemini_analysis'] = gemini_analysis
    
#     return final_report
































# crew_workflow.py 
from defect_detector import run_defect_detection
from defect_formatter import format_defect_results
from gemini_service import get_gemini_analysis
import os

def run_full_analysis_crew(uploaded_file_path):
    """
    Simulates the Crew AI orchestration, ensuring part_type is collected.
    """
    
    detection_results = run_defect_detection(uploaded_file_path)
    final_report = format_defect_results(detection_results)
    
    processed_image_path = detection_results.get('processed_image_path')
    part_type = detection_results.get('part_type', 'profile') # <--- Get part type here
    
    final_report['processed_image_path'] = processed_image_path
    final_report['part_type'] = part_type # <--- Forward part type
    
    # Run Gemini AI Analysis
    gemini_analysis = get_gemini_analysis(uploaded_file_path, final_report)
    
    final_report['gemini_analysis'] = gemini_analysis
    
    return final_report