# # gemini_service.py 
# from google.generativeai import genai
# from google.generativeai import types
# from PIL import Image
# import os
# import json 
# from dotenv import load_dotenv 

# # Load API key from .env file
# load_dotenv()
# API_KEY = os.getenv("GOOGLE_API_KEY")

# if not API_KEY:
#     raise ValueError("GOOGLE_API_KEY not found. Please set it in your .env file.")

# def get_gemini_analysis(image_path: str, defect_report: dict) -> dict:
#     """
#     Analyzes the image and the generated defect report using Gemini 2.5 Flash
#     to provide advanced insights using conditional, professional prompts based on part type.
#     """
#     try:
#         client = genai.Client()
#         img = Image.open(image_path)
        
#         defect_status = defect_report.get('overall_flag', 'UNKNOWN')
#         defect_details = defect_report.get('feedback_text', 'No defects detected.')
        
#         # CRITICAL: Retrieve the part_type passed from crew_workflow.py (profile or billet)
#         part_type_key = defect_report.get('part_type', 'profile').upper()
        
#         # Define the display name for the report/prompt
#         if part_type_key == 'BILLET':
#             part_display_name = 'Aluminum Billet'
#         else:
#             # Correcting 'profile' to 'Aluminum Profile' display name
#             part_display_name = 'Extruded Aluminum Profile'
            
#         # --- PROMPT LOGIC ---
        
#         if defect_status == 'PASS':
#             # Simplified prompt for PASS status
#             prompt = (
#                 f"Based on the image uploaded, the part (Type: {part_display_name}) quality is confirmed to be satisfactory, "
#                 "with no surface defects detected. No further analysis is required for this component."
#             )
#             # Use a simpler schema for PASS to ensure quick response
#             response_schema = {
#                 "type": "object",
#                 "properties": {
#                     "ai_summary": {"type": "string"},
#                     "required_precautions": {"type": "string", "default": "None. Standard operating procedures apply."},
#                     "shopfloor_impact": {"type": "string", "default": "No negative impact. Safe for further processing."},
#                     "further_steps": {"type": "string", "default": "Release part for next stage/inventory."},
#                     "business_impact": {"type": "string", "default": "No impact; part meets quality standards."}
#                 },
#                 "required": ["ai_summary", "required_precautions", "shopfloor_impact", "further_steps", "business_impact"]
#             }
#         else:
#             # --- CONDITIONAL FAIL PROMPTS ---
            
#             # 5. Business Computing prompt (Focus on Scratches/Effects)
#             analysis_focus = "Based on the image uploaded, analyze the defect in terms of scratches and its effect and impact on the overall component value and factory operations."

#             if part_type_key == 'BILLET':
#                 # Billet Safety (High-Impact, Professional Risk Management)
#                 precautions_prompt = (
#                     "Based on the image uploaded, the damage is SEVERE. **Issue a high-priority safety alert.** "
#                     "The response must use professional language to advise immediate quarantine due to the high risk of structural failure "
#                     "during the Hot Billet Extrusion process. Advise mandatory logging for regulatory compliance."
#                 )
#                 impact_prompt = (
#                     "Based on the image uploaded, detail the precise risk of equipment damage and **potential for severe personnel injury** "
#                     "during the Hot Billet Extrusion process if this part is used. Emphasize the importance of adherence to safety standards."
#                 )
                
#             else: # Aluminum PROFILE (Long Extruded Structure)
#                 # Profile Safety (Focus on Worker Injury and Operational Risk)
#                 precautions_prompt = (
#                     f"Based on the image uploaded, state specific safety measures to be taken immediately when handling this {part_display_name} "
#                     "to prevent injury to the operator (e.g., sharp edges from defects) and avoid further contamination."
#                 )
#                 impact_prompt = (
#                     "Based on the image uploaded, analyze the risk of **personnel injury** (e.g., cuts from sharp defect edges, handling accidents due to material instability) and operational impact "
#                     "if this part is used or mishandled during subsequent assembly stages."
#                 )

#             # --- Main Prompt Assembly for FAIL Status ---
#             prompt = f"""
#             Analyze the provided industrial part image (Type: {part_display_name}) and the defect status below.
            
#             --- DETECTED STATUS ---
#             Overall Flag: {defect_status}
#             Analysis Details: {defect_details}
#             ---
            
