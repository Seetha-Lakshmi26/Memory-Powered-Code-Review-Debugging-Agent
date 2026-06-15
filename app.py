
import streamlit as st
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
from hindsight_client import Hindsight

HINDSIGHT_API_KEY = "hsk_f1549881497250b7136a39d4e2b634fd_7e02ead10ce78f2a"
BANK_ID = "debug-memory-bank"

st.set_page_config(page_title="Memory-Powered Code Review & Debugging Agent", page_icon="🧠")

@st.cache_resource
def load_model():
    tokenizer = AutoTokenizer.from_pretrained("google/flan-t5-small")
    model = AutoModelForSeq2SeqLM.from_pretrained("google/flan-t5-small")
    return tokenizer, model

tokenizer, model = load_model()

st.title("🧠 Memory-Powered Code Review & Debugging Agent")
language = st.selectbox("Language", ["Python","C","C++","Java","JavaScript"])
code_input = st.text_area("Code")
error_input = st.text_input("Error")

memory_context = ""
try:
    client = Hindsight(
        base_url="https://api.hindsight.vectorize.io",
        api_key=HINDSIGHT_API_KEY
    )
    recall = client.recall(
        bank_id=BANK_ID,
        query=f"{language} {error_input}"
    )
    memory_context = "\n".join([m.text for m in recall.results[:5]])
except Exception:
    pass

if st.button("Analyze"):
    prompt = f"""
You are a debugging assistant.

Past debugging memories:
{memory_context}

Language: {language}
Code:
{code_input}

Error:
{error_input}

Explain bug, provide corrected code and mention if similar to previous issues.
"""
    inputs = tokenizer(prompt, return_tensors="pt", truncation=True)
    outputs = model.generate(**inputs, max_new_tokens=300)
    response = tokenizer.decode(outputs[0], skip_special_tokens=True)

    st.subheader("Analysis")
    st.write(response)

    try:
        client.retain(
            bank_id=BANK_ID,
            content=f"Language={language}. Error={error_input}. Code={code_input[:1000]}"
        )
        st.success("Debug session stored in Hindsight memory.")
    except Exception:
        st.info("Hindsight memory unavailable.")
