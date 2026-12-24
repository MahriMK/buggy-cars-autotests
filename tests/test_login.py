import re
import pytest
from playwright.sync_api import expect

def test_profile_and_logout_visible_after_login(logged_in_page, header):
    expect(header.profile_link).to_be_visible()
    expect(header.logout_link).to_be_visible()

def test_open_profile_page(logged_in_page, header):
    header.open_profile()
    expect(logged_in_page).to_have_url(re.compile(r'/profile$'))

def test_logout_shows_login_form_again(logged_in_page, header):
    header.logout()
    expect(header.login_button).to_be_visible()

# TC-022
def test_first_name_shown_in_header_after_login(logged_in_page, header, test_data):
    expect(header.greeting).to_have_text(f"Hi, {test_data['first_name']}")

# CH-087
def test_error_message_disappears_after_successful_login(home_page, test_data):
    home_page.open()
    home_page.header.login(test_data['username'], "Wrong123!")
    expect(home_page.header.invalid_credentials_error).to_be_visible()
    home_page.header.login(test_data['username'], test_data['password'])
    expect(home_page.header.logout_link).to_be_visible()
    expect(home_page.header.invalid_credentials_error).to_be_hidden()

def test_login_with_wrong_password_shows_error(home_page, test_data):
    home_page.open()
    home_page.header.login(test_data['username'], "Wrong123!")
    expect(home_page.header.invalid_credentials_error).to_be_visible()

def test_login_with_unknown_username_shows_error(home_page, test_data):
    home_page.open()
    home_page.header.login("nouser-99999", test_data['password'])
    expect(home_page.header.invalid_credentials_error).to_be_visible()

@pytest.mark.parametrize("username_template, password_template", [
    (" {}", "{}"),
    ("{} ", "{}"),
    ("{}", " {}"),
    ("{}", "{} "),
], ids=["TC-028", "TC-029", "TC-030", "TC-031"])
def test_login_with_extra_space_shows_error(home_page, test_data, username_template, password_template):
    home_page.open()
    home_page.header.login(
        username_template.format(test_data['username']),
        password_template.format(test_data["password"])
    )
    expect(home_page.header.invalid_credentials_error).to_be_visible()

BROWSER_REQUIRED_MESSAGE = "Please fill out this field."

def test_login_with_empty_username_is_blocked(home_page, test_data):
    home_page.open()
    home_page.header.login('', test_data['password'])
    expect(home_page.header.login_input).to_have_js_property('validationMessage', BROWSER_REQUIRED_MESSAGE)

def test_login_with_empty_password_is_blocked(home_page, test_data):
    home_page.open()
    home_page.header.login(test_data["username"], "")
    expect(home_page.header.password_input).to_have_js_property('validationMessage', BROWSER_REQUIRED_MESSAGE)

def test_login_with_both_fields_empty_is_blocked(home_page, test_data):
    home_page.open()
    home_page.header.login("", "")
    expect(home_page.header.login_input).to_have_js_property('validationMessage', BROWSER_REQUIRED_MESSAGE)

def test_login_field_has_placeholder(home_page):
    home_page.open()
    expect(home_page.header.login_input).to_have_attribute("placeholder", "Login")

@pytest.mark.xfail(raises=AssertionError, reason="BUG-004: password field has no placeholder")
def test_password_field_has_placeholder(home_page):
    home_page.open()
    expect(home_page.header.password_input).to_have_attribute("placeholder", "Password")

def test_password_field_is_masked(home_page):
    home_page.open()
    expect(home_page.header.password_input).to_have_attribute("type", "password")

# CH-091/1
def test_login_with_enter_key(home_page, test_data):
    home_page.open()
    home_page.header.login_input.fill(test_data['username'])
    home_page.header.password_input.fill(test_data['password'])
    home_page.header.password_input.press('Enter')
    expect(home_page.header.logout_link).to_be_visible()

# CH-091/2
def test_session_is_kept_after_reload(logged_in_page, header, test_data):
    logged_in_page.reload()
    expect(header.greeting).to_have_text(f"Hi, {test_data['first_name']}")
    expect(header.login_button).to_be_hidden()

# CH-091/3
def test_logout_returns_header_to_guest_state(logged_in_page, header):
    header.logout()
    expect(header.login_button).to_be_visible()
    expect(header.login_input).to_have_value('')
    expect(header.password_input).to_have_value('')
    expect(header.register_link).to_be_visible()
    expect(header.profile_link).to_be_hidden()
    assert logged_in_page.evaluate("localStorage.getItem('token')") is None

# CH-091/6
def test_login_form_tab_order(home_page, page):
    home_page.open()
    header = home_page.header
    header.login_input.focus()
    for element in [header.password_input, header.login_button, header.register_link]:
        page.keyboard.press('Tab')
        expect(element).to_be_focused()
