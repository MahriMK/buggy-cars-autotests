class ProfilePage:
    def __init__(self, page):
        self.page = page
        self.username = page.locator('#username')
        self.first_name = page.locator('#firstName')
        self.last_name = page.locator('#lastName')

    def open(self):
        self.page.goto('/profile')
