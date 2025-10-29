# utils.py
import uuid
import os

def generate_unique_filename(original_filename):
    """Generates a unique filename for saving uploads."""
    name, ext = os.path.splitext(original_filename)
    return str(uuid.uuid4()) + ext

# You can add other utility functions here later, like image path converters.