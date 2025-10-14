from typing import Dict
import logging

from .validation import validate_cm_input, to_inches
from .ui_state import get_initial_state, clear_state
from wuc_converter_svc import i18n

logger = logging.getLogger(__name__)


def get_prefill_value(state: Dict) -> str:
    """Return the persisted last valid input for pre-filling the input field."""
    try:
        return state.get("last_valid_input", "") or ""
    except Exception as e:
        logger.error(e, exc_info=True)
        return ""


def process_input(state: Dict, input_str: str) -> None:
    """Process user input, validate and update state accordingly.

    When valid: update result_text, clear error_text, set last_valid_input.
    When invalid: set error_text, clear result_text, do not modify last_valid_input.
    Keeps cm_input in sync.
    """
    try:
        # Keep the visible input in sync
        state["cm_input"] = input_str

        is_valid, value, err = validate_cm_input(input_str)
        if is_valid and value is not None:
            inches = to_inches(value)
            state["result_text"] = f"{i18n.RESULT_PREFIX}{value} 센티미터 = {inches} 인치"
            state["error_text"] = None
            # Persist only valid input
            state["last_valid_input"] = input_str
        else:
            # Invalid input: do not change last_valid_input
            state["result_text"] = None
            state["error_text"] = err
    except Exception as e:
        logger.error(e, exc_info=True)
        # On unexpected error, surface a generic message but do not persist input
        state["result_text"] = None
        state["error_text"] = i18n.ERR_PROCESSING_UNEXPECTED


def clear_all(state: Dict) -> None:
    """Clear all relevant UI-related keys including persisted last valid input."""
    try:
        state["cm_input"] = ""
        state["result_text"] = None
        state["error_text"] = None
        state["last_valid_input"] = ""
        # Also reset composed ui_state if present
        try:
            state["ui_state"] = clear_state(state.get("ui_state", get_initial_state()))
        except Exception:
            # If ui_state clear fails, fall back to an initial state
            state["ui_state"] = get_initial_state()
    except Exception as e:
        logger.error(e, exc_info=True)
