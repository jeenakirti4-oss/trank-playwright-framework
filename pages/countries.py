class countrypage:
    def __init__(self, page):
        self.page = page
        self.countries= page.locator('(//select[@id="countrySelector"])[1]')

    def countries_click(self):
        self.countries.click()
        
    def select_country(self, country_value):
        self.countries.select_option(value=country_value)
        self.page.wait_for_load_state("domcontentloaded", timeout=60000)


        