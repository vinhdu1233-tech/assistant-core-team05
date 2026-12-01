from assistant_core.config import Settings
from assistant_core.models import Message
from assistant_core.service import build_service
from ui.logic import validate_input
from ui.presentation import clarify_thesis_eligibility


def test_register_for_a_thesis_shows_credit_shortfall():
    question = "Can I register for a thesis with 118 credits?"
    policy = "You need at least 120 accumulated credits and a cumulative GPA of at least 2.0."

    answer = clarify_thesis_eligibility(question, policy)

    assert "2 credits below" in answer
    assert policy in answer


def test_lost_card_fee_returns_replacement_cost_and_source():
    service = build_service(Settings(llm_provider="template"))
    question = "What is the replacement fee for a lost student card?"

    result = service.handle(Message(text=question))

    assert "50,000 VND" in result.answer
    assert "S26#3" in {source.id for source in result.sources}


def test_ui_rejects_overlength_message_with_trailing_space():
    message = "x" * 2000 + " "

    assert validate_input(message) == "Your question is too long (max 2000 characters)."


def test_example_greeting_still_works(service):
    """Retain M3's instructor starter greeting control while integrating M2 tests."""
    assert "Hello" in service.handle(Message(text="hi")).answer
