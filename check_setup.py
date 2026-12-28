import os
import arxiv
import bs4
import chromadb
import langgraph
import reportlab
import requests
import sentence_transformers
import streamlit
import tavily
from dotenv import load_dotenv

# Read the values in .env
load_dotenv()

print("All packages imported successfully")

# Check the key exists without printing it
key = os.getenv("TAVILY_API_KEY")
if key and key != "paste_your_key_here":
    print("Tavily key found")
else:
    print("Tavily key missing: check your .env file")