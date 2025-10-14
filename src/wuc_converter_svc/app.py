import logging
from typing import Optional

import streamlit as st
from wuc_converter_svc.ui_state import get_initial_state, clear_state
from wuc_converter_svc.state_manager import get_prefill_value, process_input, clear_all
from wuc_converter_svc import i18n

logger = logging.getLogger(__name__)

# Page configuration
st.set_page_config(page_title=i18n.PAGE_TITLE, layout="wide")

# Inject lightweight responsive CSS to assist mobile rendering
# Keep selectors conservative to avoid fragile DOM assumptions
RESPONSIVE_CSS = """
<style>
/* Prevent horizontal overflow */
html, body, [data-testid="stAppViewContainer"] {
  overflow-x: hidden;
}
/* Make basic inputs and buttons full width on small screens */
@media (max-width: 768px) {
  /* Stack Streamlit columns vertically when space is narrow */
  .stColumns { flex-direction: column !important; }
  [data-testid="stAppViewContainer"] input[type="text"],
  [data-testid="stAppViewContainer"] textarea,
  [data-testid="stAppViewContainer"] .stButton > button {
    width: 100% !important;
    box-sizing: border-box;
  }
  /* Improve spacing for small screens */
  [data-testid="stAppViewContainer"] .css-1q8dd3e { padding: 8px 6px; }
}
</style>
"""

try:
    st.markdown(RESPONSIVE_CSS, unsafe_allow_html=True)
except Exception as e:
    logger.error(e, exc_info=True)

# Initialize session state keys safely
if "ui_state" not in st.session_state:
    st.session_state["ui_state"] = get_initial_state()

# Ensure last_valid_input exists for persistence
if "last_valid_input" not in st.session_state:
    st.session_state["last_valid_input"] = ""

if "cm_input" not in st.session_state:
    st.session_state["cm_input"] = st.session_state["ui_state"].cm_input

# If input not set but we have a last valid value, prefill
try:
    prefill = get_prefill_value(st.session_state)
    if (not st.session_state.get("cm_input")) and prefill:
        st.session_state["cm_input"] = prefill
except Exception as e:
    logger.error(e, exc_info=True)

if "result_text" not in st.session_state:
    st.session_state["result_text"] = None

if "error_text" not in st.session_state:
    st.session_state["error_text"] = None


def build_layout() -> None:
    """Build the responsive layout. Can be imported and invoked in non-Streamlit tests."""
    try:
        # Use columns for wide screens but allow CSS to stack them on small screens
        col_input, col_action = st.columns([3, 1])

        with col_input:
            # Bind the text input to the session_state key 'cm_input'
            cm_value: str = st.text_input(i18n.LABEL_CM, value=st.session_state.get("cm_input", ""), key="cm_input")
            # Process input: validates, updates result_text/error_text, and persists last valid when appropriate
            process_input(st.session_state, cm_value)

        with col_action:
            # Clear button placed beside the input on wide screens, stacked on small screens
            if st.button(i18n.BUTTON_CLEAR, key="clear_btn"):
                try:
                    # Use centralized clear to also reset last_valid_input
                    clear_all(st.session_state)
                except Exception as e:
                    logger.error(e, exc_info=True)

        # Placeholders for result and error messages
        result_placeholder = st.empty()
        error_placeholder = st.empty()

        # Render result or error if present
        result: Optional[str] = st.session_state.get("result_text")
        error: Optional[str] = st.session_state.get("error_text")

        if result:
            result_placeholder.info(result)
        else:
            # Ensure placeholder is empty when there's no result
            result_placeholder.empty()

        if error:
            error_placeholder.error(error)
        else:
            # Ensure placeholder is empty when there's no error
            error_placeholder.empty()

    except Exception as e:
        logger.error(e, exc_info=True)
        # Surface a friendly message to users while keeping logs for debugging
        try:
            st.error(i18n.ERR_UI_UNEXPECTED)
        except Exception:
            # If Streamlit UI calls fail during non-UI test runs, just log
            logger.error("Failed to render error message in Streamlit UI", exc_info=True)

# Build the UI immediately as part of module execution for Streamlit
try:
    build_layout()
except Exception as e:
    logger.error(e, exc_info=True)
    try:
        st.error(i18n.ERR_FALLBACK_UNEXPECTED)
    except Exception:
        logger.error("Failed to show fallback error in Streamlit", exc_info=True)
