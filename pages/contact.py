class contactpage:
    def __init__(self, page):
        self.page = page
        self.contact_link = page.locator('(//a[@href="https://www.tranktechnologies.com/contact-us"])[1]')
        self.name_input = page.locator('(//input[@placeholder="Your Name"])[2]')
        self.email_input = page.locator('(//input[@placeholder="Your Mail"])[2]')
        self.company_input = page.locator('(//input[@placeholder="Your Company"])[2]')
        self.service_select = page.locator('(//select[@name="service"])[2]')
        self.phone_input = page.locator('(//input[@placeholder="Your Phone"])[2]')
        self.message_textarea = page.locator('(//textarea[@placeholder="Message"])[2]')

    def open(self):
        self.contact_link.click(no_wait_after=True)
        self.page.wait_for_load_state("domcontentloaded", timeout=60000)

    def submit_inquiry(self, name, email, company, service, phone, message):
        self.name_input.fill(name)
        self.email_input.fill(email)
        self.company_input.fill(company)
        self.service_select.select_option(service)
        self.phone_input.fill(phone)
        self.message_textarea.fill(message)