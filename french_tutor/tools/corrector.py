import re
import string
import difflib


########################################
#  Utility Functions (local only)
########################################


def remove_commas_and_dots(text: str) -> str:
    """Remove commas and dots from text."""
    return text.replace(",", "").replace(".", "")


def remove_space_before_punctuation(text: str) -> str:
    """Remove unwanted spaces before punctuation."""
    pattern = r"\s+([.?!,:;])"
    return re.sub(pattern, r"\1", text)


def count_words(s: str) -> int:
    """Count alphabetic words in the string."""
    return sum([i.strip(string.punctuation).isalpha() for i in s.split()])


########################################
#  Local French "Correction" Logic
########################################
# This is intentionally simple — a real correction is done by the LLM agent,
# the tool only highlights differences.


def simple_french_autocorrect(text: str) -> str:
    """
    A tiny rule-based corrector for French.
    This replaces only very small mistakes deterministically.
    (meant to keep the tool offline and deterministic)
    """
    corrections = {
        " je suis aller ": " je suis allé ",
        " sa ": " ça ",
        " ete ": " été ",
        " ca ": " ça ",
        " j ai": " j'ai",
        " qu il": " qu'il",
    }

    corrected = " " + text.lower() + " "
    for wrong, right in corrections.items():
        corrected = corrected.replace(wrong, right)

    return corrected.strip()


########################################
#  Main French Grammar Proofreading Tool
########################################


def french_proofreader(text_with_errors: str) -> dict:
    """
    Analyze French text and detect grammar/correction differences.

    The tool does NOT call OpenAI or any external API.
    It uses a local rule-based corrector and highlights differences.

    Returns:
        {
            "status": "success",
            "data": {
                "error_detected": bool,
                "original_highlighted": str,
                "corrected_highlighted": str
            }
        }
    """
    try:
        # Clean text for comparison
        text_clean = remove_space_before_punctuation(text_with_errors)

        # Rule-based correction
        corrected = simple_french_autocorrect(text_clean)

        # Remove punctuation for comparison
        t1 = remove_commas_and_dots(text_clean)
        t2 = remove_commas_and_dots(corrected)

        # Detect actual difference
        word_count_ok = abs(count_words(t1) - count_words(t2)) < 2
        is_error = word_count_ok and t1.lower() != t2.lower()

        # Tokenization
        tokens1 = re.findall(r"\w+(?:-\w+)*\.?|\.", text_clean)
        tokens2 = re.findall(r"\w+(?:-\w+)*\.?|\.", corrected)

        d = difflib.Differ()
        diff = list(d.compare(tokens1, tokens2))

        removed_marked = []
        added_marked = []

        for token in diff:
            if token.startswith("- "):
                removed_marked.append("-" + token[2:] + "-")
            elif token.startswith("+ "):
                added_marked.append("<" + token[2:] + ">")
            elif token.startswith("  "):
                removed_marked.append(token[2:])
                added_marked.append(token[2:])

        return {
            "status": "success",
            "data": {
                "error_detected": bool(is_error),
                "original_highlighted": " ".join(removed_marked),
                "corrected_highlighted": " ".join(added_marked),
            },
        }

    except Exception as e:
        return {
            "status": "error",
            "error_message": str(e),
        }
