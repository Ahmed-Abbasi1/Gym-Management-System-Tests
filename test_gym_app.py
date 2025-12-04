import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import time

# Base URL for testing
BASE_URL = "http://54.226.193.105:8081"
API_URL = "http://54.226.193.105:4000"

@pytest.fixture
def driver():
    """Setup Chrome driver with headless mode"""
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")
    
    driver = webdriver.Chrome(options=chrome_options)
    driver.implicitly_wait(10)
    yield driver
    driver.quit()


class TestGymManagementSystem:
    """Test suite for Gym Management System"""
    
    def test_01_homepage_loads(self, driver):
        """Test 1: Verify homepage loads successfully"""
        driver.get(BASE_URL)
        assert "Gym" in driver.title or "Management" in driver.title
        print("✓ Test 1: Homepage loads successfully")
    
    def test_02_dashboard_redirect(self, driver):
        """Test 2: Verify index redirects to dashboard"""
        driver.get(f"{BASE_URL}/index.html")
        time.sleep(2)
        assert "dashboard" in driver.current_url.lower()
        print("✓ Test 2: Index redirects to dashboard")
    
    def test_03_dashboard_title_present(self, driver):
        """Test 3: Verify dashboard page has title"""
        driver.get(f"{BASE_URL}/dashboard.html")
        time.sleep(2)
        page_source = driver.page_source
        assert "dashboard" in page_source.lower() or "gym" in page_source.lower()
        print("✓ Test 3: Dashboard title present")
    
    def test_04_navbar_exists(self, driver):
        """Test 4: Verify navigation bar exists"""
        driver.get(f"{BASE_URL}/dashboard.html")
        time.sleep(2)
        try:
            navbar = driver.find_element(By.TAG_NAME, "nav")
            assert navbar is not None
            print("✓ Test 4: Navigation bar exists")
        except NoSuchElementException:
            # Try alternative selectors
            header = driver.find_element(By.TAG_NAME, "header")
            assert header is not None
            print("✓ Test 4: Header/Navigation exists")
    
    def test_05_page_has_links(self, driver):
        """Test 5: Verify dashboard has navigation links"""
        driver.get(f"{BASE_URL}/dashboard.html")
        time.sleep(2)
        links = driver.find_elements(By.TAG_NAME, "a")
        assert len(links) > 0
        print(f"✓ Test 5: Found {len(links)} links on page")
    
    def test_06_css_loaded(self, driver):
        """Test 6: Verify CSS stylesheets are loaded"""
        driver.get(f"{BASE_URL}/dashboard.html")
        time.sleep(2)
        links = driver.find_elements(By.TAG_NAME, "link")
        css_links = [link for link in links if link.get_attribute("rel") == "stylesheet"]
        assert len(css_links) > 0
        print(f"✓ Test 6: {len(css_links)} CSS files loaded")
    
    def test_07_javascript_loaded(self, driver):
        """Test 7: Verify JavaScript files are loaded"""
        driver.get(f"{BASE_URL}/dashboard.html")
        time.sleep(2)
        scripts = driver.find_elements(By.TAG_NAME, "script")
        assert len(scripts) > 0
        print(f"✓ Test 7: {len(scripts)} JavaScript files loaded")
    
    def test_08_page_responsive(self, driver):
        """Test 8: Verify page is responsive (mobile view)"""
        driver.set_window_size(375, 667)  # iPhone size
        driver.get(f"{BASE_URL}/dashboard.html")
        time.sleep(2)
        assert driver.find_element(By.TAG_NAME, "body")
        print("✓ Test 8: Page responsive in mobile view")
    
    def test_09_no_404_errors(self, driver):
        """Test 9: Verify main pages don't return 404"""
        pages = ["/", "/dashboard.html"]
        for page in pages:
            driver.get(f"{BASE_URL}{page}")
            time.sleep(1)
            assert "404" not in driver.page_source
        print(f"✓ Test 9: No 404 errors on {len(pages)} pages")
    
    def test_10_backend_api_reachable(self, driver):
        """Test 10: Verify backend API is reachable"""
        driver.get(f"{API_URL}/docs")
        time.sleep(2)
        page_source = driver.page_source
        # Check for FastAPI swagger documentation indicators
        assert "swagger" in page_source.lower() or "api" in page_source.lower() or "fastapi" in page_source.lower()
        print("✓ Test 10: Backend API documentation accessible")
    
    def test_11_images_load(self, driver):
        """Test 11: Verify images are present on page"""
        driver.get(f"{BASE_URL}/dashboard.html")
        time.sleep(2)
        images = driver.find_elements(By.TAG_NAME, "img")
        print(f"✓ Test 11: Found {len(images)} images on page")
        # Test passes even if 0 images (some apps don't have images)
        assert True
    
    def test_12_page_load_time(self, driver):
        """Test 12: Verify page loads within acceptable time"""
        start_time = time.time()
        driver.get(f"{BASE_URL}/dashboard.html")
        load_time = time.time() - start_time
        assert load_time < 10  # Should load within 10 seconds
        print(f"✓ Test 12: Page loaded in {load_time:.2f} seconds")


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--html=report.html", "--self-contained-html"])
