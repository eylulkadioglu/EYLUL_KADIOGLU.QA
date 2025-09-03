# Insider QA Automation Project - Eylul Kadioglu

Automated UI tests for the Insider website using Python, Selenium, and the Page Object Model (POM).

## Scope

- Open homepage and verify title.
- Navigate Company → Careers and verify the Careers page contains the Locations, Teams, and Life at Insider blocks.
- Open QA careers page and click “See all QA jobs”.
- Filter jobs by Location: “Istanbul, Turkey” and Department: “Quality Assurance”.
- Verify each job card’s Position and Department contain “Quality Assurance”, and Location contains “Istanbul, Turkey”.
- Click “View Role” and verify redirect to the Lever application page.
- Capture a screenshot on assertion failures.

## Project Structure

```
insiderQA/
├── conftest.py
├── requirements.txt
├── utils/
│   └── screenshot.py
├── pages/
│   ├── home_page.py
│   ├── careers_page.py
│   └── jobs_page.py
├── tests/
│   ├── test_01_homepage.py
│   ├── test_02_careers_blocks.py
│   ├── test_03_qa_open_board.py
│   └── test_04_qa_filters_list_presence.py
├── tests/constants.py
└── screenshots/
```

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate          # macOS/Linux
# .venv\Scripts\activate         # Windows

pip install -r requirements.txt
pytest -s                          # run all tests
```

Run a single test:
```bash
pytest -s tests/test_04_qa_filters_list_presence.py
```

## Notes and Conventions

- Cookie banner: tests close it by clicking “Decline All” (element id: `wt-cli-reject-btn`) when present.
- Synchronization: pages and dynamic lists use `WebDriverWait` for stability.
- Screenshots: on assertion failure, a screenshot is saved under `screenshots/`.

### Test 04: Dropdown Loading (Location & Department)

The jobs board uses asynchronous rendering for dropdown options (Select2-like behavior). When interacting with the Location and Department dropdowns in `tests/test_04_qa_filters_list_presence.py`, the test must wait sufficiently for the options to load before selecting. Otherwise, the list may appear empty or the selection may not register, causing test failures.

Implementation guidance used in the test:
- Click the dropdown container:
  - Location container: `span#select2-filter-by-location-container`
  - Department container: `span#select2-filter-by-department-container`
- Wait for options to appear:
  - Options selector: `li.select2-results__option`
- Allow a short extra delay after options appear before clicking the desired option.
- If you encounter flakiness on slower connections, increase the explicit wait (for example, up to 10–12 seconds) and keep a small post-appearance pause.

## Test Roles

- `tests/test_01_homepage.py`  
  Verifies the homepage opens and the title is correct.

- `tests/test_02_careers_blocks.py`  
  Navigates Company → Careers and verifies that the Careers page contains the Locations, Teams, and Life at Insider blocks. Minimal logic; no extra interactions beyond the requirement.

- `tests/test_03_qa_open_board.py`  
  Smoke test that opens the QA page, clicks “See all QA jobs”, and verifies the jobs board shell loads. Useful for isolating navigation or board boot issues.

- `tests/test_04_qa_filters_list_presence.py`  
  Full flow test: applies Location and Department filters, verifies the presence and contents of the job list, and checks that “View Role” redirects to a Lever application page.

## Constants

Expected values are defined in `tests/constants.py`:
```python
LOCATION = "Istanbul, Turkey"
DEPARTMENT = "Quality Assurance"
POSITION_CONTAINS = "Quality Assurance"
```

## Running Tips

- Use `-s` to see print outputs and any debug logs:
  ```bash
  pytest -s
  ```
- To rerun a failed test quickly:
  ```bash
  pytest -s tests/test_02_careers_blocks.py
  ```
- If dropdown options intermittently fail to appear in test_04, lengthen the explicit waits and keep a short pause after `li.select2-results__option` elements are detected before clicking.