#             Provide a detailed AI report structured as JSON, ensuring each point is covered and starts with a phrase like 'Based on the image uploaded...':
#             1. **AI Summary:** Based on the image uploaded, briefly summarize the analysis and identify the primary defect type.
#             2. **Required Precautions:** {precautions_prompt}
#             3. **Shopfloor Impact:** {impact_prompt}
#             4. **Further Steps:** Based on the image uploaded, suggest what non-destructive testing (NDT) or manual rework steps should be performed next.
#             5. **Business Computing Impact:** {analysis_focus}
#             """
            
#             # Define the required comprehensive schema for FAIL (same structure)
#             response_schema = {
#                 "type": "object",
#                 "properties": {
#                     "ai_summary": {"type": "string"},
#                     "required_precautions": {"type": "string"},
#                     "shopfloor_impact": {"type": "string"},
#                     "further_steps": {"type": "string"},
#                     "business_impact": {"type": "string"},
#                 },
#                 "required": ["ai_summary", "required_precautions", "shopfloor_impact", "further_steps", "business_impact"]
#             }

#         # 4. Configure and Call the Model 
#         response = client.models.generate_content(
#             model='gemini-2.5-flash', # Using Flash for speed/quota safety
#             contents=[prompt, img],
#             config=types.GenerateContentConfig(
#                 response_mime_type="application/json", 
#                 response_schema=response_schema
#             )
#         )
        
#         # 5. Return the parsed JSON object
#         return json.loads(response.text)

#     except Exception as e:
#         print(f"Gemini API Error: {e}")
#         return {
#             "ai_summary": "AI Analysis failed due to API error. Check key or network connection.",
#             "required_precautions": "N/A",
#             "shopfloor_impact": "N/A",
#             "further_steps": "N/A",
#             "business_impact": "N/A"
#         }





























































# # gemini_service.py 
# from google import genai
# from google.genai import types
# from PIL import Image
# import os
# import json 
# from dotenv import load_dotenv 

# # Load API key from .env file
# load_dotenv()
# API_KEY = os.getenv("GOOGLE_API_KEY")

# if not API_KEY:
#     raise ValueError("GOOGLE_API_KEY not found. Please set it in your .env file.")

# def get_gemini_analysis(image_path: str, defect_report: dict) -> dict:
#     """
#     Analyzes the image and the generated defect report using Gemini 2.5 Flash
#     to provide advanced insights using conditional, professional prompts based on part type.
#     """
#     try:
#         client = genai.Client()
#         img = Image.open(image_path)
        
#         defect_status = defect_report.get('overall_flag', 'UNKNOWN')
#         defect_details = defect_report.get('feedback_text', 'No defects detected.')
        
#         # CRITICAL: Retrieve the part_type passed from crew_workflow.py (profile or billet)
#         part_type_key = defect_report.get('part_type', 'profile').upper()
        
#         # Define the display name for the report/prompt
#         if part_type_key == 'BILLET':
#             part_display_name = 'Aluminum Billet'
#         else:
#             # Correcting 'profile' to 'Aluminum Profile' display name
#             part_display_name = 'Extruded Aluminum Profile'
            
#         # --- PROMPT LOGIC ---
        
#         if defect_status == 'PASS':
#             # Simplified prompt for PASS status
#             prompt = (
#                 f"Based on the image uploaded, the part (Type: {part_display_name}) quality is confirmed to be satisfactory, "
#                 "with no surface defects detected. No further analysis is required for this component."
#             )
#             # Use a simpler schema for PASS to ensure quick response
#             response_schema = {
#                 "type": "object",
#                 "properties": {
#                     "ai_summary": {"type": "string"},
#                     "required_precautions": {"type": "string", "default": "None. Standard operating procedures apply."},
#                     "shopfloor_impact": {"type": "string", "default": "No negative impact. Safe for further processing."},
#                     "further_steps": {"type": "string", "default": "Release part for next stage/inventory."},
#                     "business_impact": {"type": "string", "default": "No impact; part meets quality standards."}
#                 },
#                 "required": ["ai_summary", "required_precautions", "shopfloor_impact", "further_steps", "business_impact"]
#             }
#         else:
#             # --- CONDITIONAL FAIL PROMPTS ---
            
#             # 5. Business Computing prompt (Focus on Scratches/Effects)
#             analysis_focus = "Based on the image uploaded, analyze the defect in terms of scratches and its effect and impact on the overall component value and factory operations."

