from wuc_converter_svc import i18n

from wuc_converter_svc.validation import validate_cm_input
from wuc_converter_svc.state_manager import process_input
import wuc_converter_svc.app as app_module


def test_validation_messages_korean():
    ok, val, err = validate_cm_input("")
    assert not ok
    assert err == i18n.ERR_INPUT_REQUIRED

    ok, val, err = validate_cm_input("-1")
    assert not ok
    assert err == i18n.ERR_NON_NEGATIVE

    ok, val, err = validate_cm_input("abc")
    assert not ok
    assert err == i18n.ERR_INVALID_NUMBER


def test_process_input_result_korean():
    state = {"cm_input": "", "result_text": None, "error_text": None, "last_valid_input": ""}
    process_input(state, "2.54")
    assert state["result_text"] is not None
    assert state["result_text"].startswith(i18n.RESULT_PREFIX)
    assert "센티미터" in state["result_text"]
    assert "인치" in state["result_text"]
    assert state["error_text"] is None


def test_ui_labels_korean(monkeypatch):
    # Lightweight Streamlit stub to capture labels used in build_layout
    class Placeholder:
        def info(self, msg):
            self.msg = msg
        def error(self, msg):
            self.msg = msg
        def empty(self):
            return None

    class ColumnStub:
        def __init__(self, st):
            self.st = st
        def __enter__(self):
            return self
        def __exit__(self, exc_type, exc, tb):
            return False
        def text_input(self, label, value="", key=None):
            return self.st.text_input(label, value, key)
        def button(self, label, key=None):
            return self.st.button(label, key)

    class Stub:
        def __init__(self):
            # Provide a session_state dict as Streamlit would
            self.session_state = {
                "cm_input": "",
                "result_text": None,
                "error_text": None,
                "last_valid_input": "",
                "ui_state": None,
            }
            self.last_text_label = None
            self.last_button_label = None
        def set_page_config(self, *args, **kwargs):
            pass
        def markdown(self, *args, **kwargs):
            pass
        def columns(self, spec):
            return (ColumnStub(self), ColumnStub(self))
        def text_input(self, label, value="", key=None):
            self.last_text_label = label
            # Emulate Streamlit: return current value (no change)
            return value
        def button(self, label, key=None):
            self.last_button_label = label
            return False
        def empty(self):
            return Placeholder()
        def error(self, msg):
            self.last_error = msg
        def info(self, msg):
            self.last_info = msg

    stub = Stub()
    monkeypatch.setattr(app_module, "st", stub)
    # Call build_layout and verify captured labels
    app_module.build_layout()
    assert stub.last_text_label == i18n.LABEL_CM
    assert stub.last_button_label == i18n.BUTTON_CLEAR
