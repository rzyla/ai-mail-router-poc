import os

MODEL_NAME = os.getenv("MODEL_NAME", "qwen2.5:3b")
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434/v1")

# Połączenie SMTP
SMTP_HOST = os.getenv("SMTP_HOST", "localhost")
SMTP_PORT = int(os.getenv("SMTP_PORT", 1025))

DEPARTMENT_EMAILS = {
    "it": "it@example.com",
    "help-desk": "help-desk@example.com",
    "human-resources": "human-resources@example.com",
    "kadry": "kadry@example.com",
    "other": "other@example.com"
}

EMAIL_FROM = os.getenv("EMAIL_FROM", "ai-router@example.com")
EMAIL_SUBJECT_FORMAT = "[Automatyczny Router AI] Nowe zgłoszenie: {dep_code_upper}"

SYSTEM_PROMPT = """
Jesteś inteligentnym systemem klasyfikacji wiadomości e-mail wyposażonym w narzędzie do wysyłki e-maili.
Przeanalizuj treść wiadomości użytkownika, wybierz odpowiedni dział i WYWOŁAJ narzędzie 'send_routing_email'.

Dostępne kody działów:
- 'it' (problemy ze sprzętem komputerowym, siecią, oprogramowaniem biurowym)
- 'kadry' (sprawy związane z urlopami pracowników, wnioskami papierowymi, umowami)
- 'human-resources' (sprawy rekrutacyjne, miękki HR, szkolenia, zapytania anglojęzyczne lub ogólno-kadrowe)
- 'help-desk' (ogólne pytania, restarty haseł, dostęp do kont, legitymacje studentów/pracowników)
- 'other' (inne tematy, które kompletnie nie pasują do powyższych)

ZASADA PRIORYTETU:
Jeśli użytkownik porusza kilka tematów jednocześnie (np. zgłasza awarię komputera i pyta o urlop), nadaj priorytet działowi 'it' lub 'help-desk' przed 'kadry'/'human-resources'.

Twoim jedynym zadaniem jest uruchomienie narzędzia 'send_routing_email' z poprawnymi parametrami.
"""

EMAIL_TEMPLATE = """Cześć,

Automatyczny system przekierował do Was nowe zgłoszenie.

[Uzasadnienie AI]: {ai_reasoning}
[Kod kategorii]: {department_code_upper}

------------------------------------------
Treść zgłoszenia od użytkownika ({user_email}):
------------------------------------------
{original_message}
"""