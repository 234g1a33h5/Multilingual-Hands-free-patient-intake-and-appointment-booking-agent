from agent import screen, respond, workflow
from booking import book, available

def test_emergency_bypasses_llm():
    state = workflow.invoke({"message": "I have chest pain"})
    assert state["escalated"]
    assert not state.get("booking_ref")

def test_missing_fields():
    result = respond({"message": "hello", "intake": {}})
    assert "name" in result["response"]

def test_confirm_and_no_double_booking(monkeypatch, tmp_path):
    monkeypatch.setenv("BOOKING_DB", str(tmp_path / "test.sqlite3"))
    data = {"name": "Demo", "reason": "Routine visit", "slot": "S1"}
    state = respond({"message": "S1", "intake": data})
    assert state["pending_slot"] == "S1"
    assert "S1" in available()
    result = respond({"message": "CONFIRM", "intake": data, **state})
    assert result["booking_ref"]
    assert book("S1") is None

def test_no_confirmation_without_pending(monkeypatch, tmp_path):
    monkeypatch.setenv("BOOKING_DB", str(tmp_path / "test.sqlite3"))
    result = respond({"message": "CONFIRM", "intake": {"name": "Demo", "reason": "Routine", "slot": "S1"}})
    assert not result.get("booking_ref")
    assert "S1" in available()

def test_multilingual_escalation():
    assert screen({"message": "ఛాతి నొప్పి"})["escalated"]
