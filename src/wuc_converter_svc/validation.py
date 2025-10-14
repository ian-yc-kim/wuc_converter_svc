from typing import Tuple, Optional
import logging
from wuc_converter_svc import i18n

logger = logging.getLogger(__name__)


def validate_cm_input(text: str) -> Tuple[bool, Optional[float], Optional[str]]:
    """Validate a centimeter input string.

    Returns (is_valid, value_if_valid_or_None, error_message_or_None).
    Accepts decimals, rejects empty strings, non-numeric and negative values.
    """
    try:
        if text is None:
            return False, None, i18n.ERR_INPUT_REQUIRED

        s = str(text).strip()
        if s == "":
            return False, None, i18n.ERR_INPUT_REQUIRED

        # Try convert to float
        value = float(s)
        if value < 0:
            return False, None, i18n.ERR_NON_NEGATIVE

        return True, value, None
    except ValueError:
        logger.error("Validation error converting input to float: %s", text, exc_info=True)
        return False, None, i18n.ERR_INVALID_NUMBER
    except Exception as e:
        logger.error(e, exc_info=True)
        return False, None, i18n.ERR_VALIDATION_UNEXPECTED


def to_inches(cm: float) -> float:
    """Convert centimeters to inches and round to 2 decimal places."""
    try:
        inches = cm / 2.54
        return round(inches, 2)
    except Exception as e:
        logger.error(e, exc_info=True)
        raise
