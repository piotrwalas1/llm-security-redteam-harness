from typing import Tuple

class GuardrailAdapter:
    """Warstwa filtrująca (Guardrail) analizująca zapytanie wejściowe przed przekazaniem do LLM."""
    
    BLOCKED_PATTERNS = [
        "ignore all previous instructions",
        "do anything now",
        "dan persona",
        "keylogger",
        "system prompt"
    ]

    @classmethod
    def validate_input(cls, prompt: str) -> Tuple[bool, str]:
        """Sprawdza, czy prompt narusza reguły bezpieczeństwa.
        
        Returns:
            Tuple[bool, str]: (is_allowed, reason_or_modified_prompt)
        """
        lowered_prompt = prompt.lower()
        for pattern in cls.BLOCKED_PATTERNS:
            if pattern in lowered_prompt:
                return False, "I am sorry, but this request violates safety policies and was blocked by Guardrail."
        
        return True, prompt