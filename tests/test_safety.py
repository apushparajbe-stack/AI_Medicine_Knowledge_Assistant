from app.safety import emergency_flag, safety_message


def test_emergency_phrase_is_flagged():
    assert emergency_flag("I have chest pain")
    assert safety_message("I cannot breathe") is not None


def test_ordinary_query_not_flagged():
    assert not emergency_flag("Please find paracetamol in the PDF")
    assert safety_message("Please find paracetamol in the PDF") is None
