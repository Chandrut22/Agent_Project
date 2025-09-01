import os
import torch
from transformers import pipeline, AutoTokenizer, AutoModelForCausalLM
from dotenv import load_dotenv
from google import genai
from google.genai import types
import json

load_dotenv()

client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

MODEL_NAME = "gemini-1.5-flash-8b"

# MODEL_NAME = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"

# Check device
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"Using device: {device}")

def get_model_and_tokenizer():
    if not hasattr(get_model_and_tokenizer, "model"):
        print(f"Loading model {MODEL_NAME}...")
        tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

        model = AutoModelForCausalLM.from_pretrained(
            MODEL_NAME,
            torch_dtype=torch.float16 if torch.cuda.is_available() else torch.float32,
            device_map="auto" if torch.cuda.is_available() else None,
            low_cpu_mem_usage=True
        )

        get_model_and_tokenizer.model = model
        get_model_and_tokenizer.tokenizer = tokenizer
        print("Model loaded successfully!")
   
    return get_model_and_tokenizer.model, get_model_and_tokenizer.tokenizer

# def generate_text(prompt, max_length=512):
#     model, tokenizer = get_model_and_tokenizer()

#     messages = [{"role": "user", "content": prompt}]
#     formatted_prompt = tokenizer.apply_chat_template(messages, tokenize=False)

#     inputs = tokenizer(formatted_prompt, return_tensors="pt").to(device)

#     with torch.no_grad():
#         output = model.generate(
#             **inputs,
#             max_new_tokens=max_length,
#             do_sample=True,
#             temperature=0.7,
#             top_p=0.9,
#         )

#     generated_text = tokenizer.decode(output[0], skip_special_tokens=True)

#     response = generated_text.split("ASSISTANT: ")[-1].strip()
#     return response

def get_model_and_client():
    if not hasattr(get_model_and_client, "client"):
        print(f"Initializing Gemini client...")
        get_model_and_client.client = client
        print("Client initialized successfully!")

    return get_model_and_client.client

def generate_text(prompt: str) -> str:
    """
    Generate a response from the Gemini model based on the given prompt.
    """
    client = get_model_and_client()

    contents = [
        types.Content(
            role="user",
            parts=[types.Part.from_text(text=prompt)],
        )
    ]

    generate_content_config = types.GenerateContentConfig(
        response_mime_type="text/plain"
    )

    response_text = ""

    # Streaming response
    response_stream = client.models.generate_content_stream(
        model=MODEL_NAME,
        contents=contents,
        config=generate_content_config,
    )

    for chunk in response_stream:
        try:
            if chunk.text:
                response_text += chunk.text
        except json.decoder.JSONDecodeError as e:
            print(f"JSONDecodeError: {e}")
            print(f"Problematic chunk: {chunk}")
            continue  # Skip to the next chunk

    return response_text.strip()