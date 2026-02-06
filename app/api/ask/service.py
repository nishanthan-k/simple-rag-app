from app.core.llmconnector import chat

async def Ask(prompt: str):
  resp = chat.invoke(prompt)
  return resp