class Analyzer:
    def classify_result(self, execution_result):
        """
        Classifies the execution result into a failure category.
        """

        # If there was a connection or runtime error
        if execution_result["error"] is not None:
            return "Network / Execution Error"

        status_code = execution_result["status_code"]

        # Server crashed
        if status_code == 500:
            return "Runtime Crash"

        # Input validation failed
        if status_code == 422:
            return "Validation Error"

        # Request succeeded
        if status_code == 200:
            return "Success"

        # Any other unexpected response
        return "Unknown Failure"


if __name__ == "__main__":
    analyzer = Analyzer()

    sample_results = [
        {"status_code": 500, "error": None},
        {"status_code": 422, "error": None},
        {"status_code": None, "error": "Connection refused"},
        {"status_code": 200, "error": None},
    ]

    for result in sample_results:
        print(analyzer.classify_result(result))
