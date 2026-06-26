def test_web_page_title(page):
    # 1. Navigate to a generic sample website
    url = "https://example.com"
    page.goto(url)
    
    # 2. Grab the main heading element text from the page
    heading_text = page.locator("h1").inner_text()
    
    # 3. Mathematically assert that the text matches expectations
    assert heading_text == "Example Domain"