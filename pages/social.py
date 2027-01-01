class socialpage:
    def __init__(self,page):
        self.page = page
        self.about = page.locator('(//a[@href="https://www.tranktechnologies.com/about"])[1]')
    
        page.wait_for_load_state('domcontentloaded')

        self.social_media_links = [
        self.page.locator('//a[@href="https://www.facebook.com/TrankTechnologies"]'),
        self.page.locator('//a[@href="https://in.linkedin.com/company/trank-technologies-official"]'),
        self.page.locator('//a[@href="https://www.instagram.com/tranktechnologies/"]'),
        self.page.locator('//a[@href="https://in.pinterest.com/tranktechnologies12/"]'),
        self.page.locator('//a[@href="https://twitter.com/tranktechno"]'),
        self.page.locator('//a[@href="https://www.youtube.com/channel/UCWu1Y-tfrXf-Utpaft830Cg"]'),
        self.page.locator('//a[@href="https://www.quora.com/profile/Trank-Technologies-1"]'),
        ]

    def social_open(self):
        self.about.click(no_wait_after=True)
        self.page.wait_for_load_state("domcontentloaded", timeout=60000)

    def socialmedia_pages(self):
        for i in self.social_media_links:
            with self.page.context.expect_page() as new_page_info:
             i.click()
            new_tab = new_page_info.value
            new_tab.wait_for_load_state("load")
            


        