"""Gestion de la fenêtre principale de DevStation."""

from collections.abc import Callable
from typing import TypeVar

from PySide6.QtCore import QDir, QFile, QIODevice
from PySide6.QtGui import QIcon, QKeySequence, QShortcut
from PySide6.QtUiTools import QUiLoader
from PySide6.QtWidgets import (
    QLabel,
    QLineEdit,
    QMainWindow,
    QPushButton,
    QStackedWidget,
    QStatusBar,
    QWidget,
)

from src.core.config import APP_TITLE, APP_VERSION, DEFAULT_PAGE
from src.core.paths import APP_ICON, MAIN_WINDOW_UI, UI_DIR

WidgetType = TypeVar("WidgetType", bound=QWidget)


class MainWindow:
    """Contrôle la fenêtre principale de DevStation."""

    def __init__(self) -> None:
        """Initialise la fenêtre et ses composants."""

        self.window = self._load_ui()

        self._setup_window()
        self._setup_widgets()
        self._setup_navigation()
        self._setup_status_bar()
        self._setup_shortcuts()
        self._connect_signals()

        self.navigate_to(DEFAULT_PAGE)

    def _load_ui(self) -> QMainWindow:
        """Charge l'interface créée dans Qt Designer."""

        if not MAIN_WINDOW_UI.is_file():
            raise FileNotFoundError(f"UI file not found: {MAIN_WINDOW_UI}")

        loader = QUiLoader()
        loader.setWorkingDirectory(QDir(str(UI_DIR)))

        ui_file = QFile(str(MAIN_WINDOW_UI))

        if not ui_file.open(QIODevice.OpenModeFlag.ReadOnly):
            raise OSError(ui_file.errorString())

        try:
            window = loader.load(ui_file)
        finally:
            ui_file.close()

        if not isinstance(window, QMainWindow):
            raise TypeError(f"Expected QMainWindow, got {type(window).__name__}")
        return window

    def _get_widget(
        self,
        widget_type: type[WidgetType],
        name: str,
    ) -> WidgetType:
        """Recherche un composant graphique par son objectName."""

        widget = self.window.findChild(widget_type, name)

        if widget is None:
            raise RuntimeError(f"Widget not found: {name}")

        return widget

    def _setup_window(self) -> None:
        """Configure les propriétés générales de la fenêtre."""

        self.window.setWindowTitle(APP_TITLE)

        if APP_ICON.is_file():
            self.window.setWindowIcon(QIcon(str(APP_ICON)))

    def _setup_widgets(self) -> None:
        """Récupère les composants principaux de l'interface."""

        self.stack_pages = self._get_widget(QStackedWidget, "stack_pages")

        self.input_global_search = self._get_widget(QLineEdit, "input_global_search")

        self.status_bar = self._get_widget(QStatusBar, "status_main")

    def _setup_navigation(self) -> None:
        """Associe les boutons de navigation aux pages."""

        self.navigation = {
            "btn_dashboard": "page_dashboard",
            "btn_ports": "page_ports",
            "btn_processes": "page_processes",
            "btn_services": "page_services",
            "btn_docker": "page_docker",
            "btn_projects": "page_projects",
            "btn_scripts": "page_scripts",
            "btn_logs": "page_logs",
            "btn_settings": "page_settings",
        }

        self.page_titles = {
            "page_dashboard": "Dashboard",
            "page_ports": "Local Ports",
            "page_port_details": "Port Details",
            "page_processes": "Processes",
            "page_services": "Services",
            "page_docker": "Docker",
            "page_projects": "Projects",
            "page_scripts": "Scripts",
            "page_logs": "Logs",
            "page_settings": "Settings",
        }

        self.pages = {
            name: self._get_widget(QWidget, name) for name in self.page_titles
        }

        self.buttons = {
            name: self._get_widget(QPushButton, name) for name in self.navigation
        }

        for name, page in self.pages.items():
            if self.stack_pages.indexOf(page) == -1:
                raise RuntimeError(f"Page not found in stack_pages: {name}")

    def _setup_status_bar(self) -> None:
        """Initialise la barre d'état."""

        self.lbl_current_page = QLabel()
        self.lbl_version = QLabel(f"DevStation v{APP_VERSION}")

        self.lbl_current_page.setObjectName("lbl_current_page")
        self.lbl_version.setObjectName("lbl_version")

        self.status_bar.addWidget(self.lbl_current_page)
        self.status_bar.addPermanentWidget(self.lbl_version)

    def _setup_shortcuts(self) -> None:
        """Configure les raccourcis clavier."""

        self.search_shortcut = QShortcut(
            QKeySequence("Ctrl+K"),
            self.window,
        )

    def _connect_signals(self) -> None:
        """Connecte les événements aux méthodes correspondantes."""

        for button_name, page_name in self.navigation.items():
            button = self.buttons[button_name]

            button.setCheckable(True)
            button.setAutoExclusive(True)

            button.clicked.connect(self._navigation_handler(page_name))

        self.search_shortcut.activated.connect(self.focus_search)

    def _navigation_handler(
        self,
        page_name: str,
    ) -> Callable[[bool], None]:
        """Crée un gestionnaire de clic pour une page."""

        def handle_click(checked: bool = False) -> None:
            self.navigate_to(page_name)

        return handle_click

    def navigate_to(self, page_name: str) -> None:
        """Affiche une page de l'application.

        Args:
            page_name: Identifiant de la page à afficher.

        Raises:
            ValueError: Si la page demandée est inconnue.
        """

        if page_name not in self.pages:
            raise ValueError(f"Unknown page: {page_name}")

        page = self.pages[page_name]

        self.stack_pages.setCurrentWidget(page)

        active_page = "page_ports" if page_name == "page_port_details" else page_name

        for button_name, target_page in self.navigation.items():
            if target_page == active_page:
                self.buttons[button_name].setChecked(True)
                break

        self.lbl_current_page.setText(f"Local / {self.page_titles[page_name]}")

    def focus_search(self) -> None:
        """Donne le focus à la recherche globale."""

        self.input_global_search.setFocus()
        self.input_global_search.selectAll()

    def show(self) -> None:
        """Affiche la fenêtre principale."""

        self.window.show()
