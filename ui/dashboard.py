import sys
import os

# Add project root to Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
import json
import pandas as pd

from adversarial_ai.generator import AdversarialInputGenerator
from executor.executor import Executor
from analyzer.analyzer import Analyzer


st.set_page_config(page_title="AI Adversarial Testing", layout="wide")

st.title("🧨 AI That Breaks Software on Purpose")
st.write("This system generates adversarial inputs using AI and tests software robustness.")

# Initialize components
generator = AdversarialInputGenerator()
executor = Executor("http://127.0.0.1:8000")
analyzer = Analyzer()

endpoint_description = """
POST /divide
Input: a (number), b (number)
"""

if st.button("🚀 Run Adversarial Tests"):
    with st.spinner("Generating adversarial inputs and executing tests..."):
        raw_inputs = generator.generate_inputs(endpoint_description)
        test_inputs = json.loads(raw_inputs)

        results = []

        for test_input in test_inputs:
            execution_result = executor.execute_test("/divide", test_input)
            failure_type = analyzer.classify_result(execution_result)

            results.append({
                "Input": test_input,
                "Status Code": execution_result["status_code"],
                "Failure Type": failure_type,
                "Time Taken (s)": execution_result["time_taken"]
            })

        # Save report
        with open("reports/report.json", "w") as f:
            json.dump(results, f, indent=2)

        df = pd.DataFrame(results)

        st.success("Testing completed!")
        st.subheader("📊 Test Results")
        st.dataframe(df)

        st.subheader("📁 Report Saved")
        st.code("reports/report.json")
