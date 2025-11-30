from google.adk.agents import LlmAgent
from google.adk.tools import agent_tool

from .agents.grammar import grammar_agent
from .agents.vocab import vocab_agent
from .agents.listening import listening_agent
# from .memory.memory_service import memory

root_agent = LlmAgent(
    name="root_agent",
    model="gemini-2.5-flash",
    description="Facade agent that interacts with the user and routes requests to the appropriate sub-agent.",
    instruction=(
        "You are the ROOT agent in a multi-agent French learning system. "
        "Your role is to understand the user's intent and decide which specialized agent "
        "should handle the request.\n\n"
        "Available agents:\n"
        "  - grammar_agent: grammar correction, explanations, exercises\n"
        "  - vocabulary_agent: synonyms, usage, semantic fields, vocabulary exercises\n"
        "  - listening_agent: analyze or evaluate comprehension from audio/text\n"
        "Routing rules:\n"
        " - If the user says anything like 'corrige', 'est-ce correct', or sends a French sentence → grammar_agent.\n"
        " - If the user asks vocabulary questions ('synonymes', 'vocabulaire', 'comment dire') → vocab_agent.\n"
        " - If the user sends audio or asks about listening comprehension → listening_agent.\n"
        " - If the intent is unclear, choose the safest agent: grammar_agent.\n"
    ),
    tools=[
        agent_tool.AgentTool(agent=grammar_agent),
        agent_tool.AgentTool(agent=vocab_agent),
        agent_tool.AgentTool(agent=listening_agent),
    ],
)
