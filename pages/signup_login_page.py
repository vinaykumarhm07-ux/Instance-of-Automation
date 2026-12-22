from config.settings import BASE_URL


class SignupLoginPage:

    def __init__(self, page):
        self.page = page

        self.signup_name = page.locator("[data-qa='signup-name']")
        self.signup_email = page.locator("[data-qa='signup-email']")
        self.signup_button = page.locator("[data-qa='signup-button']")

        self.login_email = page.locator("[data-qa='login-email']")
        self.login_password = page.locator("[data-qa='login-password']")
        self.login_button = page.locator("[data-qa='login-button']")

    def dismiss_ad_if_present(self):
        close_button = self.page.get_by_text("Close", exact=True)

        try:
            close_button.first.click(timeout=2000)
        except Exception:
            pass

    def open(self):
        self.page.goto(f"{BASE_URL}/login")
        self.dismiss_ad_if_present()

    def start_signup(self, name, email):
        self.signup_name.fill(name)
        self.signup_email.fill(email)
        self.signup_button.click()

    def login(self, email, password):
        self.login_email.fill(email)
        self.login_password.fill(password)
        self.login_button.click()

    def verify_page_loaded(self):
        return self.page.get_by_text(
            "New User Signup!", exact=True
        ).is_visible()

    def verify_login_success(self):
        account_label = self.page.get_by_text("Logged in as", exact=False)
        account_label.wait_for(state="visible", timeout=15000)
        return account_label.is_visible()

    def verify_invalid_login(self):
        return self.page.get_by_text(
            "Your email or password is incorrect!"
        ).is_visible()

    def logout(self):
        self.page.get_by_role("link", name="Logout").click()

    def verify_duplicate_email(self):
        return self.page.get_by_text(
            "Email Address already exist!"
        ).is_visible()