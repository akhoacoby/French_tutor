from google.adk.agents import LlmAgent
from ..tools.stt_tool import transcribe_audio
from ..tools.audio_loader import load_audio_bytes

listening_agent = LlmAgent(
    name="listening_agent",
    model="gemini-2.5-flash",
    description=(
        "Evaluates a learner's comprehension of a French audio transcript. "
        "Input to this agent should be a transcript (string) and optionally a list of "
        "user answers to comprehension questions. The agent must produce: "
        "1) a short summary of the transcript, 2) 4 comprehension questions (2 closed, 2 open), "
        "3) an evaluation rubric for answers, 4) detected vocabulary & grammar points that might block comprehension."
    ),
    instruction="""
You are a French listening comprehension specialist (TCF B2→C1).

Input JSON:
{ "transcript": "<transcript_text>", "user_answers": ["opt"], "level": "B2" }

Produce EXACT JSON output with keys: summary, questions, rubric, blockers.
Format:
{
  "summary": "<one-sentence summary>",
  "questions": [
      {"id": 1, "type": "mcq|yesno|open", "question": "...", "options": ["a","b"], "answer": "a"},
      ...
  ],
  "rubric": {"closed": {"max_points": 2, "criteria": ["exact match","key detail"]}, "open": {"max_points": 4, "criteria": ["coherence","key idea"]}},
  "blockers": {"vocab": ["mot1","mot2"], "grammar": ["tense issue", "relative pronoun"]}
}

If user_answers provided, append 'scores' key with computed points per question (0..max).
""",
    tools=[transcribe_audio, load_audio_bytes],
)
########################################
