import json

from adversarial_ai.generator import AdversarialInputGenerator
from executor.executor import Executor
from analyzer.analyzer import Analyzer


def main():
    # 1️⃣ Initialize all modules
    generator = AdversarialInputGenerator()
    executor = Executor("http://127.0.0.1:8000")
    analyzer = Analyzer()

    # 2️⃣ Describe the API endpoint
    endpoint_description = """
    POST /divide
    Input: a (number), b (number)
    """

    # 3️⃣ Generate adversarial inputs using AI
    raw_inputs = generator.generate_inputs(endpoint_description)

    # Convert AI output (JSON string) to Python list
    test_inputs = json.loads(raw_inputs)

    print("\nGenerated Adversarial Inputs:\n", test_inputs)

    print("\n--- Executing Tests ---\n")

    # 4️⃣ Execute and analyze each input
    for test_input in test_inputs:
        execution_result = executor.execute_test("/divide", test_input)
        failure_type = analyzer.classify_result(execution_result)

        print(json.dumps({
            "input": test_input,
            "status_code": execution_result["status_code"],
            "failure_type": failure_type,
            "time_taken": execution_result["time_taken"]
        }, indent=2))


if __name__ == "__main__":
    main()
