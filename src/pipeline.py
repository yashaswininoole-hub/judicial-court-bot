
import logging

from src.retrieval.retriever import retrieve_context
from src.generation.generator import generate_answer

logger = logging.getLogger(__name__)


def answer_question(question: str, language: str = "English") -> dict:
    """Retrieve legal passages and generate a grounded answer."""

    if not question or not question.strip():
        return {
            "answer": "Please enter a question.",
            "sources": [],
            "status": "invalid_input",
        }

    try:
        context = retrieve_context(question)

        if not context:
            return {
                "answer": (
                    "I couldn't find relevant information in the "
                    "available documents. Please try rephrasing "
                    "your question."
                ),
                "sources": [],
                "status": "no_context",
            }

        answer = generate_answer(question, context, language)

        return {
            "answer": answer,
            "sources": context,
            "status": "ok",
        }

    except Exception as error:
        # Keep the traceback useful without risking a provider exception that
        # includes request data or credentials in its message.
        logger.error(
            "Question processing failed (%s, status=%s); exception details redacted.",
            type(error).__name__,
            getattr(error, "code", None),
            exc_info=(type(error), Exception("redacted"), error.__traceback__),
        )
        return {
            "answer": (
                "Sorry, I couldn't process your question. "
                "Please try again."
            ),
            "sources": [],
            "status": "error",
        }
