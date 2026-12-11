"""AI draft for contact form missing subject validation."""
import pytest
from playwright.sync_api import expect


@pytest.mark.ui
def test_contact_without_subject_shows_error(page):
    page.goto("/contact")
    page.get_by_test_id("first-name").fill("Minh")
    page.get_by_test_id("last-name").fill("An")
    page.get_by_test_id("email").fill("minh.an@example.com")
    page.get_by_test_id("message").fill("This is a test message with more than fifty characters for validation.")
    page.get_by_test_id("contact-submit").click()
    expect(page.get_by_test_id("subject-error")).to_be_visible()
