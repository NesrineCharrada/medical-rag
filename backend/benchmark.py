import ollama
import time
import json

MODELS = ["llama3.2", "meditron:7b"]

TEST_DATA = """
Leucocytes: 578 Gh (490-1000)
Hematies: 439 (800-500)
Hemoglobine: 136 g/dL (115-160)
Hematocrite: 41% (40-47)
Plaquettes: 227 G/L (150-400)
Polynucleaires neutrophiles: 71.2%
Lymphocytes: 18.4%
"""

PROMPT = """Analyze this blood test. Be brief.
ABNORMAL VALUES:
- [Name]: [Value] = HIGH/LOW
CONCLUSION:
[1-2 sentences]

Data: """ + TEST_DATA

print("="*60)
print("  MEDICAL LLM BENCHMARK")
print("="*60)

results = []

for model in MODELS:
    print(f"\nTesting: {model}")
    print("-"*40)
    
    start = time.time()
    try:
        response = ollama.chat(
            model=model,
            messages=[{"role": "user", "content": PROMPT}],
            options={"temperature": 0.1, "num_predict": 300}
        )
        end = time.time()
        
        answer = response['message']['content']
        duration = round(end - start, 2)
        words = len(answer.split())
        
        results.append({
            "model": model,
            "time_seconds": duration,
            "word_count": words,
            "response": answer
        })
        
        print(f"Time: {duration}s")
        print(f"Words: {words}")
        print(f"\nResponse:\n{answer[:500]}...")
        
    except Exception as e:
        print(f"Error: {e}")

print("\n" + "="*60)
print("  COMPARISON RESULTS")
print("="*60)
print(f"\n{'Model':<15} {'Time (s)':<12} {'Words':<10}")
print("-"*40)
for r in results:
    print(f"{r['model']:<15} {r['time_seconds']:<12} {r['word_count']:<10}")

print("\n" + "="*60)
print("  DETAILED RESPONSES")
print("="*60)
for r in results:
    print(f"\n[{r['model']}]")
    print("-"*40)
    print(r['response'])

with open("benchmark_results.json", "w") as f:
    json.dump(results, f, indent=2)
print("\nResults saved to: benchmark_results.json")
