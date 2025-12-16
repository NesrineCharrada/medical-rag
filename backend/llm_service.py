import ollama
MODEL_NAME = "llama3.2"
def summarize_medical_text(text):
    prompt = """You are a lab report analyzer. Read the blood test and create a SHORT report.

RULES:
- Compare each value to its reference range shown in parentheses
- HIGH = value above reference range
- LOW = value below reference range
- Only list 4-5 most important abnormal values
- Each section starts on new line

FORMAT:

INTRODUCTION:
Complete blood count (CBC) analysis for patient evaluation.

ABNORMAL VALUES:
- [Name]: [Value] vs normal [Range] = HIGH/LOW

CONCLUSION:
[2 sentences: what abnormalities mean + recommendation]

Keep total under 100 words.

Lab data:
""" + text
    try:
        response = ollama.chat(model=MODEL_NAME, messages=[{"role": "user", "content": prompt}], options={"temperature": 0.1, "num_predict": 300})
        return response['message']['content']
    except Exception as e:
        return str(e)

def generate_response(question, context, summary="", history=None):
    prompt = """Lab assistant for medical education.

Data:
""" + context + """

Question: """ + question + """

Answer in 2 sentences. Explain medical terms in parentheses."""
    try:
        response = ollama.chat(model=MODEL_NAME, messages=[{"role": "user", "content": prompt}], options={"temperature": 0.2, "num_predict": 150})
        return response['message']['content']
    except Exception as e:
        return str(e)
