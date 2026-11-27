
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from pathlib import Path
from datetime import datetime


@pytest.fixture(scope="function")
def driver(request):
    service = Service(ChromeDriverManager().install())
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(service=service, options=options)
    request.node.driver = driver

    yield driver

    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = getattr(item, "driver", None)

        if driver:
            carpeta = Path("screenshots")
            carpeta.mkdir(exist_ok=True)

            fecha = datetime.now().strftime("%Y%m%d_%H%M%S")
            nombre_test = item.name.replace("/", "_")

            archivo = carpeta / f"{nombre_test}_{fecha}.png"

            driver.save_screenshot(str(archivo))

            print(f"\nCaptura guardada en: {archivo}")
