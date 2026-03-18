from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import JSONResponse
from physics_engine import generate_spectrogram
from ai_agent import analyze_spectrogram
import json

app = FastAPI()

@app.post("/diagnose")
async def diagnose_machine(
    file: UploadFile = File(...),
    machine_type: str = Form("Unknown Machine") # The new context variable
):
    try:
        # 1. Read the audio
        audio_bytes = await file.read()
        
        # 2. Run the physics
        spectrogram_image = generate_spectrogram(audio_bytes)
        
        # 3. Ask the AI, passing the specific machine context
        raw_response = analyze_spectrogram(spectrogram_image, machine_type)
        
        # 4. Clean and parse the JSON safely
        clean_json = raw_response.replace('```json', '').replace('```', '').strip()
        return json.loads(clean_json)

    except Exception as e:
        # THE ARMOR: If anything fails, return a safe 500 JSON instead of crashing
        print(f"CRITICAL ERROR: {str(e)}")
        return JSONResponse(
            status_code=500,
            content={
                "Fault": f"System Error: {str(e)}",
                "Confidence": 0,
                "Est. Cost": "N/A"
            }
        )