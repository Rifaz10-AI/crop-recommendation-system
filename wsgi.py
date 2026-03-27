import sys
import os

# Ensure the backend folder is registered as the root Python module starting point 
# so internal imports (like "from models.predict ...") don't break when run globally.
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), 'backend')))

from backend.app import app

if __name__ == "__main__":
    app.run()
