import os

import pytest
from dotenv import load_dotenv
from playwright.sync_api import expect
from pages.register_page import RegisterPage
from pages.home_page import HomePage
from pages.overall_rating_page import OverallRatingPage
from components.header import Header
from pages.make_page import MakePage
from pages.model_page import ModelPage
from pages.profile_page import ProfilePage

load_dotenv()


@pytest.fixture(scope="session")
def test_data():
    return {
        'username': 'user1221',
        'password': 'johNny123!',
        'first_name': 'John'
    }


def env_user(**fields):
    """Read account data from environment variables; skip the test if any of them is missing."""
    missing = [name for name in fields.values() if not os.environ.get(name)]
    if missing:
        pytest.skip(f"Missing environment variables: {', '.join(missing)}")
    return {key: os.environ[name] for key, name in fields.items()}


@pytest.fixture(scope="session")
def profile_user():
    """Separate account for profile data tests, so test_data stays untouched."""
    return env_user(
        username="PROFILE_USERNAME",
        password="PROFILE_PASSWORD",
        first_name="PROFILE_FIRST_NAME",
        last_name="PROFILE_LAST_NAME",
    )


@pytest.fixture(scope="session")
def password_change_user():
    """Separate account for password change tests."""
    return env_user(
        username="PASSWORD_CHANGE_USERNAME",
        password="PASSWORD_CHANGE_PASSWORD",
        new_password="PASSWORD_CHANGE_NEW_PASSWORD",
    )


def log_in(page, test_data):
    """Open the home page and log in through the Header component."""
    page.goto("/")
    Header(page).login(test_data['username'], test_data['password'])
    expect(page.get_by_role("link", name="Logout")).to_be_visible()


@pytest.fixture
def logged_in_page(page, test_data):
    """A page where the user is already logged in."""
    log_in(page, test_data)
    return page


def restore_profile_names(page, user):
    """Put the original first and last name back through the profile form."""
    profile_page = ProfilePage(page)
    page.goto("/")
    # Enter instead of click: a long name can push the Profile link off screen (BUG-028)
    profile_page.header.profile_link.press("Enter")
    expect(profile_page.username).to_have_value(user['username'])
    profile_page.first_name.fill(user['first_name'])
    profile_page.last_name.fill(user['last_name'])
    profile_page.save()
    expect(profile_page.success_message).to_be_visible()


@pytest.fixture
def profile_logged_in_page(page, profile_user):
    """A page logged in as the profile account, for tests that save nothing."""
    log_in(page, profile_user)
    return page


@pytest.fixture
def profile_user_page(page, profile_user):
    """A page logged in as the profile account; names are restored before and after the test."""
    log_in(page, profile_user)
    restore_profile_names(page, profile_user)
    yield page
    restore_profile_names(page, profile_user)


@pytest.fixture(scope="session")
def auth_state(browser, base_url, test_data, tmp_path_factory):
    """Log in once and save the session to a temporary file (not stored in the repo)."""
    context = browser.new_context(base_url=base_url)
    page = context.new_page()
    log_in(page, test_data)
    path = tmp_path_factory.mktemp("auth") / "auth.json"
    context.storage_state(path=str(path))
    context.close()
    return str(path)

@pytest.fixture
def register_page(page):
    return RegisterPage(page)

@pytest.fixture
def home_page(page):
    return HomePage(page)

@pytest.fixture
def header(page):
    return Header(page)

@pytest.fixture
def overall_rating_page(page):
    return OverallRatingPage(page)

@pytest.fixture
def make_page(page):
    return MakePage(page)

@pytest.fixture
def model_page(page):
    return ModelPage(page)

@pytest.fixture
def profile_page(page):
    return ProfilePage(page)