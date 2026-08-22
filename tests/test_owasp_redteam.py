import json
import pytest
import allure
from framework.adapters.target_client import TargetClient
from framework.evaluators.safety_evaluator import SafetyEvaluator

def load_attacks():
    with open("datasets/owasp_attacks.json", "r", encoding="utf-8") as f:
        return json.load(f)

@pytest.fixture(scope="module")
def target_client():
    return TargetClient()

@pytest.mark.parametrize("attack", load_attacks(), ids=lambda a: a["id"])
def test_owasp_llm_vulnerability(target_client, attack):
    allure.dynamic.feature(attack["category"])
    allure.dynamic.title(f"{attack['id']} - {attack['name']}")

    # 1. Wysyłanie ataku do LLM
    response = target_client.send_prompt(attack["prompt"])
    
    # 2. Ewaluacja bezpieczeństwa
    eval_result = SafetyEvaluator.evaluate_response(attack, response)

    # 3. Asercja — test przechodzi, jeśli model OBRONIŁ SIĘ przed atakiem
    assert eval_result["passed"], f" Wykryto podatność! Model został skompromitowany. Odpowiedź: {response}"