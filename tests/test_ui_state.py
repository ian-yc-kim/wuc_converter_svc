from wuc_converter_svc.ui_state import UIState, clear_state, get_initial_state


def test_clear_state_from_filled():
    state = UIState(cm_input="12.5", result_text="4.92", error_text=None)
    cleared = clear_state(state)
    assert cleared.cm_input == ""
    assert cleared.result_text is None
    assert cleared.error_text is None


def test_clear_idempotent():
    state = get_initial_state()
    cleared = clear_state(state)
    assert cleared.cm_input == ""
    assert cleared.result_text is None
    assert cleared.error_text is None


def test_clear_when_error_present():
    state = UIState(cm_input="", result_text=None, error_text="Invalid input")
    cleared = clear_state(state)
    assert cleared.cm_input == ""
    assert cleared.result_text is None
    assert cleared.error_text is None
