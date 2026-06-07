import smtplib
from email.mime.text import MIMEText
from pydantic_ai import Agent, RunContext
from pydantic_ai.models.openai import OpenAIModel
from app.config import (
    MODEL_NAME, OLLAMA_URL, SMTP_HOST, SMTP_PORT, 
    DEPARTMENT_EMAILS, EMAIL_FROM, EMAIL_SUBJECT_FORMAT, 
    SYSTEM_PROMPT, EMAIL_TEMPLATE
)

ollama_model = OpenAIModel(
    model_name=MODEL_NAME,
    base_url=OLLAMA_URL,
    api_key="ollama-doesnt-need-a-key"
)

class UserContext:
    def __init__(self, user_email: str, original_message: str):
        self.user_email = user_email
        self.original_message = original_message

router_agent = Agent(
    model=ollama_model,
    system_prompt=SYSTEM_PROMPT,
    deps_type=UserContext
)

@router_agent.tool
def send_routing_email(
    ctx: RunContext[UserContext], 
    department_code: str, 
    ai_reasoning: str
) -> str:
    """
    Narzędzie do automatycznego wysyłania e-maila do odpowiedniego działu po podjęciu decyzji o klasyfikacji.
    
    :param department_code: Kod działu wybrany z listy: 'it', 'help-desk', 'human-resources', 'kadry', 'other'.
    :param ai_reasoning: Krótkie uzasadnienie wyboru działu.
    """
    dep_code = department_code.lower()
    target_email = DEPARTMENT_EMAILS.get(dep_code, DEPARTMENT_EMAILS["other"])
    
    email_content = EMAIL_TEMPLATE.format(
        ai_reasoning=ai_reasoning,
        department_code_upper=dep_code.upper(),
        user_email=ctx.deps.user_email,
        original_message=ctx.deps.original_message
    )

    dynamic_subject = EMAIL_SUBJECT_FORMAT.format(
        dep_code_upper=dep_code.upper()
    )

    msg = MIMEText(email_content, _charset="utf-8")
    msg["Subject"] = dynamic_subject
    msg["From"] = EMAIL_FROM         
    msg["To"] = target_email
    msg["Reply-To"] = ctx.deps.user_email

    try:
        with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
            server.send_message(msg)
        return f"Sukces: Wysłano do {dep_code} ({target_email})"
    except Exception as e:
        return f"Błąd SMTP: {str(e)}"