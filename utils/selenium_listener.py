import logging
from selenium.webdriver.support.abstract_event_listener import AbstractEventListener

logger = logging.getLogger(__name__)


class SeleniumEventListener(AbstractEventListener):

    def before_navigate_to(self, url, driver) -> None:
        logger.info("Webdriver navigate: url=%s", url)
        super().before_navigate_to(url, driver)

    def before_find(self, by, value, driver) -> None:
        logger.debug("Webdriver find: by=%s, value=%s", by, value)
        super().before_find(by, value, driver)

    def before_click(self, element, driver) -> None:
        label = (
            element.text.strip()
            or element.get_attribute("id")
            or element.get_attribute("placeholder")
            or element.tag_name
        )
        logger.info("Webdriver click: tag=<%s>, label='%s'", element.tag_name, label)
        super().before_click(element, driver)

    def before_change_value_of(self, element, driver) -> None:
        field_name = element.get_attribute("id") or element.get_attribute("name") or element.tag_name
        logger.debug("Webdriver change_value: field='%s'", field_name)
        super().before_change_value_of(element, driver)

    def on_exception(self, exception, driver) -> None:
        logger.error("Webdriver on_exception: url=%s, exception=%s", driver.current_url, exception)
        super().on_exception(exception, driver)