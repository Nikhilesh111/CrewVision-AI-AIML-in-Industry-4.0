# # defect_formatter.py

# def format_defect_results(detection_results):
#     """
#     Takes raw detection results and generates the final, user-facing feedback.
#     """
    
#     status = detection_results['status']
#     defect_count = detection_results['defect_count']
    
#     if status == 'fine':
#         feedback = "Part is Fine. No surface defects detected. Safe to use."
#         overall_flag = 'PASS'
#     else:
#         # Create a count of different defect types
#         defect_types = {}
#         for det in detection_results['detections']:
#             defect_types[det['class']] = defect_types.get(det['class'], 0) + 1

#         details = ", ".join([f"{count} {type}(s)" for type, count in defect_types.items()])
        
#         feedback = (
#             f"Defects Detected! The part has {defect_count} surface flaws.\n"
#             f"Details: {details}.\n"
#             f"Manual inspection and rework required."
#         )
#         overall_flag = 'FAIL'
        
#     return {
#         'overall_flag': overall_flag,
#         'defect_count': defect_count,
#         'feedback_text': feedback,
#         'raw_detections': detection_results['detections']
#     }

























# defect_formatter.py

def format_defect_results(detection_results):
    """
    Takes raw detection results and generates the final, user-facing feedback.
    """
    
    status = detection_results['status']
    defect_count = detection_results['defect_count']
    
    if status == 'fine':
        feedback = "Part is Fine. No surface defects detected. Safe to use."
        overall_flag = 'PASS'
    else:
        # Create a count of different defect types
        defect_types = {}
        for det in detection_results['detections']:
            defect_types[det['class']] = defect_types.get(det['class'], 0) + 1

        details = ", ".join([f"{count} {type}(s)" for type, count in defect_types.items()])
        
        feedback = (
            f"Defects Detected! The part has {defect_count} surface flaws.\n"
            f"Details: {details}.\n"
            f"Manual inspection and rework required."
        )
        overall_flag = 'FAIL'
        
    return {
        'overall_flag': overall_flag,
        'defect_count': defect_count,
        'feedback_text': feedback,
        'raw_detections': detection_results['detections']
    }