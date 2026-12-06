import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

def fill_google_form(form_url: str, mapped_answers: dict):
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=chrome_options
    )

    try:
        driver.get(form_url)
        time.sleep(2)

        question_blocks = driver.find_elements(By.CSS_SELECTOR, "div[role='listitem']")

        for block in question_blocks:
            block_text = block.text.lower()
            for field_key, answer_value in mapped_answers.items():
                if field_key.lower() in block_text:
                    inputs = block.find_elements(By.CSS_SELECTOR, "input[type='text'], input[type='email'], textarea")
                    if inputs:
                        inputs[0].clear()
                        inputs[0].send_keys(str(answer_value))
                        break

        submit_button = driver.find_element(By.CSS_SELECTOR, "div[role='button'][aria-label='Submit']")
        submit_button.click()
        time.sleep(2)
        return {"status": "success", "message": "Google Form submitted successfully!"}

    except Exception as e:
        return {"status": "error", "message": str(e)}

    finally:
        driver.quit()

if __name__ == "__main__":
    sample_url = "https://google.com"
    sample_data = {
        "name": "Nandaiahgari Pranava Sri",
        "email": "pranava@example.com",
        "phone": "9876543210",
        "branch": "CSE"
    }
    print(fill_google_form(sample_url, sample_data))
