from components.pagination import Pagination
from components.rating_table import RatingTable

class OverallRatingPage:
    def __init__(self, page):
        self.page = page
        self.pagination = Pagination(page)
        self.table = RatingTable(
            page, {"Make": 2, "Model": 3, "Rank": 4, "Votes": 5, "Engine": 6}
        )

    def open(self):
        self.page.goto('/overall')
        self.pagination.root.wait_for()
