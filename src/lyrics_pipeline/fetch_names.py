from __future__ import annotations

import logging
from pathlib import Path
from typing import List

from .config import Settings
from .io_utils import write_lines

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import random
import time

log = logging.getLogger(__name__)


def fetch_names_with_selenium(url: str) -> List[str]:
    """Use Selenium to scroll & collect names.
    Requires chromedriver available in PATH.
    """
    driver = webdriver.Chrome()
    driver.get(url)

    #scroll down the website to the bottom to show all the rappers
    body = driver.find_element(By.TAG_NAME,"body")
    no_of_pagedowns = 100
    sleep_time = random.uniform(0.01, 0.15)

    while no_of_pagedowns:
        body.send_keys(Keys.PAGE_DOWN)
        time.sleep(sleep_time)
        no_of_pagedowns-=1

    web_items = driver.find_elements(By.CLASS_NAME, "NodeName_nameWrapper__zuF49")

    names = []
    for item in web_items:
        names.append(item.text)
    
    return names

def fetch_and_save_names(settings: Settings, out_path: Path) -> List[str]:
    url = settings.ranker_url

    log.info("Fetching names from %s (selenium=%s)", url)
    names = fetch_names_with_selenium(url)


    if not names:
        log.warning("No names found from %s.", url)

    # Save
    write_lines(out_path, names)
    log.info("Saved %d names to %s", len(names), out_path)
    return names
