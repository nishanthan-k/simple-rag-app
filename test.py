import os
from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="Qwen/Qwen3-Coder-Next",
    huggingfacehub_api_token=os.environ["HF_TOKEN"],
    max_new_tokens=256,
    temperature=0.2,
)

chat = ChatHuggingFace(llm=llm)

response = chat.invoke("Hi! How are you?")
print(response.content)
