from example_page import ExamplePage

def test_web_page_title(page):
    """Verify that the homepage main heading matches expectations."""
    
    web_app = ExamplePage(page)
    
    web_app.navigate()
    actual_heading = web_app.get_heading_text()
    
    assert actual_heading == "Welcome to the-internet"