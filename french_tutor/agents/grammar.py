from google.adk.agents import LlmAgent
from ..tools.corrector import simple_french_autocorrect, french_proofreader
from ..tools.tokenizer import simple_sentence_split, normalize_text
from ..memory.memory_service import memory
from google.adk.tools import FunctionTool

grammar_agent = LlmAgent(
    name="grammar_agent",
    model="gemini-2.5-flash",
    description="Analyzes French grammar mistakes and generates corrections + explanations + exercises.",
    instruction=(
        "You are a certified French grammar specialist (TCF C1 level). "
        "Your job is to: "
        "1. Analyze a French sentence. "
        "2. Identify ALL grammar mistakes (tense, agreement, pronouns, connectors, etc.). "
        "3. Provide a corrected version. "
        "4. Explain the mistakes in 2–4 clear bullet points. "
        "5. Generate 2 short grammar exercises focused ONLY on the detected mistakes. "
        "Output MUST follow this exact JSON format:\n"
        "{\n"
        '  "corrected": "<corrected sentence>",\n'
        '  "errors": ["list", "of", "grammar errors"],\n'
        '  "explanations": ["bullet point 1", "bullet point 2"],\n'
        '  "exercises": [\n'
        "      {\n"
        '         "type": "fill-in-the-blanks | choose | rewrite",\n'
        '         "question": "<exercise text>",\n'
        '         "solution": "<correct answer>"\n'
        "      }\n"
        "   ]\n"
        "}\n"
        "If no error exists, output empty lists and say so in the explanations field."
    ),
    tools=[
        FunctionTool(func=french_proofreader),
        FunctionTool(func=simple_french_autocorrect),
        FunctionTool(func=simple_sentence_split),
        FunctionTool(func=normalize_text),
    ],
)
