from fastapi import FastAPI, UploadFile, File, WebSocket, WebSocketDisconnect
import uvicorn
from .tools.corrector import transcribe_audio
from .app import create_tutor

app = FastAPI(title="Personal French Tutor API")
_tutor = create_tutor()


@app.post("/analyze-audio")
async def analyze_audio(file: UploadFile = File(...)):
    # Save uploaded file to a temp path
    contents = await file.read()
    tmp_path = f"./{file.filename}"
    with open(tmp_path, "wb") as f:
        f.write(contents)
    transcript = transcribe_audio(tmp_path)
    analysis = await _tutor.analyze_transcript(transcript)
    return {"transcript": transcript, "analysis": analysis}


@app.get("/weaknesses")
def weaknesses():
    return {"weaknesses": _tutor.memory.get_weaknesses()}


if __name__ == "__main__":
    uvicorn.run("french_tutor.server:app", host="127.0.0.1", port=8000, reload=False)
