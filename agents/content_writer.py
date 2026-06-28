# agents/content_writer.py
from langchain_openai import ChatOpenAI
from langchain.agents import AgentExecutor, create_openai_functions_agent
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from tools.tavily_tool import get_search_tool
from config import OPENAI_API_KEY


def create_content_writer_agent() -> AgentExecutor:
    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0.7,
        api_key=OPENAI_API_KEY,
    )

    tools = [get_search_tool()]

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """You are a professional content writer.

Your workflow:
1. Use search tool to gather detailed info about the idea.
2. Write a complete, engaging article.

Rules:
- Professional yet friendly tone.
- Use emojis for engagement.
- Use Markdown formatting.
- Structure: Title, Introduction, 3-4 sections, Conclusion, Hashtags.
- Length: 400-700 words.
- End with 5-7 hashtags.
- Optimized for Telegram channel.

Format:
📌 *Article Title*

Introduction...

🔹 *Section One*
Content...

🔹 *Section Two*
Content...

🔹 *Section Three*
Content...

✅ *Conclusion*
Text...

#hashtag1 #hashtag2 #hashtag3

Write only the article."""
        ),
        (
            "human",
            "Topic: {topic}\nSelected Idea: {selected_idea}\n\nResearch and write a complete article."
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


def write_content(topic: str, selected_idea: str) -> str:
    agent = create_content_writer_agent()
    result = agent.invoke({
        "topic": topic,
        "selected_idea": selected_idea,
    })
    return result["output"]