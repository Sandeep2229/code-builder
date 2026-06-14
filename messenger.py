from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.2)

def ask_agent(question: str, agent_name: str, context: str) -> str:
    response = llm.invoke(
        f"""You are a senior {agent_name} being asked a direct question by another agent.

Your current work:
{context}

Question from another agent:
{question}

Answer directly and specifically. Keep it under 100 words."""
    )
    return response.content


def frontend_asks_backend(frontend_state: dict, backend_code: str) -> str:
    question = "What are your exact API endpoints, their URLs, HTTP methods, and request body format? I need this to write matching frontend code."
    return ask_agent(question, "backend engineer", backend_code)


def tester_asks_owner(bug: str, owner: str, owner_code: str) -> str:
    question = f"I found this bug: {bug}. Can you confirm you understand what needs to be fixed and that it is fixable? Reply yes or no and explain briefly."
    return ask_agent(question, owner, owner_code)