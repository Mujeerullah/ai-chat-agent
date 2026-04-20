from llama_cpp import Llama # type: ignore
import time

MODEL_PATH = "./models/qwen2.5-3b-instruct-q4_k_m.gguf"

SYSTEM_PROMPT = """You are a helpful, professional customer support agent. Be polite, concise, and accurate. If you don't know something, say so honestly."""

# Load model once at startup (takes ~5 seconds)
print("Loading model... please wait")
llm = Llama(
    model_path=MODEL_PATH,
    n_ctx=4096,         # context window
    n_gpu_layers=32,    # use your GPU — set to 0 for CPU-only
    n_threads=4,
    verbose=False
)
print("Model loaded and ready!")


def generate_response(history: list[dict], user_message: str) -> dict:
    """
    history: list of {"role": "user"/"assistant", "content": "..."}
    Returns: {"text": "...", "tokens": int, "ms": float}
    """
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    messages += history[-10:]  # last 10 turns for context
    messages.append({"role": "user", "content": user_message})

    start = time.time()
    result = llm.create_chat_completion(
        messages=messages,
        max_tokens=512,
        temperature=0.7,
        top_p=0.9,
        stop=["<|endoftext|>"]
    )
    elapsed_ms = (time.time() - start) * 1000

    text = result["choices"][0]["message"]["content"].strip()
    tokens = result["usage"]["completion_tokens"]

    return {"text": text, "tokens": tokens, "ms": round(elapsed_ms, 1)}