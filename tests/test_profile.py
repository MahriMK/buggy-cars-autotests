import re
import pytest
from playwright.sync_api import expect

# TC-085
@pytest.mark.xfail(raises=AssertionError, reason="BUG-022: profile page does not open by direct link, redirects to the home page")
def test_profile_opens_by_direct_link(logged_in_page, profile_page, test_data):
    profile_page.open_by_direct_link()
    expect(profile_page.first_name).to_have_value(test_data['first_name'])
    expect(logged_in_page).to_have_url(re.compile(r'/profile$'))

# TC-084
def test_profile_link_opens_profile_with_user_data(profile_logged_in_page, profile_page, profile_user):
    profile_page.open_from_header()
    expect(profile_page.first_name).to_have_value(profile_user['first_name'])
    expect(profile_logged_in_page).to_have_url('/profile')

# TC-086
@pytest.mark.xfail(raises=AssertionError, reason="BUG-023: profile page redirects to the home page after reload")
def test_profile_stays_open_after_reload(profile_logged_in_page, profile_page, profile_user):
    profile_page.open_from_header()
    expect(profile_page.first_name).to_have_value(profile_user['first_name'])
    profile_logged_in_page.reload()
    expect(profile_page.first_name).to_have_value(profile_user['first_name'])
    expect(profile_logged_in_page).to_have_url('/profile')

# TC-087
def test_profile_is_not_available_for_guest(page, profile_page):
    profile_page.open_by_direct_link()
    expect(page).to_have_url('/')
    expect(profile_page.header.login_button).to_be_visible()
    expect(profile_page.first_name).to_be_hidden()

# TC-088
def test_basic_fields_show_registration_data(profile_logged_in_page, profile_page, profile_user):
    profile_page.open_from_header()
    expect(profile_page.username).to_have_value(profile_user['username'])
    expect(profile_page.first_name).to_have_value(profile_user['first_name'])
    expect(profile_page.last_name).to_have_value(profile_user['last_name'])

# TC-089
def test_login_field_is_not_editable(profile_logged_in_page, profile_page):
    profile_page.open_from_header()
    expect(profile_page.username).to_be_disabled()

# TC-090
def test_changed_first_name_is_saved_and_shown_in_header(profile_user_page, profile_page):
    profile_page.open_from_header()
    profile_page.first_name.fill("Anna")
    profile_page.save()
    expect(profile_page.success_message).to_be_visible()
    profile_page.open_from_header()
    expect(profile_page.first_name).to_have_value("Anna")
    expect(profile_page.header.greeting).to_have_text("Hi, Anna")

# TC-091
def test_changed_last_name_is_saved(profile_user_page, profile_page):
    profile_page.open_from_header()
    profile_page.last_name.fill("Brown")
    profile_page.save()
    expect(profile_page.success_message).to_be_visible()
    profile_page.open_from_header()
    expect(profile_page.last_name).to_have_value("Brown")

@pytest.mark.parametrize(
    "field, error",
    [("first_name", "First Name is required"), ("last_name", "Last Name is required")],
    ids=["TC-092", "TC-093"],
)
def test_empty_name_field_shows_error_and_blocks_save(profile_logged_in_page, profile_page, field, error):
    profile_page.open_from_header()
    getattr(profile_page, field).fill("")
    expect(profile_page.error_with_text(error)).to_be_visible()
    expect(profile_page.save_button).to_be_disabled()

@pytest.mark.xfail(raises=AssertionError, reason="BUG-024, BUG-025: name fields accept spaces only")
@pytest.mark.parametrize(
    "field, error",
    [("first_name", "First Name is required"), ("last_name", "Last Name is required")],
    ids=["TC-094", "TC-095"],
)
def test_spaces_only_name_shows_error(profile_logged_in_page, profile_page, field, error):
    profile_page.open_from_header()
    getattr(profile_page, field).fill("   ")
    expect(profile_page.error_with_text(error)).to_be_visible()

@pytest.mark.xfail(raises=AssertionError, reason="BUG-026, BUG-027: leading and trailing spaces are not trimmed on save")
@pytest.mark.parametrize(
    "field, value",
    [("first_name", "Anna"), ("last_name", "Smith")],
    ids=["TC-096", "TC-097"],
)
def test_name_is_saved_without_surrounding_spaces(profile_user_page, profile_page, field, value):
    profile_page.open_from_header()
    getattr(profile_page, field).fill(f" {value} ")
    profile_page.save()
    expect(profile_page.success_message).to_be_visible()
    profile_page.open_from_header()
    expect(getattr(profile_page, field)).to_have_value(value)

@pytest.mark.parametrize(
    "field, value",
    [("first_name", "123_{}Анна"), ("last_name", "123_{}Иванов")],
    ids=["TC-098", "TC-099"],
)
def test_name_with_various_characters_is_saved(profile_user_page, profile_page, field, value):
    profile_page.open_from_header()
    getattr(profile_page, field).fill(value)
    profile_page.save()
    expect(profile_page.success_message).to_be_visible()
    profile_page.open_from_header()
    expect(getattr(profile_page, field)).to_have_value(value)

# TC-100
def test_one_character_names_are_saved(profile_user_page, profile_page):
    profile_page.open_from_header()
    profile_page.first_name.fill("A")
    profile_page.last_name.fill("B")
    profile_page.save()
    expect(profile_page.success_message).to_be_visible()
    profile_page.open_from_header()
    expect(profile_page.first_name).to_have_value("A")
    expect(profile_page.last_name).to_have_value("B")

# TC-101
@pytest.mark.xfail(raises=AssertionError, reason="BUG-028: long first name pushes Profile and Logout out of the header")
def test_long_first_name_keeps_header_links_visible(profile_user_page, profile_page):
    profile_page.open_from_header()
    profile_page.first_name.fill("W" * 250)
    profile_page.save()
    expect(profile_page.success_message).to_be_visible()
    profile_user_page.goto('/')
    expect(profile_page.header.profile_link).to_be_in_viewport()
    expect(profile_page.header.logout_link).to_be_in_viewport()
