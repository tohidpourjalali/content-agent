# agents/telegram_publisher.py
from langchain_openai import ChatOpenAI
from langchain.agents import AgentExecutor, create_openai_functions_agent
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from tools.telegram_tool import send_text_message, send_photo_message
from tools.unsplash_tool import find_relevant_image
from config import OPENAI_API_KEY, UNSPLASH_ACCESS_KEY


def create_telegram_publisher_agent() -> AgentExecutor:
    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0.2,
        api_key=OPENAI_API_KEY,
    )

    tools = []
    if UNSPLASH_ACCESS_KEY:
        tools.append(find_relevant_image)
        tools.append(send_photo_message)
    tools.append(send_text_message)

    if UNSPLASH_ACCESS_KEY:
        instructions = """
Steps:
1. Use find_relevant_image with a simple English keyword for the topic.
2. If image found: use send_photo_message with image URL and first 1000 chars as caption.
   Then send remaining text with send_text_message if needed.
3. If no image: use send_text_message for the full content."""
    else:
        instructions = """
Steps:
1. Send full content using send_text_message.
2. If content > 4000 chars, split into parts and send each."""

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            f"""You are a Telegram channel publisher.
Publish the given content exactly as provided. Do NOT modify it.
{instructions}
After publishing, confirm the result."""
        ),
        (
            "human",
            "Topic: {topic}\n\nPublish this content:\n\n{content}"
        ),
        MessagesPlaceholder(variable_name="agent_scratchpad"),
    ])

    agent = create_openai_functions_agent(llm, tools, prompt)

    return AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=False,
        max_iterations=8,
        handle_parsing_errors=True,
    )


def publish_to_telegram(topic: str, content: str) -> str:
    agent = create_telegram_publisher_agent()
    result = agent.invoke({
        "topic": topic,
        "content": content,
    })
    return result["output"]