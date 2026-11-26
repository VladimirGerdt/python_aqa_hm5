from playwright.sync_api import Page, expect


class PracticePage(Page):

    def __init__(self, page: Page):
        self.page = page
        # Локаторы
        self.first_name_input = page.locator('#firstName')
        self.last_name_input = page.locator('#lastName')
        self.email_input = page.locator('#userEmail')
        self.gender_male = page.get_by_role("radio", name="Male", exact=True)
        self.gender_female = page.get_by_role("radio", name="Female", exact=True)
        self.gender_other = page.get_by_role("radio", name="Other", exact=True)
        self.mobile_number_input = page.locator('#userNumber')
        self.date_of_birth_input = page.locator('#dateOfBirthInput')
        self.subject_input = page.locator('#subjectsInput')
        self.subject_options = page.locator('.subjects-auto-complete__option')
        self.hobbies_sport = page.get_by_role("checkbox", name="Sports", exact=True)
        self.hobbies_reading = page.get_by_role("checkbox", name="Reading", exact=True)
        self.hobbies_music = page.get_by_role("checkbox", name="Music", exact=True)
        self.picture_input = page.locator('#uploadPicture')
        self.address_input = page.locator('#currentAddress')
        self.state_dropdown = page.locator('#state')
        self.state_input = page.locator('#react-select-3-input')
        self.state_options = page.locator('[id^="react-select-3-option"]')
        self.city_dropdown = page.locator('#city')
        self.city_input = page.locator('#react-select-4-input')
        self.city_options = page.locator('[id^="react-select-4-option"]')
        self.submit_button = page.locator('#submit')


    def go_to(self):
        self.page.goto("https://demoqa.com/automation-practice-form")
        return self

    def fill_first_name(self, name: str):
        self.first_name_input.fill(name)
        return self

    def fill_last_name(self, name: str):
        self.last_name_input.fill(name)
        return self

    def fill_email(self, email: str):
        self.email_input.fill(email)

    def fill_gender(self, gender: str):
        if gender == 'Male':
            self.gender_male.check()
        elif gender == 'Female':
            self.gender_female.check()
        elif gender == 'Other':
            self.gender_other.check()
        else:
            raise ValueError(f"Неизвестный пол: {gender}")

    def mobile_number(self, number: str):
        self.mobile_number_input.fill(number)

    def fill_date_of_birth(self, date: str):
        self.date_of_birth_input.fill(date)

    def fill_subject(self, subject: str):
        self.subject_input.click()
        self.subject_input.press_sequentially(subject, delay=50)
        self.subject_options.get_by_text(subject, exact=True).click()

    def fill_hobbies(self, hobbies: str):
        if hobbies == 'Sports':
            self.hobbies_sport.check()
        elif hobbies == 'Reading':
            self.hobbies_reading.check()
        elif hobbies == 'Music':
            self.hobbies_music.check()
        else:
            raise ValueError(f"Неизвестное хобби: {hobbies}")

    def add_picture(self):
        self.picture_input.set_input_files('requirements.txt')

    def fill_address(self, address: str):
        self.address_input.fill(address)

    def select_state(self, state: str):
        self.state_dropdown.click()
        self.state_input.press_sequentially(state, delay=50)
        self.state_options.get_by_text(state, exact=True).click()

    def select_city(self, city: str):
        self.city_dropdown.click()
        self.city_input.press_sequentially(city, delay=50)
        self.city_options.get_by_text(city, exact=True).click()

    def click_button(self):
        self.submit_button.click()

    def get_result_modal(self):
        return self.page.locator(".modal-content")

    def get_result_row(self, label: str):
        return self.get_result_modal().locator("tr", has_text=label)

