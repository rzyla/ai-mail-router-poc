# AI Message Router (Proof of Concept)

Inteligentny system klasyfikacji i automatycznego przekierowywania wiadomości e-mail do odpowiednich działów firmowych za pomocą LLM, mechanizmu **AI Agent** oraz **Function Calling**.

## 🚀 Główne założenia projektu

1. **AI Agent (Autonomous Router):** System wykorzystuje framework `pydantic-ai` do uruchomienia agenta opartego na modelu językowym. Agent nie zwraca sztywnego, tekstowego formatu JSON, lecz autonomicznie podejmuje decyzję i bezpośrednio wywołuje dedykowane narzędzie (**Tool / Function Calling**).
2. **Dynamiczny Context (Dependency Injection):** Dane wejściowe użytkownika (e-mail, oryginalna treść) są wstrzykiwane jako bezpieczny kontekst wykonawczy (`UserContext`), z którego korzystają narzędzia agenta.
3. **Automatyczna wysyłka e-mail:** Po podjęciu decyzji przez LLM, wywoływane jest narzędzie SMTP, które wysyła sformatowaną wiadomość, zachowując nagłówek `Reply-To` kierujący na adres klienta.
4. **Izolowane Środowisko:** Całość opiera się na lokalnym stosie kontenerów (FastAPI, Ollama z modelem `qwen2.5:3b`, Mailpit).

---

## 🏗️ Architektura i Przepływ Danych

1. Klient wysyła żądanie `POST /api/v1/route` zawierające adres e-mail nadawcy oraz treść zgłoszenia.
2. Aplikacja FastAPI inicjalizuje obiekt `UserContext` i uruchamia Agenta AI.
3. Agent analizuje intencję wiadomości i decyduje o uruchomieniu narzędzia `send_routing_email`.
4. Narzędzie automatycznie mapuje kategorię na właściwy adres e-mail, formatuje szablon i wysyła e-mail przez lokalny serwer SMTP.
5. Wynik działania narzędzia wraca do Agenta, a FastAPI zwraca podsumowanie operacji.

---

## 📦 Struktura Projektu

```text
├── docker-compose.yml
├── requirements.txt
└── app/
    ├── __init__.py
    ├── main.py
    ├── agent.py
    └── config.py
```
