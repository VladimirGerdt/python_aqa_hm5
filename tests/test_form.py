from playwright.sync_api import expect

from pages.PracticePage import PracticePage

def test_submit_registration_form(page):
    practice = PracticePage(page)
    practice.go_to()
    practice.fill_first_name("Иван")
    practice.fill_last_name("Абрамов")
    practice.fill_email("test@test.ru")
    practice.fill_gender('Male')
    practice.mobile_number("9969382628")
    practice.fill_date_of_birth('26 Aug 1995')
    practice.fill_subject('English')
    practice.fill_hobbies('Music')
    practice.add_picture()
    practice.fill_address('Томск, Улица Пушкина, Дом Колотушкина')
    practice.select_state('NCR')
    practice.select_city('Noida')
    practice.click_button()

    modal = practice.get_result_modal()
    expect(modal).to_be_visible()

    expect(modal.locator("#example-modal-sizes-title-lg")).to_have_text("Thanks for submitting the form")

    expect(practice.get_result_row("Student Name")).to_contain_text('Иван Абрамов')
    expect(practice.get_result_row("Student Email")).to_contain_text("test@test.ru")
    expect(practice.get_result_row("Mobile")).to_contain_text("9969382628")
    expect(practice.get_result_row("Gender")).to_contain_text("Male")
    expect(practice.get_result_row("Hobbies")).to_contain_text("Music")
    expect(practice.get_result_row("Address")).to_contain_text("Томск")
    expect(practice.get_result_row("State and City")).to_contain_text("NCR Noida")


def test_empty_form(page):
    practice = PracticePage(page)
    practice.go_to()
    practice.submit_button.click()


    modal = practice.get_result_modal()
    expect(modal).not_to_be_visible()


def test_invalid_email_and_mobile_block_submission(page):
    practice = PracticePage(page)
    practice.go_to()
    practice.fill_email('test@test')
    practice.mobile_number('123')
    practice.submit_button.click()

    expect(practice.email_input).to_have_css("border-color", "rgb(220, 53, 69)")
    expect(practice.mobile_number_input).to_have_css("border-color", "rgb(220, 53, 69)")