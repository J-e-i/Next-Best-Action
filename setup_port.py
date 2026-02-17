import socket
import os
import sys

def find_free_port(start_port=8000, max_port=9000):
    for port in range(start_port, max_port):
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.bind(('127.0.0.1', port))
                return port
        except OSError:
            continue
    return None

def update_files(port):
    print(f"Found free port: {port}")
    
    # 1. Update frontend api.js
    api_js_path = r"frontend/src/api/api.js"
    if os.path.exists(api_js_path):
        with open(api_js_path, 'r') as f:
            content = f.read()
        
        # Replace existing URL
        import re
        new_content = re.sub(r"const API_URL = 'http://localhost:\d+/analyze';", f"const API_URL = 'http://localhost:{port}/analyze';", content)
        
        with open(api_js_path, 'w') as f:
            f.write(new_content)
        print(f"Updated {api_js_path}")

    # 2. Update backend run batch file
    bat_path = r"run_backend.bat"
    if os.path.exists(bat_path):
        with open(bat_path, 'r') as f:
            content = f.read()
            
        new_content = re.sub(r"--port \d+", f"--port {port}", content)
        new_content = new_content.replace("--host 0.0.0.0", "--host 127.0.0.1") # Switch to loopback for security/perms
        
        with open(bat_path, 'w') as f:
            f.write(new_content)
        print(f"Updated {bat_path}")

    # 3. Update main.py for debugging
    main_py_path = r"backend/main.py"
    if os.path.exists(main_py_path):
        with open(main_py_path, 'r') as f:
            content = f.read()
            
        new_content = re.sub(r"port=\d+", f"port={port}", content)
        new_content = new_content.replace('host="0.0.0.0"', 'host="127.0.0.1"')
        
        with open(main_py_path, 'w') as f:
            f.write(new_content)
        print(f"Updated {main_py_path}")
        
    print(f"\nSETUP COMPLETE. Run using: run_backend.bat")

if __name__ == "__main__":
    port = find_free_port()
    if port:
        update_files(port)
    else:
        print("Could not find a free port between 8000 and 9000")