#             if part_type_key == 'BILLET':
#                 # Billet Safety (High-Impact, Professional Risk Management)
#                 precautions_prompt = (
#                     "Based on the image uploaded, the damage is SEVERE. **Issue a high-priority safety alert.** "
#                     "The response must use professional language to advise immediate quarantine due to the high risk of structural failure "
#                     "during the Hot Billet Extrusion process. Advise mandatory logging for regulatory compliance."
#                 )
#                 impact_prompt = (
#                     "Based on the image uploaded, detail the precise risk of equipment damage and **potential for severe personnel injury** "
#                     "during the Hot Billet Extrusion process if this part is used. Emphasize the importance of adherence to safety standards."
#                 )
                
#             else: # Aluminum PROFILE (Long Extruded Structure)
#                 # Profile Safety (Focus on Worker Injury and Operational Risk)
#                 precautions_prompt = (
#                     f"Based on the image uploaded, state specific safety measures to be taken immediately when handling this {part_display_name} "
#                     "to prevent injury to the operator (e.g., sharp edges from defects) and avoid further contamination."
#                 )
#                 impact_prompt = (
#                     "Based on the image uploaded, analyze the risk of **personnel injury** (e.g., cuts from sharp defect edges, handling accidents due to material instability) and operational impact "
#                     "if this part is used or mishandled during subsequent assembly stages."
#                 )

#             # --- Main Prompt Assembly for FAIL Status ---
#             prompt = f"""
#             Analyze the provided industrial part image (Type: {part_display_name}) and the defect status below.
            
#             --- DETECTED STATUS ---
#             Overall Flag: {defect_status}
#             Analysis Details: {defect_details}
#             ---
            
#             Provide a detailed AI report structured as JSON, ensuring each point is covered and starts with a phrase like 'Based on the image uploaded...':
#             1. **AI Summary:** Based on the image uploaded, briefly summarize the analysis and identify the primary defect type.
#             2. **Required Precautions:** {precautions_prompt}
#             3. **Shopfloor Impact:** {impact_prompt}
#             4. **Further Steps:** Based on the image uploaded, suggest what non-destructive testing (NDT) or manual rework steps should be performed next.
#             5. **Business Computing Impact:** {analysis_focus}
#             """
            
#             # Define the required comprehensive schema for FAIL (same structure)
#             response_schema = {
#                 "type": "object",
#                 "properties": {
#                     "ai_summary": {"type": "string"},
#                     "required_precautions": {"type": "string"},
#                     "shopfloor_impact": {"type": "string"},
#                     "further_steps": {"type": "string"},
#                     "business_impact": {"type": "string"},
#                 },
#                 "required": ["ai_summary", "required_precautions", "shopfloor_impact", "further_steps", "business_impact"]
#             }

#         # 4. Configure and Call the Model 
#         response = client.models.generate_content(
#             model='gemini-2.5-flash', # Using Flash for speed/quota safety
#             contents=[prompt, img],
#             config=types.GenerateContentConfig(
#                 response_mime_type="application/json", 
#                 response_schema=response_schema
#             )
#         )
        
#         # 5. Return the parsed JSON object
#         return json.loads(response.text)

#     except Exception as e:
#         print(f"Gemini API Error: {e}")
#         return {
#             "ai_summary": "AI Analysis failed due to API error. Check key or network connection.",
#             "required_precautions": "N/A",
#             "shopfloor_impact": "N/A",
#             "further_steps": "N/A",
#             "business_impact": "N/A"
#         }











































































# # gemini_service.py (FINAL CODE: Import Conflict Resolved)
# # OLD: from google import genai
# # OLD: from google.genai import types

# # --- CRITICAL FIX: Explicitly import Client and types to bypass environment conflict ---
# from google.generativeai import Client, types 
# # --------------------------------------------------------------------------------------
# from google.generativeai.client import Client # <-- Imports Client from its specific submodule

# from google.generativeai import types
# from PIL import Image
# import os
# import json 
# from dotenv import load_dotenv 

# # Load API key from .env file
# load_dotenv()
# API_KEY = os.getenv("GOOGLE_API_KEY")

# if not API_KEY:
#     raise ValueError("GOOGLE_API_KEY not found. Please set it in your .env file.")

# def get_gemini_analysis(image_path: str, defect_report: dict) -> dict:
#     """
#     Analyzes the image and the generated defect report using Gemini 2.5 Flash
#     to provide advanced insights using conditional, professional prompts based on part type.
#     """
#     try:
#         # Client is now imported as 'Client'
#         client = Client() 
#         img = Image.open(image_path)
        
#         defect_status = defect_report.get('overall_flag', 'UNKNOWN')
#         defect_details = defect_report.get('feedback_text', 'No defects detected.')
        
