"""Point d'entrée de l'application DevStation."""

import logging
import sys
from string import Template

from PySide6.QtWidgets import QApplication, QMessageBox

from src.core.config import (
    APP_NAME,
    APP_ORGANIZATION,
    APP_VERSION,
)
from src.core.paths import MAIN_STYLESHEET
from src.styles.colors import DESIGN_TOKENS
from src.windows.main_window import MainWindow

logger = logging.getLogger(__name__)


def load_stylesheet(app: QApplication) -> None:
    """Charge la feuille de style principale."""

    if not MAIN_STYLESHEET.is_file():
        logger.warning(
            "Stylesheet not found: %s",
            MAIN_STYLESHEET,
        )
        return

    stylesheet = MAIN_STYLESHEET.read_text(encoding="utf-8")
    stylesheet = Template(stylesheet).substitute(DESIGN_TOKENS)
    app.setStyleSheet(stylesheet)


def main() -> int:
    """Initialise et démarre DevStation."""

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        datefmt="%H:%M:%S",
    )

    app = QApplication(sys.argv)

    app.setApplicationName(APP_NAME)
    app.setApplicationVersion(APP_VERSION)
    app.setOrganizationName(APP_ORGANIZATION)

    logger.info("Starting %s v%s", APP_NAME, APP_VERSION)

    try:
        load_stylesheet(app)

        window = MainWindow()
        window.show()

    except Exception as error:
        logger.exception("Application startup failed")

        QMessageBox.critical(
            None,
            "DevStation — Startup Error",
            str(error),
        )

        return 1

    logger.info("Main window loaded successfully")

    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
