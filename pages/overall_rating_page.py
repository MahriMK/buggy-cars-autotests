from components.pagination import Pagination
from components.rating_table import RatingTable

class OverallRatingPage:
    def __init__(self, page):
        self.page = page
        self.pagination = Pagination(page)
        self.table = RatingTable(page)

    def open(self):
        self.page.goto('/overall')
        self.pagination.root.wait_for()