#         # CRITICAL: Retrieve the part_type passed from crew_workflow.py (profile or billet)
#         part_type_key = defect_report.get('part_type', 'profile').upper()
        
#         # Define the display name for the report/prompt
#         if part_type_key == 'BILLET':
#             part_display_name = 'Aluminum Billet'
#         else:
#             # Correcting 'profile' to 'Aluminum Profile' display name
#             part_display_name = 'Extruded Aluminum Profile'
            
#         # --- PROMPT LOGIC ---
        
#         if defect_status == 'PASS':
#             # Simplified prompt for PASS status
#             prompt = (
#                 f"Based on the image uploaded, the part (Type: {part_display_name}) quality is confirmed to be satisfactory, "
#                 "with no surface defects detected. No further analysis is required for this component."
#             )
#             # Use a simpler schema for PASS to ensure quick response
#             response_schema = {
#                 "type": "object",
#                 "properties": {
#                     "ai_summary": {"type": "string"},
#                     "required_precautions": {"type": "string", "default": "None. Standard operating procedures apply."},
#                     "shopfloor_impact": {"type": "string", "default": "No negative impact. Safe for further processing."},
#                     "further_steps": {"type": "string", "default": "Release part for next stage/inventory."},
#                     "business_impact": {"type": "string", "default": "No impact; part meets quality standards."}
#                 },
#                 "required": ["ai_summary", "required_precautions", "shopfloor_impact", "further_steps", "business_impact"]
#             }
#         else:
#             # --- CONDITIONAL FAIL PROMPTS ---
            
#             # 5. Business Computing prompt (Focus on Scratches/Effects)
#             analysis_focus = "Based on the image uploaded, analyze the defect in terms of scratches and its effect and impact on the overall component value and factory operations."

#             if part_type_key == 'BILLET':
#                 # Billet Safety (High-Impact, Professional Risk Management)
#                 precautions_prompt = (
#                     "Based on the image uploaded, the damage is SEVERE. **Issue a high-priority safety alert.** "
#                     "The response must use professional language to advise immediate quarantine due to the high risk of structural failure "
#                     "during the Hot Billet Extrusion process. Advise mandatory logging for regulatory compliance."
#                 )
#                 impact_prompt = (
#                     "Based on the image uploaded, detail the precise risk of equipment damage and **potential for severe personnel injury** "
#                     "during the Hot Billet Extrusion process if this part is used. Emphasize the importance of adherence to safety standards."
#                 )
                
#             else: # Aluminum PROFILE (Long Extruded Structure)
#                 # Profile Safety (Focus on Worker Injury and Operational Risk)
#                 precautions_prompt = (
#                     f"Based on the image uploaded, state specific safety measures to be taken immediately when handling this {part_display_name} "
#                     "to prevent injury to the operator (e.g., sharp edges from defects) and avoid further contamination."
#                 )
#                 impact_prompt = (
#                     "Based on the image uploaded, analyze the risk of **personnel injury** (e.g., cuts from sharp defect edges, handling accidents due to material instability) and operational impact "
#                     "if this part is used or mishandled during subsequent assembly stages."
#                 )

#             # --- Main Prompt Assembly for FAIL Status ---
#             prompt = f"""
#             Analyze the provided industrial part image (Type: {part_display_name}) and the defect status below.
            
#             --- DETECTED STATUS ---
#             Overall Flag: {defect_status}
#             Analysis Details: {defect_details}
#             ---
            
#             Provide a detailed AI report structured as JSON, ensuring each point is covered and starts with a phrase like 'Based on the image uploaded...':
#             1. **AI Summary:** Based on the image uploaded, briefly summarize the analysis and identify the primary defect type.
#             2. **Required Precautions:** {precautions_prompt}
#             3. **Shopfloor Impact:** {impact_prompt}
#             4. **Further Steps:** Based on the image uploaded, suggest what non-destructive testing (NDT) or manual rework steps should be performed next.
#             5. **Business Computing Impact:** {analysis_focus}
#             """
            
#             # Define the required comprehensive schema for FAIL
#             response_schema = {
#                 "type": "object",
#                 "properties": {
#                     "ai_summary": {"type": "string"},
#                     "required_precautions": {"type": "string"},
#                     "shopfloor_impact": {"type": "string"},
#                     "further_steps": {"type": "string"},
#                     "business_impact": {"type": "string"},
#                 },
#                 "required": ["ai_summary", "required_precautions", "shopfloor_impact", "further_steps", "business_impact"]
#             }

