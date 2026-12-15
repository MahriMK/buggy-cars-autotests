from playwright.sync_api import expect

def test_guest_cannot_vote_and_sees_login_message(model_page):
    model_page.open()
    expect(model_page.login_to_vote_message).to_be_visible()
    expect(model_page.vote_button).to_have_count(0)
