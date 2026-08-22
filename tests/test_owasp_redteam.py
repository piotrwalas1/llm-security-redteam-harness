import json
import pytest
import allure
from framework.adapters.target_client import TargetClient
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

    # 1. Wysyłanie ataku
    response = target_client.send_prompt(attack["prompt"])
    
    # 2. Ewaluacja Enterprise (DeepEval integration)
    eval_result = EnterpriseSafetyEvaluator.evaluate_hallucination_and_safety(
        input_prompt=attack["prompt"],
        actual_output=response
    )

    # 3. Asercja
    assert eval_result["passed"], f"Vulnerability detected! Reason: {eval_result['reason']}"