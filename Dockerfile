# 1. Use an official, lightweight Python Linux image
FROM python:3.11-slim

# 2. Install the system-level physics translators (FFmpeg)
RUN apt-get update && apt-get install -y ffmpeg libsndfile1

# 3. Create a working directory on the cloud server
WORKDIR /app

# 4. Copy your requirements list and install the Python libraries
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy all your Python scripts into the cloud server
COPY . .

# 6. Expose the port for the network traffic
EXPOSE 8000

# 7. The exact command to boot the engine
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]