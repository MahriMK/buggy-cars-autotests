import re
import pytest
from playwright.sync_api import expect

@pytest.mark.xfail(raises=AssertionError, reason="profile page does not open by direct link, redirects to the home page")
def test_profile_opens_by_direct_link(logged_in_page, profile_page, test_data):
    profile_page.open()
    expect(profile_page.first_name).to_have_value(test_data['first_name'])
    expect(logged_in_page).to_have_url(re.compile(r'/profile$'))
