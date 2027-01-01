class portfoliopage:
    def __init__(self, page):
        self.page = page
        self.portfolio = page.locator('(//a[@href="https://www.tranktechnologies.com/portfolio"])[1]')
                                      
        self.icshm = page.locator('(//a[@href="https://www.icshomework.in/"])')
        self.wiph = page.locator('(//a[@href="https://www.wingspharma.com/"])')
        self.aran = page.locator('(//a[@href="https://arenasonipat.com/"])')
        self.ho360 = page.locator('(//a[@href="https://home360stores.com/"])')
        self.clme = page.locator('(//a[text()="View More"])[5]')
        self.coca = page.locator('(//a[@href="https://cordscable.tranktechnologies.com/"])')
        self.P = [self.icshm, self.wiph, self.aran, self.ho360, self.clme, self.coca]

    def portfolio_open(self):
        self.portfolio.click(no_wait_after=True)
        self.page.wait_for_load_state("domcontentloaded", timeout=60000)

    def portfolio_select_option(self):
        for i in self.P:
            with self.page.context.expect_page() as new_page_info:
             i.click()
             new_tab = new_page_info.value
            new_tab.wait_for_load_state("domcontentloaded", timeout=60000)
            new_tab.close()
            