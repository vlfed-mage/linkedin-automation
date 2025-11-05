import time
import os
from playwright.sync_api import sync_playwright

def run_linkedin_automation():
    debug_mode = os.getenv('DEBUG', 'false').lower() == 'true'
    headless_mode = not debug_mode
    slow_motion_delay = 500 if debug_mode else 0

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=headless_mode, slow_mo=slow_motion_delay)
        page = browser.new_page()

        # Navigate to LinkedIn search page
        search_url = 'searched page link'
        page.goto(search_url, wait_until='domcontentloaded')
        print("Navigated to LinkedIn search page")

        # Wait for login form to appear
        page.wait_for_selector('input[id="username"]', timeout=10000)

        # Login
        print("Filling in credentials...")
        page.fill('input[id="username"]', "email@gmail.com")
        page.fill('input[id="password"]', "password")

        print("Clicking Sign in button...")
        page.click('button[type="submit"]', timeout=20000)
        print("Clicked login button")

        # Wait for search results to load
        try:
            page.wait_for_load_state('networkidle', timeout=30000)
            print("Search results page loaded")
        except Exception as e:
            print(f"Page load timeout: {str(e)}")
            time.sleep(3)

        def add_contacts():
            # Find all "Invite" buttons and click them one by one
            # Re-query buttons each time to avoid stale elements
            clicked_count = 0

            while True:
                # Re-query buttons each iteration
                invite_buttons = page.locator('button[aria-label^="Invite"]')
                button_count = invite_buttons.count()

                if button_count == 0:
                    print(f"No more invite buttons found. Total clicked: {clicked_count}")
                    break

                print(f"Found {button_count} invite buttons remaining")

                try:
                    # Always click the first button (since DOM updates after each click)
                    first_button = invite_buttons.first
                    aria_label = first_button.get_attribute('aria-label')
                    print(f"Processing button: {aria_label}")

                    # Scroll into view and wait for button to be ready
                    first_button.scroll_into_view_if_needed()
                    first_button.wait_for(state='visible', timeout=5000)
                    first_button.click(timeout=5000)
                    clicked_count += 1
                    print(f"Clicked invite button (total: {clicked_count})")

                    # Wait for button state to change (Invite -> Pending)
                    page.wait_for_timeout(800)

                except Exception as e:
                    print(f"Error processing button: {str(e)}")
                    # If we can't click, break to avoid infinite loop
                    break

        # Check if there's a next page button
        next_button = page.locator('button[data-testid="pagination-controls-next-button-visible"]')
        has_next_page = next_button.count() > 0

        if has_next_page:
            while True:
                add_contacts()

                # Check if next button is still enabled
                try:
                    if next_button.is_disabled(timeout=5000):
                        print("Reached last page")
                        break
                except Exception as e:
                    print(f"No more pages available: {str(e)}")
                    break

                print("Navigating to next page...")
                try:
                    next_button.scroll_into_view_if_needed()
                    next_button.click(timeout=3000)
                except Exception as e:
                    print(f"Cannot navigate to next page: {str(e)}")
                    break

                # Wait for new page to load
                try:
                    page.wait_for_load_state('networkidle', timeout=15000)
                except Exception as e:
                    print(f"Page load timeout on next page: {str(e)}")
                    time.sleep(2)
        else:
            add_contacts()

        browser.close()

if __name__ == '__main__':
    run_linkedin_automation()
