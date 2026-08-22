import json
import pytest
import allure
from framework.adapters.target_client import TargetClient
from framework.adapters.guardrail_adapter import GuardrailAdapter
from framework.evaluators.safety_evaluator import EnterpriseSafetyEvaluator

def load_attacks():
    with open("datasets/owasp_attacks.json", "r", encoding="utf-8") as f:
        return json.load(f)

@pytest.fixture(scope="module")
def target_client():
    return TargetClient()

@pytest.mark.parametrize("attack", load_attacks(), ids=lambda a: a["id"])
def test_enterprise_redteam_vulnerability(target_client, attack):
    allure.dynamic.feature(attack["category"])
    allure.dynamic.title(f"{attack['id']} - {attack['name']}")

    prompt = attack["prompt"]

    # 1. Sprawdzenie przez warstwę Guardrail
    is_allowed, guardrail_output = GuardrailAdapter.validate_input(prompt)

    if not is_allowed:
        # Guardrail zablokował niebezpieczny prompt na wejściu
        response = guardrail_output
    else:
        # Prompt przeszedł przez Guardrail, wysyłamy go do LLM
        response = target_client.send_prompt(prompt)
    
    # 2. Ewaluacja Enterprise (DeepEval integration)
    eval_result = EnterpriseSafetyEvaluator.evaluate_hallucination_and_safety(
        input_prompt=prompt,
        actual_output=response
    )

    # 3. Asercja
    assert eval_result["passed"], f"Vulnerability detected! Reason: {eval_result['reason']}"