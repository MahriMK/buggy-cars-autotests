from components.rating_table import RatingTable

class MakePage:
    def __init__(self, page):
        self.page = page
        self.table = RatingTable(page, {"Model": 2, "Rank": 3, "Votes": 4})

    def open(self):
        self.page.goto("/make/ckl2phsabijs71623vk0")
        