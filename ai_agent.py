import os
from google import genai
from google.genai import types

def analyze_spectrogram(image_bytes, machine_type: str):

    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    prompt = f"""
    You are an expert mechanical diagnostic AI analyzing a Mel-spectrogram of a machine's acoustic signature.
    
    TARGET MACHINE: {machine_type}
    
    RULES:
    1. Base your diagnosis strictly on the expected acoustic behavior of a {machine_type}.
    2. If the spectrogram shows mostly solid, horizontal bands (consistent humming typical for this machine), it is healthy. 
    3. If you see vertical spikes, chaotic static, or extreme high-frequency noise not native to a {machine_type}, identify the mechanical fault.
    
    If healthy, set Fault to "Normal Operation", Confidence to 95, and Est_Cost to 0.
    
    Return strictly valid JSON with these exact keys: "Fault", "Confidence", "Est_Cost". Do not include Markdown blocks.
    """
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=[
            types.Part.from_bytes(data=image_bytes.getvalue(), mime_type='image/png'),
            prompt
        ]
    )
    
    return response.text