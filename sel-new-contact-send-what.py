# скрипт, который создает новый чат и отправляет сообщение
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
import urllib.parse

# Список контактов
contacts = [
 ' '
]

message = " "

# Настройка браузера
options = webdriver.ChromeOptions()
options.add_argument("--user-data-dir=/home/adil/selenium-whatsapp")  # сохраняем сессию

driver = webdriver.Chrome(options=options)

print("Сканируйте QR-код через приложение WhatsApp.")
driver.get("https://web.whatsapp.com")
time.sleep(30)  # время для сканирования

# Отправка сообщения каждому контакту через ссылку
for contact in contacts:
    try:
        phone = contact.replace("+", "")  # убираем "+"
        encoded_message = urllib.parse.quote(message)  # кодируем сообщение для URL

        # Открываем чат сразу с готовым текстом
        driver.get(f"https://web.whatsapp.com/send?phone={phone}&text={encoded_message}")
        time.sleep(8)  # ждём загрузку чата

        # Нажимаем Enter, чтобы сообщение отправилось
        input_box = driver.find_element(By.XPATH, "//div[@contenteditable='true' and @data-tab='10']")
        input_box.send_keys(Keys.ENTER)

        print(f"✅ Сообщение отправлено: {contact}")
        time.sleep(5)  # пауза между сообщениями

    except Exception as e:
        print(f"❌ Ошибка при отправке {contact}: {e}")

driver.quit()
