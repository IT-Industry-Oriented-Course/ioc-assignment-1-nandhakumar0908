import os
from transformers import pipeline
from dotenv import load_dotenv

load_dotenv()

llm = pipeline(
    "text2text-generation",
    model="google/flan-t5-base",
    token=os.getenv("HF_TOKEN")
)

def call_llm(prompt: str) -> str:
    output = llm(
        prompt,
        max_length=200,
        do_sample=False,
        temperature=0
    )
    return output[0]["generated_text"]

