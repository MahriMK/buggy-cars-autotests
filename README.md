# Autotests for Buggy Cars Rating

[![Tests](https://github.com/MahriMK/buggy-cars-autotests/actions/workflows/tests.yml/badge.svg)](https://github.com/MahriMK/buggy-cars-autotests/actions/workflows/tests.yml)

A test automation practice project for the [Buggy Cars Rating](https://buggy.justtestit.org/) website.
The tests are written in Python with Playwright and pytest, using the Page Object and Page Element patterns.
Many of them come from my own manual test cases and bug reports.
Tests run automatically in GitHub Actions after every `git push`.

## Tech stack

- Python 3.13
- Playwright (pytest-playwright)
- pytest, pytest-html
- GitHub Actions

## Project structure

```text
├── .github/workflows/tests.yml   # runs the tests in GitHub Actions
├── components/                   # Page Elements: repeating page blocks
│   ├── card.py                   #   a card on the home page
│   ├── header.py                 #   site header (login, Register, Profile, Logout, logo)
│   ├── pagination.py             #   pagination panel
│   └── rating_table.py           #   table with sortable columns
├── pages/                        # Page Objects: site pages
│   ├── home_page.py
│   ├── make_page.py              #   Popular Make page
│   ├── model_page.py             #   model page (voting)
│   ├── overall_rating_page.py
│   └── register_page.py
├── tests/
│   ├── test_browser_state.py     # cookies, storage, saved login state
│   ├── test_comments.py          # View More link
│   ├── test_header.py            # logo click
│   ├── test_home.py              # home page and card clicks
│   ├── test_login.py             # login, logout, invalid and empty input
│   ├── test_pagination.py        # pagination
│   ├── test_register.py          # registration and field validation
│   ├── test_sorting.py           # table sorting
│   └── test_voting.py            # voting (guest)
├── conftest.py                   # fixtures
├── pytest.ini                    # pytest settings
└── requirements.txt
```

## How to run

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
playwright install chromium
pytest
```

Useful options:

```bash
pytest --headed                  # with a visible browser window
pytest -m smoke                  # smoke tests only
pytest tests/test_register.py    # a single file
pytest --html=report.html --self-contained-html   # HTML report
pytest --runxfail                # show known bugs as real failures
```

## Design

- **Page Object**: one class per page. It holds locators and user actions; checks stay in the tests.
- **Page Element**: a repeating block (header, pagination, card, table) is one class with its own `root` locator and is connected to the pages that contain it.
- **Waiting**: the tests rely on Playwright auto-waiting and `expect`. Where the site is slow (table loading, sorting), the page or component waits for the right event instead of using fixed pauses.

## What is covered

About 77 tests.

- Home page: headings, blocks, header elements, clicks on card image, title, description and free area.
- Registration: navigation, cancel, existing login, mismatched passwords, invalid passwords (one broken rule per password), empty required fields, a login made of spaces.
- Login and logout: profile and logout links, opening the profile, wrong password, unknown login, extra spaces, empty fields, placeholders, password mask, logging out.
- Header: logo click on several pages.
- Pagination: next and previous, manual page input, boundary pages, out-of-range and invalid input, last page.
- Sorting: all columns on the Overall Rating page, Model and Votes on the Popular Make page.
- Comments: the View More link.
- Voting: a guest cannot vote and sees the login message.
- Browser: cookies, localStorage and sessionStorage, saved login state.

Tests that come from manual test cases carry the case number in their parameters (`TC-016`, `TC-020`, etc.).

## Known site bugs

Tests for found bugs are written with the **correct** expected result and marked
`xfail(raises=AssertionError)` with the bug number. When a bug is fixed, pytest reports
that the test unexpectedly passed, and the mark can be removed.

| Bug | Problem |
|---|---|
| BUG-004 | The password field in the login form has no placeholder |
| BUG-005, 006, 007 | Card title, description and free area are not links |
| BUG-008 | Logo on the Popular Make page does not open the home page |
| BUG-010 | Manual input of the boundary pages 1 and 5 does nothing |
| BUG-011 | A page number above the maximum opens an empty page |
| BUG-012 | Next stays active on the last page |
| BUG-013 | Next after manual input opens a wrong page (31 instead of 4) |
| BUG-016, 018 | Sorting by Model does nothing and by Votes is random on the Popular Make page |
| BUG-019 | Rank is sorted as text (1, 10, 11...) |

## Not automated on purpose

- Visual checks (layout, alignment, broken images): better done manually.
- Sorting by Rank on the Popular Make page: the default order is already correct, so an order check would not catch the bug.
- Cases that create users or votes on the shared site (successful registration, voting while logged in, names made of spaces, a Cyrillic login).
- Messages that only exist as browser tooltips are checked through the field state, not the text on the page.

## Reports and diagnostics

- Full-page screenshots and traces are saved only for failed tests (the `test-results/` folder).
- Open a trace: `playwright show-trace path/to/trace.zip`.
- In GitHub Actions the `report.html` report and the files of failed tests are saved as artifacts
  for 7 days (the run page, the **Artifacts** block).