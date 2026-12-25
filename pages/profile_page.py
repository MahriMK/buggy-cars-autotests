from playwright.sync_api import expect
from components.header import Header


class ProfilePage:
    def __init__(self, page):
        self.page = page
        self.header = Header(page)
        self.username = page.locator('#username')
        self.first_name = page.locator('#firstName')
        self.last_name = page.locator('#lastName')
        self.save_button = page.get_by_role('button', name='Save')
        self.success_message = page.get_by_text('The profile has been saved successful').filter(visible=True)

    def open_by_direct_link(self):
        self.page.goto('/profile')

    def open_from_header(self):
        self.page.goto('/')
        self.header.open_profile()
        expect(self.username).not_to_have_value('')

    def save(self):
        self.save_button.click()

    def error_with_text(self, text):
        return self.page.get_by_text(text)
