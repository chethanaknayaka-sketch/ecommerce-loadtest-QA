"""
First simple test to verify setup works
"""

def test_website_loads(driver):
    """Test that the website homepage loads"""
    driver.get("https://www.demoblaze.com/")
    
    # Get the page title
    title = driver.title
    print(f"Page title: {title}")
    
    # Assert the page loaded (title should not be empty)
    assert len(title) > 0, "Page title is empty"
    
    print("✅ Website loaded successfully!")

def test_url_is_correct(driver):
    """Test that the correct URL is loaded"""
    driver.get("https://www.demoblaze.com/")
    
    # Get current URL
    current_url = driver.current_url
    
    # Assert it contains 'demoblaze'
    assert "demoblaze" in current_url.lower()
    
    print(f"✅ Correct URL: {current_url}")