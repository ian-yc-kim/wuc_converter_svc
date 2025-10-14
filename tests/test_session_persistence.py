from wuc_converter_svc.state_manager import process_input, get_prefill_value, clear_all


def test_persist_valid_input_across_refresh():
    state = {}
    # initialize expected keys as Streamlit would
    state["cm_input"] = ""
    state["result_text"] = None
    state["error_text"] = None
    state["last_valid_input"] = ""

    # Input a valid value
    process_input(state, "12.7")
    assert state["last_valid_input"] == "12.7"
    assert state["result_text"] is not None
    assert state["error_text"] is None

    # Simulate refresh: get_prefill_value should return persisted value
    prefill = get_prefill_value(state)
    assert prefill == "12.7"


def test_clear_resets_persisted_value():
    state = {}
    state["cm_input"] = "5"
    state["result_text"] = ""
    state["error_text"] = None
    state["last_valid_input"] = "5"

    clear_all(state)

    assert state["cm_input"] == ""
    assert state["last_valid_input"] == ""
    assert state["result_text"] is None
    assert state["error_text"] is None


def test_invalid_input_not_persisted():
    state = {}
    state["cm_input"] = ""
    state["result_text"] = None
    state["error_text"] = None
    state["last_valid_input"] = "5"

    # Provide invalid input
    process_input(state, "abc")

    # last_valid_input must remain unchanged
    assert state["last_valid_input"] == "5"
    assert state["result_text"] is None
    assert state["error_text"] is not None
