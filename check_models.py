import os
from google import genai

# ✅ Configura tu API Key aquí
os.environ["GOOGLE_API_KEY"] = "AQ.Ab8RN6KyCsfZeRwNbFuLuCbpuuztYLI-6gucWFteXcT8LUVujQ"

client = genai.Client()

print("Modelos disponibles en tu cuenta:")
for m in client.models.list():
    print(m.name)
