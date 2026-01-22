from playwright.sync_api import Page,expect

def test_login_pw(page:Page)-> None:
    page.goto("https://www.baidu.com")
    current_url = page.url
    assert "baidu" in current_url
    current_title = page.title()
    assert "百度一下" in current_title
    page.screenshot(path="baidu.png")
    expect(page).to_have_title("百度一下，你就知道")