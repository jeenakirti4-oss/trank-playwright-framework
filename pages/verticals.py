class vertical:
    def __init__(self, page):
        self.page = page
        self.verticals = page.locator('(//a[text()="Verticals"])[1]')
        self.trading = page.locator('//strong[text()="Trading"]')

        self.t1 = page.locator('(//a[text()="Stock Trading"])[1]')
        self.t2 = page.locator('//a[text()="Algo Trading"]')
        self.t3 = page.locator('//a[text()="Paper Trading"]')
        self.t4 = page.locator(
            '(//a[@href="https://www.tranktechnologies.com/custom-trading-software-development-company"])[1]'
        )
        self.t5 = page.locator('(//a[text()="CFD Trading"])[1]')
        self.t6 = page.locator('(//a[text()="Web Portal Trading"])[1]')
        self.t7 = page.locator(
            '(//a[@href="https://www.tranktechnologies.com/stock-trading-development-in-massachusetts"])[1]'
        )

        self.trading_option = [
            self.t1,
            self.t2,
            self.t3,
            self.t4,
            self.t5,
            self.t6,
            self.t7,
        ]

         #Retail&e-commerce
        self.recom = page.locator('//strong[text()="Retail and Ecommerce"]')
        self.re2= page.locator('(//a[@href="https://www.tranktechnologies.com/ecommerce-web-development-company"])[1]')
        self.re1 = page.locator('//a[text()="eCommerce App Development"]')

        self.R =[self.re2,self.re1]

        #Healthcare
        
        self.H1 = page.locator('(//li[@data-id="healthcare"])[1]')
        self.N1 = page.locator('(//a[@href="https://www.tranktechnologies.com/diet-and-nutrition-app-developement"])[1]')
        self.N2 = page.locator('(//a[@href="https://www.tranktechnologies.com/health-tracking-app"])[1]')

        self.H = [self.N1,self.N2]

        #Fintech
        self.Fin= page.locator('//li[@data-id="fintech"]')
        self.soft1 = page.locator('(//a[@href="https://www.tranktechnologies.com/pos-software-development-company"])[1]')
        self.soft2 = page.locator('(//a[text()="Crypto"])[1]')
        self.F =[self.soft1,self.soft2]

        ##Custom App

        self.cust = page.locator('(//strong[text()="Custom App"])[1]')
        self.f1 = page.locator('(//a[@href="https://www.tranktechnologies.com/desktop-application-development-company"])[1]')
        self.f2 = page.locator('(//a[text()="CRM Development"])[1]')
        self.f3 = page.locator('(//a[text()="HRM Development"])[1]')
        self.f4 = page.locator('(//a[text()="ERP App Development"])[1]')
        self.f5 = page.locator('(//a[text()="Travel"])[1]')
        self.f6 = page.locator('(//a[text()="E-Learning"])[1]')
        self.f7 = page.locator('(//a[text()="Dating App Development"])[1]')
        self.f8 = page.locator('(//a[text()="Real Estate"])[1]')
        self.f9 = page.locator('(//a[text()="CRM Development USA"])[1]')

        self.C =[self.f1,self.f2,self.f3,self.f4,self.f5,self.f6,self.f7,self.f8,self.f9]

        
                
        

    def trading_options_clicking(self):
        for option in self.trading_option:
            self.verticals.hover()
            self.trading.hover()
            option.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()
            

    def Retail_option_select(self):
        for option in self.R:
            self.verticals.hover()
            self.recom.hover()
            option.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()

    def Health_option_select(self):
        for option in self.H:
            self.verticals.hover()
            self.H1.hover()
            option.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()

    def Fintech_option_select(self):
        for option in self.F:
            self.verticals.hover()
            self.Fin.hover()
            option.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()

    def Custom_option_select(self):
        for option in self.C:
            self.verticals.hover() 
            self.cust.hover()
            option.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()
             

        
              
