from pages.feature_page import FeaturePage

def test_p17_google_images_via_click(page):
    feature = FeaturePage(page)
    feature.open('https://www.google.com')
    feature.search('ai art')
    feature.wait_for_results()
    feature.click_element()
    feature.screenshot('result.png')