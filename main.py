import uvicorn
import runtime  # noqa: F401  # starts posture loop thread
import api_server


if __name__ == "__main__":
    print("Starting backend...")
    uvicorn.run("api_server:app", host="0.0.0.0", port=8000)

