# wuc_converter_svc

A lightweight Streamlit application that converts centimeters to inches with enhanced user experience.

Key user experience enhancements

- Clear Input Button

  The app provides a dedicated Clear button (지우기) adjacent to the input field. When clicked, it:
  - Clears the visible centimeter input field
  - Clears any displayed result or error messages
  - Clears the persisted last valid input so the field will not be prefilled on subsequent visits

  Benefits
  - Allows users to quickly reset the form without manually deleting text
  - Ensures any persisted state can be removed explicitly

- Input Persistence (Session Prefill)

  The application persists the last valid centimeter value for convenience. Behavior details:
  - When a user enters a valid numeric centimeter value, it is converted immediately and the value is stored as the last valid input.
  - On subsequent page loads within the same Streamlit session, the input field will be prefilled with the last valid value.
  - Invalid inputs do not overwrite the persisted value.
  - Use the Clear button to remove the persisted value.

  Notes on scope
  - Persistence is managed via Streamlit session state (key: last_valid_input) and is session-scoped.

- Responsive Design

  The UI includes lightweight responsive CSS to improve usability across devices:
  - The main layout uses Streamlit columns for wide screens and stacked layout on narrow viewports.
  - On small screens, inputs and action buttons expand to full width for easier tapping.
  - The CSS is intentionally conservative to avoid brittle DOM assumptions while improving mobile rendering.

- Korean Localization

  The UI is fully localized in Korean. Key labels and messages include:
  - PAGE_TITLE: 센티미터-인치 변환기
  - LABEL_CM: 센티미터
  - BUTTON_CLEAR: 지우기
  - RESULT_PREFIX: 결과:
  - ERR_INPUT_REQUIRED: 값을 입력해주세요.
  - ERR_NON_NEGATIVE: 값은 0 이상이어야 합니다.
  - ERR_INVALID_NUMBER: 숫자 형식이 올바르지 않습니다.
  - Generic unexpected error messages are also provided in Korean for a consistent user experience.

Installation and Run

Prerequisites
- Python 3.11+
- Poetry (for dependency and environment management)

Install

1. Install dependencies

```bash
poetry install
```

Run

1. Using Makefile target (preferred)

```bash
make run
```

2. Direct Streamlit invocation

```bash
poetry run streamlit run src/wuc_converter_svc/app.py
```

Usage walkthrough

1. Open the app in your browser.
2. Enter a numeric centimeter value in the input field (for example, 10 or 12.5).
3. The app will validate and display the result (결과: 10 센티미터 = 3.94 인치).
4. If you enter invalid data, a clear error message will be shown.
5. Click the 지우기 button to reset input, clear messages, and remove persisted value.

Testing

Run unit tests with pytest via the following command:

```bash
poetry run pytest
```

Relevant tests exist for:
- Session persistence and prefill behavior (tests/test_session_persistence.py)
- Localization and validation messages (tests/test_localization.py)
- UI state lifecycle helpers (tests/test_ui_state.py)

Screenshots and assets

- No screenshots are bundled in the repository. Placeholder images can be added to docs/images and referenced here in future updates.

Notes for developers

- The Streamlit page configuration and responsive CSS live in src/wuc_converter_svc/app.py.
- Session persistence logic is implemented in src/wuc_converter_svc/state_manager.py using the last_valid_input session key.
- Localization strings are defined in src/wuc_converter_svc/i18n.py.
- The Clear button triggers state reset via state_manager.clear_all which also clears persisted values.

Contributing

- Please follow the existing code style and write unit tests for any logic changes.
- Use the Makefile targets for running and testing locally.