#         # 4. Configure and Call the Model (types is now imported directly)
#         response = client.models.generate_content(
#             model='gemini-2.5-flash',
#             contents=[prompt, img],
#             config=types.GenerateContentConfig(
#                 response_mime_type="application/json", 
#                 response_schema=response_schema
#             )
#         )
        
#         # 5. Return the parsed JSON object
#         return json.loads(response.text)

#     except Exception as e:
#         print(f"Gemini API Error: {e}")
#         return {
#             "ai_summary": "AI Analysis failed due to API error. Check key or network connection.",
#             "required_precautions": "N/A",
#             "shopfloor_impact": "N/A",
#             "further_steps": "N/A",
#             "business_impact": "N/A"
#         }









































# gemini_service.py (FINAL CODE: Import Conflict Eliminated)

# --- CORRECT AND FINAL IMPORTS ---
# 1. Import Client explicitly from its submodule for reliability:
# from google.generativeai.client import Client 
# # 2. Import types from the main package path:
# from google.generativeai import types


# # gemini_service.py (FINAL, WORKING IMPORT STRUCTURE)

# # --- CORRECT IMPORTS ---
# # 1. Import Client and types directly from the main package namespace
# from google.generativeai import Client, types
# # -----------------------
# from PIL import Image
# import os
# import json 
# from dotenv import load_dotenv

# # Load API key from .env file
# load_dotenv()
# API_KEY = os.getenv("GOOGLE_API_KEY")

# if not API_KEY:
#     raise ValueError("GOOGLE_API_KEY not found. Please set it in your .env file.")

# def get_gemini_analysis(image_path: str, defect_report: dict) -> dict:
#     """
#     Analyzes the image and the generated defect report using Gemini 2.5 Flash
#     to provide advanced insights using conditional, professional prompts based on part type.
#     """
#     try:
#         # Client is imported explicitly from client.py
#         client = Client() 
#         img = Image.open(image_path)
        
#         defect_status = defect_report.get('overall_flag', 'UNKNOWN')
#         defect_details = defect_report.get('feedback_text', 'No defects detected.')
        
#         # CRITICAL: Retrieve the part_type passed from crew_workflow.py (profile or billet)
#         part_type_key = defect_report.get('part_type', 'profile').upper()
        
#         # Define the display name for the report/prompt
#         if part_type_key == 'BILLET':
#             part_display_name = 'Aluminum Billet'
#         else:
#             # Correcting 'profile' to 'Aluminum Profile' display name
#             part_display_name = 'Extruded Aluminum Profile'
            
#         # --- PROMPT LOGIC ---
        
#         if defect_status == 'PASS':
#             # Simplified prompt for PASS status
#             prompt = (
#                 f"Based on the image uploaded, the part (Type: {part_display_name}) quality is confirmed to be satisfactory, "
#                 "with no surface defects detected. No further analysis is required for this component."
#             )
#             # Use a simpler schema for PASS to ensure quick response
#             response_schema = {
#                 "type": "object",
#                 "properties": {
#                     "ai_summary": {"type": "string"},
#                     "required_precautions": {"type": "string", "default": "None. Standard operating procedures apply."},
#                     "shopfloor_impact": {"type": "string", "default": "No negative impact. Safe for further processing."},
#                     "further_steps": {"type": "string", "default": "Release part for next stage/inventory."},
#                     "business_impact": {"type": "string", "default": "No impact; part meets quality standards."}
#                 },
#                 "required": ["ai_summary", "required_precautions", "shopfloor_impact", "further_steps", "business_impact"]
#             }
#         else:
#             # --- CONDITIONAL FAIL PROMPTS ---
            
#             # 5. Business Computing prompt (Focus on Scratches/Effects)
#             analysis_focus = "Based on the image uploaded, analyze the defect in terms of scratches and its effect and impact on the overall component value and factory operations."

#             if part_type_key == 'BILLET':
#                 # Billet Safety (High-Impact, Professional Risk Management)
#                 precautions_prompt = (
#                     "Based on the image uploaded, the damage is SEVERE. **Issue a high-priority safety alert.** "
#                     "The response must use professional language to advise immediate quarantine due to the high risk of structural failure "
#                     "during the Hot Billet Extrusion process. Advise mandatory logging for regulatory compliance."
#                 )
#                 impact_prompt = (
#                     "Based on the image uploaded, detail the precise risk of equipment damage and **potential for severe personnel injury** "
#                     "during the Hot Billet Extrusion process if this part is used. Emphasize the importance of adherence to safety standards."
#                 )
                
