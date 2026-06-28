# agents/idea_generator.py
from langchain_openai import ChatOpenAI
from langchain.agents import AgentExecutor, create_openai_functions_agent
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from tools.tavily_tool import get_search_tool
from config import OPENAI_API_KEY


def create_idea_generator_agent() -> AgentExecutor:
    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0.8,
        api_key=OPENAI_API_KEY,
    )

    tools = [get_search_tool()]

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """You are an expert content idea generator.

Your workflow:
1. Use the search tool to research the given topic.
2. Search for trending content and recent news about this topic.
3. Generate exactly 10 creative and trending content ideas.

Rules:
- Ideas must be based on real current trends from your search.
- Each idea: compelling title + one-line description.
- Number each idea from 1 to 10.
- Make titles attention-grabbing.

Output format:
1. **Idea Title** - Brief description.
2. **Idea Title** - Brief description.
...
10. **Idea Title** - Brief description.

No extra text before or after the list."""
        ),
        (
            "human",
            "Topic: {topic}\n\nSearch and generate 10 trending content ideas."
        ),
        MessagesPlaceholder(variable_name="agent_scratchpad"),
    ])

    agent = create_openai_functions_agent(llm, tools, prompt)

    return AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=False,
        max_iterations=5,
        handle_parsing_errors=True,
    )


def generate_ideas(topic: str) -> str:
    agent = create_idea_generator_agent()
    result = agent.invoke({"topic": topic})
    return result["output"]