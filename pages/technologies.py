class technologies:
    def __init__(self,page):
        self.page = page
        self.Techno = page.locator('(//a[text()="Technologies"])[1]')
        self.commerce = page.locator('(//strong[text()="eCommerce Development"])[1]')
        self.m1 = page.locator('(//a[text()="Magento Development"])[1]')
        self.m2 = page.locator('(//a[text()="Opencart Development"])[1]')
        self.m3 = page.locator('(//a[text()="Codeigniter Development"])[1]')
        self.m4 = page.locator('(//a[text()="WordPress Development"])[1]')
        self.m5 = page.locator('(//a[text()="Big Commerce"])[1]')
        self.m6 = page.locator('(//a[text()="Shopify Development"])[1]')
        self.m7 = page.locator('(//a[text()="CS-Cart Development"])[1]')
        self.m8 = page.locator('(//a[text()="Node JS Development"])[1]')
        self.m9 = page.locator('(//a[@href="https://www.tranktechnologies.com/nopcommerce-design-and-development-company"])[1]')
        self.m10 = page.locator('(//a[text()="Woo Commerce"])[1]')
        self.m11 = page.locator('(//a[text()="Laravel Development"])[1]')
        self.m12 = page.locator('(//a[text()="Prestashop Development"])[1]')
        self.m13 = page.locator('(//a[text()="Drupal Development"])[1]')
        self.m14 = page.locator('(//a[text()="Wix Development"])[1]')
        self.m15 = page.locator('(//a[text()="Joomla Development"])[1]')
        self.m16 = page.locator('(//a[text()="React JS Development"])[1]')
        self.m17 = page.locator('(//a[text()="Express JS Development"])[1]')

        self.M =[self.m1,self.m2,self.m3,self.m4,self.m5,self.m6,self.m7,self.m8,self.m9,self.m10,self.m11,self.m12,self.m13,self.m14,self.m15,self.m16,self.m17]

        self.Mobile = page.locator('(//strong[text()="Mobile App Development"])[1]')
        self.d1 = page.locator('(//a[@href="https://www.tranktechnologies.com/react-native-mobile-app-development"])[1]')
        self.d2 = page.locator('(//a[@href="https://www.tranktechnologies.com/enterprise-mobile-app-development"])[1]')
        self.d3 = page.locator('(//a[@href="https://www.tranktechnologies.com/xamarin-mobile-app-development"])[1]')
        self.d4 = page.locator('(//a[@href="https://www.tranktechnologies.com/kotlin-mobile-app-development"])[1]')
        self.d5 = page.locator('(//a[@href="https://www.tranktechnologies.com/flutter-mobile-app-development"])[1]')
        self.d6 = page.locator('(//a[@href="https://www.tranktechnologies.com/ionic-mobile-app-development"])[1]')
        self.d7 = page.locator('(//a[@href="https://www.tranktechnologies.com/swift-mobile-app-development"])[1]')
        self.d8 = page.locator('(//a[@href="https://www.tranktechnologies.com/appointment-booking-development"])[1]')

        self.D=[self.d1,self.d2,self.d3,self.d4,self.d5,self.d6,self.d7,self.d8]

       
        self.ai_link = page.locator('(//strong[text()="Artificial Intelligence"])[1]')

    def commerce_options_select(self):
        for option in self.M:
            self.Techno.hover()
            self.commerce.hover()
            option.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()

    def mobile_options_select(self):
        for option in self.D:
            self.Techno.hover()
            self.Mobile.hover()
            option.click()
            self.page.wait_for_load_state("domcontentloaded", timeout=60000)
            self.page.go_back()

    def open_ai_and_go_back(self):
         self.Techno.hover()
         self.ai_link.click()
         self.page.wait_for_load_state("load")
         self.page.go_back()

                
                
                
            