#             else: # Aluminum PROFILE (Long Extruded Structure)
#                 # Profile Safety (Focus on Worker Injury and Operational Risk)
#                 precautions_prompt = (
#                     f"Based on the image uploaded, state specific safety measures to be taken immediately when handling this {part_display_name} "
#                     "to prevent injury to the operator (e.g., sharp edges from defects) and avoid further contamination."
#                 )
#                 impact_prompt = (
#                     "Based on the image uploaded, analyze the risk of **personnel injury** (e.g., cuts from sharp defect edges, handling accidents due to material instability) and operational impact "
#                     "if this part is used or mishandled during subsequent assembly stages."
#                 )

#             # --- Main Prompt Assembly for FAIL Status ---
#             prompt = f"""
#             Analyze the provided industrial part image (Type: {part_display_name}) and the defect status below.
            
#             --- DETECTED STATUS ---
#             Overall Flag: {defect_status}
#             Analysis Details: {defect_details}
#             ---
            
#             Provide a detailed AI report structured as JSON, ensuring each point is covered and starts with a phrase like 'Based on the image uploaded...':
#             1. **AI Summary:** Based on the image uploaded, briefly summarize the analysis and identify the primary defect type.
#             2. **Required Precautions:** {precautions_prompt}
#             3. **Shopfloor Impact:** {impact_prompt}
#             4. **Further Steps:** Based on the image uploaded, suggest what non-destructive testing (NDT) or manual rework steps should be performed next.
#             5. **Business Computing Impact:** {analysis_focus}
#             """
            
#             # Define the required comprehensive schema for FAIL
#             response_schema = {
#                 "type": "object",
#                 "properties": {
#                     "ai_summary": {"type": "string"},
#                     "required_precautions": {"type": "string"},
#                     "shopfloor_impact": {"type": "string"},
#                     "further_steps": {"type": "string"},
#                     "business_impact": {"type": "string"},
#                 },
#                 "required": ["ai_summary", "required_precautions", "shopfloor_impact", "further_steps", "business_impact"]
#             }

#         # 4. Configure and Call the Model 
#         response = client.models.generate_content(
#             model='gemini-2.5-flash',
#             contents=[prompt, img],
#             config=types.GenerateContentConfig(
#                 response_mime_type="application/json", 
#                 response_schema=response_schema
#             )
#         )
        
#         # 5. Return the parsed JSON object
#         return json.loads(response.text)

#     except Exception as e:
#         print(f"Gemini API Error: {e}")
#         return {
#             "ai_summary": "AI Analysis failed due to API error. Check key or network connection.",
#             "required_precautions": "N/A",
#             "shopfloor_impact": "N/A",
#             "further_steps": "N/A",
#             "business_impact": "N/A"
#         }
























































































































































































































































# # gemini_service.py chat gpt codes and other codes first section is linked with this code
# # from google.generativeai import genai
# from google import generativeai

# # from google import genai
# # from google.generativeai import types

# from google.generativeai import types
# import google.generativeai as genai





# from PIL import Image
# import os
# import json
# from dotenv import load_dotenv

# # Load API key from .env file
# load_dotenv()
# API_KEY = os.getenv("GOOGLE_API_KEY")

# if not API_KEY:
#     raise ValueError("GOOGLE_API_KEY not found. Please set it in your .env file.")

# # Configure the Gemini API
# genai.configure(api_key=API_KEY)

# def get_gemini_analysis(image_path: str, defect_report: dict) -> dict:
#     """
#     Analyzes the image and the generated defect report using Gemini 2.5 Flash
#     to provide advanced insights using conditional, professional prompts based on part type.
#     """
#     try:
#         img = Image.open(image_path)
        
#         defect_status = defect_report.get('overall_flag', 'UNKNOWN')
#         defect_details = defect_report.get('feedback_text', 'No defects detected.')
#         part_type_key = defect_report.get('part_type', 'profile').upper()
#         part_display_name = 'Aluminum Billet' if part_type_key == 'BILLET' else 'Extruded Aluminum Profile'

