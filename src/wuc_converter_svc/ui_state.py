from dataclasses import dataclass
from typing import Optional
import logging

logger = logging.getLogger(__name__)

@dataclass
class UIState:
    cm_input: str = ""
    result_text: Optional[str] = None
    error_text: Optional[str] = None


def get_initial_state() -> UIState:
    """Return a fresh initial UI state."""
    return UIState()


def clear_state(state: UIState) -> UIState:
    """Return a cleared UIState. Logs and returns a fresh state on error."""
    try:
        # Clearing simply returns a fresh initial state
        return UIState()
    except Exception as e:
        logger.error(e, exc_info=True)
        return UIState()
