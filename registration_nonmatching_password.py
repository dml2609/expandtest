from playwright.sync_api import sync_playwright, Page, expect

def test_sqa():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        #
        context = browser.new_context(ignore_https_errors=True)
        page: Page = context.new_page()
        page.goto("https://practice.expandtesting.com/register/")
        print(page.title())


        page.locator("#username").fill("manhlinh")
        page.wait_for_timeout(1000)
        
        page.locator("#password").fill("matkhau")
        page.wait_for_timeout(1000)
        
        page.locator("#confirmPassword").fill("password")
        page.wait_for_timeout(1000)
        
        page.locator("button[type='submit']").click()
        page.wait_for_timeout(10000)
        
        done_text = page.get_by_text("Passwords do not match.")
        print(done_text)
        expect(done_text).to_be_visible(timeout=10000)
        
        #done_text = page.get_by_text("An error occurred during registration. Please try again.")
        #print(done_text)
        #expect(done_text).to_be_visible(timeout=10000)
        
        '''
        done_text = page.get_by_text("Invalid username/password")
        print(done_text)
        expect(done_text).to_be_visible(timeout=10000)
        '''
        browser.close()
