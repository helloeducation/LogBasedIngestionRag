from openai import OpenAI
import os

# Make sure you set the environment variable GROQ_API_KEY
# export GROQ_API_KEY="your_api_key_here"
client = OpenAI(
    api_key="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",
    base_url="https://api.groq.com/openai/v1",
)

def run_rag_agent(logs_subset, query):
    """
    logs_subset: list of dicts with keys ['timestamp','service_name','severity','message']
    query: string, user question
    """
    context_text = "\n".join(
        [f"[{log['timestamp']}] {log['service_name']} [{log['severity']}]: {log['message']}" for log in logs_subset]
    )

    prompt = f"""
You are a log analysis AI.
Logs:
{context_text}

Question: {query}

Task:
1. Analyze the logs for patterns or anomalies.
2. Identify potential root causes.
3. Suggest corrective actions.
4. Provide evidence from logs.
Answer in structured JSON with keys: hypotheses[], evidence[], recommended_actions[].
"""
    response = client.responses.create(
        model="openai/gpt-oss-20b",  # Replace with any Groq-supported model
        input=prompt,
        temperature=0
    )

    # Groq SDK returns text in response.output_text
    return response.output_text
