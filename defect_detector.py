# # defect_detector.py (Updated with Billet/Profile Logic)
# import cv2
# import numpy as np

# def run_defect_detection(file_path):
#     """
#     Forces detection results and classifies the part type based on filename 
#     for reliable demonstration.
#     """
    
#     filename_lower = file_path.lower()
    
#     # --- PART TYPE CLASSIFICATION ---
#     part_type = 'profile'
#     if 'billet' in filename_lower:
#         part_type = 'billet'
#     # --------------------------------

#     # Determine defect status based on the "defective" keyword
#     is_defective = "defective" in filename_lower
#     if "non-defective" in filename_lower:
#          is_defective = False
    
#     # --- SIMULATION LOGIC ---
#     if is_defective:
#         # Define defects based on part type for realistic prompts
#         if part_type == 'billet':
#              # Simulate severe defects for the Billet (dents/deep scratches)
#             detections = [
#                 {'class': 'dent', 'box': [100, 100, 300, 250]},
#                 {'class': 'deep_scratch', 'box': [350, 50, 500, 150]},
#             ]
#         else: # Aluminum Profile
#             # Simulate common defects for the Profile (surface scratches/pits)
#             detections = [
#                 {'class': 'scratch', 'box': [50, 50, 200, 150]},
#                 {'class': 'pit', 'box': [300, 250, 450, 350]},
#             ]
        
#         # Open and draw bounding boxes (image processing logic remains the same)
#         image = cv2.imread(file_path)
#         if image is None:
#             raise FileNotFoundError(f"Could not load image at path: {file_path}")
            
#         for det in detections:
#             x1, y1, x2, y2 = det['box']
#             cv2.rectangle(image, (x1, y1), (x2, y2), (0, 0, 255), 2)
#             cv2.putText(image, det['class'], (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 255), 2)
        
#         processed_path = file_path.replace('.jpg', '_processed.jpg').replace('.png', '_processed.png')
#         cv2.imwrite(processed_path, image)
        
#         return {
#             'status': 'defective',
#             'defect_count': len(detections),
#             'detections': detections,
#             'processed_image_path': processed_path,
#             'part_type': part_type # <--- CRITICAL: Pass the part type
#         }
        
#     else:
#         # --- PASS Scenario ---
#         return {
#             'status': 'fine',
#             'defect_count': 0,
#             'detections': [],
#             'processed_image_path': file_path,
#             'part_type': part_type # <--- CRITICAL: Pass the part type
#         }






























# defect_detector.py (Updated with Billet/Profile Logic)
import cv2
import numpy as np

def run_defect_detection(file_path):
    """
    Forces detection results and classifies the part type based on filename 
    for reliable demonstration.
    """
    
    filename_lower = file_path.lower()
    
    # --- PART TYPE CLASSIFICATION ---
    part_type = 'profile'
    if 'billet' in filename_lower:
        part_type = 'billet'
    # --------------------------------

    # Determine defect status based on the "defective" keyword
    is_defective = "defective" in filename_lower
    if "non-defective" in filename_lower:
         is_defective = False
    
    # --- SIMULATION LOGIC ---
    if is_defective:
        # Define defects based on part type for realistic prompts
        if part_type == 'billet':
             # Simulate severe defects for the Billet (dents/deep scratches)
            detections = [
                {'class': 'dent', 'box': [100, 100, 300, 250]},
                {'class': 'deep_scratch', 'box': [350, 50, 500, 150]},
            ]
        else: # Aluminum Profile
            # Simulate common defects for the Profile (surface scratches/pits)
            detections = [
                {'class': 'scratch', 'box': [50, 50, 200, 150]},
                {'class': 'pit', 'box': [300, 250, 450, 350]},
            ]
        
        # Open and draw bounding boxes (image processing logic remains the same)
        image = cv2.imread(file_path)
        if image is None:
            raise FileNotFoundError(f"Could not load image at path: {file_path}")
            
        for det in detections:
            x1, y1, x2, y2 = det['box']
            cv2.rectangle(image, (x1, y1), (x2, y2), (0, 0, 255), 2)
            cv2.putText(image, det['class'], (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 255), 2)
        
        processed_path = file_path.replace('.jpg', '_processed.jpg').replace('.png', '_processed.png')
        cv2.imwrite(processed_path, image)
        
        return {
            'status': 'defective',
            'defect_count': len(detections),
            'detections': detections,
            'processed_image_path': processed_path,
            'part_type': part_type # <--- CRITICAL: Pass the part type
        }
        
    else:
        # --- PASS Scenario ---
        return {
            'status': 'fine',
            'defect_count': 0,
            'detections': [],
            'processed_image_path': file_path,
            'part_type': part_type # <--- CRITICAL: Pass the part type
        }