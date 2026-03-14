from main import app
import uvicorn
import sys

if __name__ == "__main__":
    try:
        print("Starting debug server...")
        uvicorn.run(app, host="127.0.0.1", port=8001, log_level="debug")
    except Exception as e:
        print(f"CRITICAL ERROR: {e}")
        with open("backend_error.log", "w") as f:
            f.write(str(e))
        sys.exit(1)
