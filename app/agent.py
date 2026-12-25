"""Agent orchestration: retrieval + optional LLM, with deterministic fallback."""
import os
from app.knowledge import retrieve

def answer_request(message: str) -> dict:
    docs=retrieve(message)
    context="\n".join(f"{d['title']}: "+" ".join(d["steps"]) for d in docs)
    api_key=os.getenv("OPENAI_API_KEY")
    if api_key:
        try:
            from langchain_openai import ChatOpenAI
            from langchain_core.messages import SystemMessage, HumanMessage
            llm=ChatOpenAI(model=os.getenv("OPENAI_MODEL","gpt-4o-mini"),temperature=0)
            response=llm.invoke([
                SystemMessage(content="You are a cautious IT support assistant. Use only the supplied guidance. Never claim to have changed a device. Ask for human approval before sensitive actions. If context is insufficient, say so."),
                HumanMessage(content=f"Guidance:\n{context or 'No matching local article.'}\n\nUser issue: {message}")
            ])
            return {"answer":response.content,"sources":[d["title"] for d in docs],"mode":"llm"}
        except Exception:
            # A missing or unavailable provider must not prevent basic support.
            pass
    if docs:
        article=docs[0]
        answer=f"This sounds related to {article['title'].lower()}. Suggested safe steps:\n"+"\n".join(f"{i+1}. {step}" for i,step in enumerate(article["steps"]))
    else:
        answer="I could not confidently match this issue to the local support guide. Please share the exact error message, affected device and when the issue started. Do not share passwords or one-time codes."
    return {"answer":answer,"sources":[d["title"] for d in docs],"mode":"local"}
