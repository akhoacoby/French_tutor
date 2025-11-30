# agents/vocabulary/vocabulary_agent.py
from google.adk.agents import LlmAgent

vocab_agent = LlmAgent(
    name="vocabulary_agent",
    model="gemini-2.5-flash",
    description=(
        "Generates target vocabulary lists, SRS flashcards and micro-quizzes based on a transcript "
        "or error list. Accepts input: transcript, errors, topic, level."
    ),
    instruction=(
        "You are a French lexicographer and vocabulary coach for TCF. Input JSON:\n"
        '{ "transcript": "<text>", "errors": ["list"], "topic": "travail", "level": "B2" }\n\n'
        "Output EXACT JSON with keys: vocab_list, flashcards, micro_quiz\n"
        "Format:\n"
        "{\n"
        '  "vocab_list": [{"word":"mot","pos":"n/v/adj","freq_hint":"common|rare","context":"short example sentence"}],\n'
        '  "flashcards": [{"front":"mot","back":"définition + example + synonyms"}],\n'
        '  "micro_quiz": [{"id":1,"type":"match|mcq|fill","prompt":"...","options":[".."],"answer":".."}]\n'
        "}\n\n"
        "Prioritize words that appeared in transcript or are related to 'topic' and 'errors'."
    ),
)