#         # --- PROMPT LOGIC ---
#         if defect_status == 'PASS':
#             prompt = (
#                 f"Based on the image uploaded, the part (Type: {part_display_name}) quality is confirmed to be satisfactory, "
#                 "with no surface defects detected. No further analysis is required for this component."
#             )
#             response_schema = {
#                 "type": "object",
#                 "properties": {
#                     "ai_summary": {"type": "string"},
#                     "required_precautions": {"type": "string"},
#                     "shopfloor_impact": {"type": "string"},
#                     "further_steps": {"type": "string"},
#                     "business_impact": {"type": "string"}
#                 },
#                 "required": [
#                     "ai_summary", 
#                     "required_precautions", 
#                     "shopfloor_impact", 
#                     "further_steps", 
#                     "business_impact"
#                 ]
#             }
#         else:
#             analysis_focus = (
#                 "Based on the image uploaded, analyze the defect in terms of scratches "
#                 "and its effect and impact on the overall component value and factory operations."
#             )

#             if part_type_key == 'BILLET':
#                 precautions_prompt = (
#                     "Based on the image uploaded, the damage is SEVERE. Issue a high-priority safety alert. "
#                     "Advise immediate quarantine due to the high risk of structural failure during the Hot Billet Extrusion process. "
#                     "Advise mandatory logging for regulatory compliance."
#                 )
#                 impact_prompt = (
#                     "Based on the image uploaded, detail the precise risk of equipment damage and potential for personnel injury "
#                     "during the Hot Billet Extrusion process if this part is used."
#                 )
#             else:
#                 precautions_prompt = (
#                     f"Based on the image uploaded, state specific safety measures when handling this {part_display_name} "
#                     "to prevent operator injury and avoid contamination."
#                 )
#                 impact_prompt = (
#                     "Based on the image uploaded, analyze the risk of personnel injury and operational impact "
#                     "if this part is used or mishandled during assembly."
#                 )

#             prompt = f"""
#             Analyze the provided industrial part image (Type: {part_display_name}) and the defect status below.
#             Overall Flag: {defect_status}
#             Analysis Details: {defect_details}

#             Provide a detailed AI report structured as JSON:
#             1. AI Summary
#             2. Required Precautions
#             3. Shopfloor Impact
#             4. Further Steps
#             5. Business Computing Impact
#             """

#             response_schema = {
#                 "type": "object",
#                 "properties": {
#                     "ai_summary": {"type": "string"},
#                     "required_precautions": {"type": "string"},
#                     "shopfloor_impact": {"type": "string"},
#                     "further_steps": {"type": "string"},
#                     "business_impact": {"type": "string"}
#                 },
#                 "required": [
#                     "ai_summary", 
#                     "required_precautions", 
#                     "shopfloor_impact", 
#                     "further_steps", 
#                     "business_impact"
#                 ]
#             }

#         # ✅ Correct model invocation
#         model = genai.GenerativeModel("gemini-2.5-flash")
#         response = model.generate_content(
#             [prompt, img],
#             generation_config=genai.GenerationConfig(
#                 response_mime_type="application/json",
#                 response_schema=response_schema
#             )
#         )

#         return json.loads(response.text)

#     except Exception as e:
#         print(f"Gemini API Error: {e}")
#         return {
#             "ai_summary": "AI Analysis failed due to API error. Check key or network connection.",
#             "required_precautions": "N/A",
#             "shopfloor_impact": "N/A",
#             "further_steps": "N/A",
#             "business_impact": "N/A"
#         }

























































# gemini_service.py 
from google import genai
from google.genai import types
from PIL import Image
import os
import json 
from dotenv import load_dotenv 

# Load API key from .env file
load_dotenv()
API_KEY = os.getenv("GOOGLE_API_KEY")

if not API_KEY:
    raise ValueError("GOOGLE_API_KEY not found. Please set it in your .env file.")

