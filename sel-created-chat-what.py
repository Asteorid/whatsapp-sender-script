#----------
# скрипт, который ищет чат и отправляет сообщение
# этот скрипт запускает рассылку без GUI, подходит для совместного использования с cron
#----------




# скрипт, который ищет чат и отправляет сообщение
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# Список контактов
contacts = [
   ' ',
]

message = " "

# Настройка браузера
options = webdriver.ChromeOptions()
options.add_argument("--headless")  # запускаем без GUI
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--disable-gpu")  # на Linux можно добавить
options.add_argument("--user-data-dir=/home/adil/selenium-whatsapp") # Сохраняем сессию, чтобы не входить каждый раз

driver = webdriver.Chrome(options=options)

# Открываем WhatsApp Web
driver.get("https://web.whatsapp.com")
print("Сканируйте QR-код через приложение WhatsApp.")
time.sleep(15)  # Время для сканирования QR-кода

# Отправка сообщения каждому контакту
for contact in contacts:
    try:
        # Поиск контакта
        search_box = driver.find_element(By.XPATH, "//div[@contenteditable='true']")
        search_box.click()
        search_box.send_keys(contact)
        search_box.send_keys(Keys.ENTER)
        time.sleep(2)

        # Ввод сообщения
        message_box = driver.find_element(By.XPATH, "//div[@contenteditable='true' and @data-tab='10']")
        message_box.click()
        message_box.send_keys(message)
        message_box.send_keys(Keys.ENTER)

        print(f"Сообщение отправлено контакту: {contact}")
        time.sleep(5)  # Пауза между сообщениями
    except Exception as e:
        print(f"Ошибка при отправке {contact}: {e}")

        print("отправка завершена")

# Закрываем браузер
driver.quit()
