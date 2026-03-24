import requests
import json
import time


class Executor:
    def __init__(self, base_url):
        self.base_url = base_url

    def execute_test(self, endpoint, test_input):
        url = self.base_url + endpoint

        try:
            start_time = time.time()

            response = requests.post(
                url,
                json=test_input,
                timeout=5
            )

            end_time = time.time()

            return {
                "input": test_input,
                "status_code": response.status_code,
                "response": response.text,
                "time_taken": round(end_time - start_time, 3),
                "error": None
            }

        except Exception as e:
            return {
                "input": test_input,
                "status_code": None,
                "response": None,
                "time_taken": None,
                "error": str(e)
            }


if __name__ == "__main__":
    executor = Executor("http://127.0.0.1:8000")

    test_cases = [
        {"a": 10, "b": 0},
        {"a": "ten", "b": 5},
        {"a": None, "b": 5}
    ]

    for test in test_cases:
        result = executor.execute_test("/divide", test)
        print(json.dumps(result, indent=2))
