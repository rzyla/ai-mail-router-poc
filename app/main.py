from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr
from app.agent import router_agent, UserContext
from app.config import DEPARTMENT_EMAILS

departments_desc = "\n".join([f"* **{k}** -> {v}" for k, v in DEPARTMENT_EMAILS.items()])

app = FastAPI(
    title="AI Message Router API",
    description=f"Proof of Concept for an Intelligent Message Classification System.\n\n{departments_desc}",
    version="1.0.0",
    docs_url="/api/v1/docs",
    openapi_url="/api/v1/openapi.json"
)

class MessageRequest(BaseModel):
    email: EmailStr
    message: str

    class Config:
        json_schema_extra = {
            "example": {
                "email": "jan.nowak@example.com",
                "message": "Dzień dobry, mój komputer się zepsuł i nie mogę zalogować się do systemu."
            }
        }

@app.get("/")
async def root():
    return {"status": "online"}

@app.post("/api/v1/route")
async def route_message(request: MessageRequest):
    try:
        context = UserContext(user_email=request.email, original_message=request.message)
        
        result = await router_agent.run(
            user_prompt=f"Przekieruj tę wiadomość: {request.message}",
            deps=context
        )
        
        return {
            "status": "processed",
            "sender": request.email,
            "agent_output": result.data
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=500, 
            detail=f"Message processing error: {str(e)}"
        )