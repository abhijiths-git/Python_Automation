class ExamplePage:
    """Page Object Model for the Example Domain homepage."""

    def __init__(self, page):
        self.page = page
        self.url = "https://the-internet.herokuapp.com/"
        self.heading = page.locator("h1")

    def navigate(self):
        self.page.goto(self.url)

    def get_heading_text(self):
        return self.heading.inner_text()