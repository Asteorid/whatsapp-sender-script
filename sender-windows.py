# скрипт, который создает новый чат и отправляет сообщение
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
import urllib.parse

# Список контактов (в международном формате, например +77001234567)
contacts = [
    ' '
]

message = " "

# Настройка браузера
options = webdriver.ChromeOptions()
options.add_argument(r"--user-data-dir=C:\Users\ТВОЁ_ИМЯ\selenium-whatsapp-data")

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=options
)

wait = WebDriverWait(driver, 60)  # ждём до 60 секунд там, где нужно

print("Открываю WhatsApp Web...")
driver.get("https://web.whatsapp.com")

# Ждём, пока появится главный экран (значит, либо уже авторизован, либо нужно сканировать QR)
print("Если появится QR-код — сканируйте его через приложение WhatsApp на телефоне.")
try:
    wait.until(EC.presence_of_element_located((By.XPATH, "//div[@id='pane-side']")))
    print("Авторизация прошла, продолжаем...")
except Exception:
    print("Не дождались загрузки главного экрана WhatsApp Web. Проверьте интернет и попробуйте снова.")
    driver.quit()
    exit()

# Отправка сообщения каждому контакту через ссылку
for contact in contacts:
    try:
        phone = contact.replace("+", "").strip()
        encoded_message = urllib.parse.quote(message)

        driver.get(f"https://web.whatsapp.com/send?phone={phone}&text={encoded_message}")

        # Ждём, пока появится поле ввода сообщения для конкретного чата
        input_box = WebDriverWait(driver, 30).until(
            EC.presence_of_element_located((By.XPATH, "//div[@contenteditable='true' and @data-tab='10']"))
        )

        # Небольшая пауза, чтобы текст точно подгрузился в поле перед отправкой
        time.sleep(1.5)

        input_box.send_keys(Keys.ENTER)

        print(f"✅ Сообщение отправлено: {contact}")
        time.sleep(5)  # пауза между контактами, чтобы не выглядеть как спам-бот

    except Exception as e:
        print(f"❌ Ошибка при отправке {contact}: {e}")

driver.quit()