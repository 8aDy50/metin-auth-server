from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# دي قائمة المفاتيح اللي هتكون "صالحة" (ممكن تزود براحتك)
VALID_KEYS = ["MH-12345", "MH-67890"]

class AuthRequest(BaseModel):
    key: str

@app.post("/verify")
async def verify(request: AuthRequest):
    if request.key in VALID_KEYS:
        return {"status": "success", "message": "تم التفعيل!"}
    else:
        raise HTTPException(status_code=403, detail="مفتاح خاطئ")