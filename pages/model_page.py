class ModelPage:
    def __init__(self, page):
        self.page = page
        self.login_to_vote_message = page.get_by_text("You need to be logged in to vote.")
        self.vote_button = page.get_by_role("button", name='Vote')

    def open(self):
        self.page.goto("/model/ckl2phsabijs71623vk0%7Cckl2phsabijs71623vqg")
        self.page.get_by_role("heading", name="Specification").wait_for()

    