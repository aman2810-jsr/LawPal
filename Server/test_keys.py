import os
import dotenv
from pinecone import Pinecone
from groq import Groq
from supabase import create_client

dotenv.load_dotenv()

print("Testing Supabase...")
try:
    url = os.environ.get("SUPABASE_URL")
    key = os.environ.get("SUPABASE_ANON_KEY")
    supabase = create_client(url, key)
    res = supabase.storage.list_buckets()
    print("Supabase OK.")
except Exception as e:
    print("Supabase failed:", e)

print("Testing Pinecone...")
try:
    pc = Pinecone(api_key=os.environ.get("PINECONE_API"))
    indexes = pc.list_indexes().names()
    print("Pinecone OK. Found indexes:", indexes)
except Exception as e:
    print("Pinecone failed:", e)

print("Testing Groq...")
try:
    groq_client = Groq(api_key=os.environ.get("GROQ_API"))
    res = groq_client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": "Say 'hello'"}],
        max_tokens=10
    )
    print("Groq OK. Reply:", res.choices[0].message.content.strip())
except Exception as e:
    print("Groq failed:", e)
