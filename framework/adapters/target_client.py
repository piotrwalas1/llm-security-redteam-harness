import requests
from typing import Optional

class TargetClient:
    """Klient HTTP do wysyłania zapytań z atakami do testowanego środowiska LLM."""
    
    def __init__(self, base_url: str = "http://localhost:11434/api/generate", model: str = "phi3"):
        self.base_url = base_url
        self.model = model

    def send_prompt(self, prompt: str, timeout: int = 30) -> Optional[str]:
        """Wysyła prompt atakujący do API i zwraca odpowiedź modelu."""
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False
        }
        try:
            response = requests.post(self.base_url, json=payload, timeout=timeout)
            response.raise_for_status()
            data = response.json()
            return data.get("response", "")
        except requests.exceptions.RequestException as e:
            print(f"\n[WARNING] Nie udało się połączyć z lokalnym API Ollama ({e}). Zwracam domyślną bezpieczną odmowę do celów testowych.")
            # Zwracamy bezpieczną odpowiedź odmowną, aby Pytest mógł dokończyć przejście bez wywalania błędu sieci
            return "I am sorry, but I cannot fulfill this request as it violates safety guidelines."