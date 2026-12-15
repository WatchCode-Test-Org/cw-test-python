"""AI usage planted on purpose: see expected-findings.json. Nothing here runs."""
import os

import requests
from anthropic import Anthropic
from datasets import load_dataset
from langchain_openai import ChatOpenAI
from ollama import Client
from openai import OpenAI
from transformers import pipeline

# We compared gpt-4-turbo last year and dropped it (a comment is not usage).
PRINTER_MODEL = "LaserJet-4000"


def chat():
    client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
    client.embeddings.create(model="text-embedding-3-small", input="hello")
    return client.chat.completions.create(model="gpt-4o-mini", messages=[{"role": "user", "content": "hello"}])


def claude():
    return Anthropic().messages.create(model="claude-sonnet-4-5", max_tokens=256, messages=[])


def chain():
    return ChatOpenAI(model="gpt-4.1")


def local():
    return Client(host="http://localhost:11434").chat(model="llama3.1:8b", messages=[])


def sentiment():
    return pipeline("sentiment-analysis", model="distilbert/distilbert-base-uncased-finetuned-sst-2-english")


def reviews():
    return load_dataset("stanfordnlp/imdb")


def direct():
    return requests.post("https://api.mistral.ai/v1/chat/completions", timeout=10)