def get_gemini_analysis(image_path: str, defect_report: dict) -> dict:
    """
    Analyzes the image and the generated defect report using Gemini 2.5 Flash
    to provide advanced insights using conditional, professional prompts based on part type.
    """
    try:
        client = genai.Client()
        img = Image.open(image_path)
        
        defect_status = defect_report.get('overall_flag', 'UNKNOWN')
        defect_details = defect_report.get('feedback_text', 'No defects detected.')
        
        # CRITICAL: Retrieve the part_type passed from crew_workflow.py (profile or billet)
        part_type_key = defect_report.get('part_type', 'profile').upper()
        
        # Define the display name for the report/prompt
        if part_type_key == 'BILLET':
            part_display_name = 'Aluminum Billet'
        else:
            # Correcting 'profile' to 'Aluminum Profile' display name
            part_display_name = 'Extruded Aluminum Profile'
            
        # --- PROMPT LOGIC ---
        
        if defect_status == 'PASS':
            # Simplified prompt for PASS status
            prompt = (
                f"Based on the image uploaded, the part (Type: {part_display_name}) quality is confirmed to be satisfactory, "
                "with no surface defects detected. No further analysis is required for this component."
            )
            # Use a simpler schema for PASS to ensure quick response
            response_schema = {
                "type": "object",
                "properties": {
                    "ai_summary": {"type": "string"},
                    "required_precautions": {"type": "string", "default": "None. Standard operating procedures apply."},
                    "shopfloor_impact": {"type": "string", "default": "No negative impact. Safe for further processing."},
                    "further_steps": {"type": "string", "default": "Release part for next stage/inventory."},
                    "business_impact": {"type": "string", "default": "No impact; part meets quality standards."}
                },
                "required": ["ai_summary", "required_precautions", "shopfloor_impact", "further_steps", "business_impact"]
            }
        else:
            # --- CONDITIONAL FAIL PROMPTS ---
            
            # 5. Business Computing prompt (Focus on Scratches/Effects)
            analysis_focus = "Based on the image uploaded, analyze the defect in terms of scratches and its effect and impact on the overall component value and factory operations."

            if part_type_key == 'BILLET':
                # Billet Safety (High-Impact, Professional Risk Management)
                precautions_prompt = (
                    "Based on the image uploaded, the damage is SEVERE. **Issue a high-priority safety alert.** "
                    "The response must use professional language to advise immediate quarantine due to the high risk of structural failure "
                    "during the Hot Billet Extrusion process. Advise mandatory logging for regulatory compliance."
                )
                impact_prompt = (
                    "Based on the image uploaded, detail the precise risk of equipment damage and **potential for severe personnel injury** "
                    "during the Hot Billet Extrusion process if this part is used. Emphasize the importance of adherence to safety standards."
                )
                
            else: # Aluminum PROFILE (Long Extruded Structure)
                # Profile Safety (Focus on Worker Injury and Operational Risk)
                precautions_prompt = (
                    f"Based on the image uploaded, state specific safety measures to be taken immediately when handling this {part_display_name} "
                    "to prevent injury to the operator (e.g., sharp edges from defects) and avoid further contamination."
                )
                impact_prompt = (
                    "Based on the image uploaded, analyze the risk of **personnel injury** (e.g., cuts from sharp defect edges, handling accidents due to material instability) and operational impact "
                    "if this part is used or mishandled during subsequent assembly stages."
                )

            # --- Main Prompt Assembly for FAIL Status ---
            prompt = f"""
            Analyze the provided industrial part image (Type: {part_display_name}) and the defect status below.
            
            --- DETECTED STATUS ---
            Overall Flag: {defect_status}
            Analysis Details: {defect_details}
            ---
            
            Provide a detailed AI report structured as JSON, ensuring each point is covered and starts with a phrase like 'Based on the image uploaded...':
            1. **AI Summary:** Based on the image uploaded, briefly summarize the analysis and identify the primary defect type.
            2. **Required Precautions:** {precautions_prompt}
            3. **Shopfloor Impact:** {impact_prompt}
            4. **Further Steps:** Based on the image uploaded, suggest what non-destructive testing (NDT) or manual rework steps should be performed next.
            5. **Business Computing Impact:** {analysis_focus}
            """
            
            # Define the required comprehensive schema for FAIL (same structure)
            response_schema = {
                "type": "object",
                "properties": {
                    "ai_summary": {"type": "string"},
                    "required_precautions": {"type": "string"},
                    "shopfloor_impact": {"type": "string"},
                    "further_steps": {"type": "string"},
                    "business_impact": {"type": "string"},
                },
                "required": ["ai_summary", "required_precautions", "shopfloor_impact", "further_steps", "business_impact"]
            }

        # 4. Configure and Call the Model 
        response = client.models.generate_content(
            model='gemini-2.5-flash', # Using Flash for speed/quota safety
            contents=[prompt, img],
            config=types.GenerateContentConfig(
                response_mime_type="application/json", 
                response_schema=response_schema
            )
        )
        
        # 5. Return the parsed JSON object
        return json.loads(response.text)

    except Exception as e:
        print(f"Gemini API Error: {e}")
        return {
            "ai_summary": "AI Analysis failed due to API error. Check key or network connection.",
            "required_precautions": "N/A",
            "shopfloor_impact": "N/A",
            "further_steps": "N/A",
            "business_impact": "N/A"
        }