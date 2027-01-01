class blog:
    def __init__(self,page):
        self.page = page
        self.blog_link = page.locator('(//a[text()="Blog"])[1]')
        

    
        self.b1 = page.locator('(//a[text()="App Development"])[3]')
        self.b2 = page.locator('(//a[text()="Artificial Intelligence"])[3]')
        self.b3 = page.locator('(//a[text()="Content Marketing"])[1]')
        self.b4 = page.locator('(//a[text()="CRM Development"])[3]')
        self.b5 = page.locator('(//a[text()="Digital Marketing"])[2]')
        self.b6 = page.locator('(//a[text()="ECommerce Development"])[5]')
        self.b7 = page.locator('(//a[text()="Email Marketing"])[2]')
        self.b8 = page.locator('(//a[text()="Graphic Design"])[3]')
        self.b9 = page.locator('(//a[text()="Software & IT Company"])[1]')
        self.b10 = page.locator('(//a[text()="Software Development"])[2]')
        self.b11 = page.locator('(//a[text()="UI UX Design"])[6]')
        self.b12 = page.locator('(//a[text()="Web Development"])[6]')

        self.Cate=[self.b1,self.b2,self.b3,self.b4,self.b5,self.b6,self.b7,self.b8,self.b9,self.b10,self.b11,self.b12]

    def open_blog(self):
        self.blog_link.click(no_wait_after=True)
        self.page.wait_for_load_state("domcontentloaded", timeout=60000)

    def blog_select_option(self):
        for option in self.Cate:
            option.scroll_into_view_if_needed()
            option.click()
            self.page.wait_for_load_state("domcontentloaded", timeout=60000)
            self.page.go_back(wait_until="domcontentloaded", timeout=60000)    

   

        

    
