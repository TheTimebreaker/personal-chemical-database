from PySide6.QtGui import QFont, Qt
from PySide6.QtWidgets import QApplication
from rdkit.Chem.Draw import rdMolDraw2D

from .config import SettingsModel, Theme


def configure_app_style(app: QApplication, settings: SettingsModel) -> None:
    app.setFont(QFont("sans-serif"))

    theme = settings.theme
    hints = app.styleHints()
    if theme == Theme.LIGHT:
        hints.setColorScheme(Qt.ColorScheme.Light)
    elif theme == Theme.DARK:
        hints.setColorScheme(Qt.ColorScheme.Dark)
    elif theme == Theme.SYSTEM:
        hints.unsetColorScheme()


def configure_rdkit_style(app: QApplication, drawer: rdMolDraw2D.MolDraw2DCairo, settings: SettingsModel) -> rdMolDraw2D.MolDraw2DCairo:
    theme = settings.theme
    draw_options = drawer.drawOptions()
    draw_options.clearBackground = False  # type: ignore # transparent background

    if theme == Theme.SYSTEM:
        color_scheme = app.styleHints().colorScheme()
        if color_scheme == Qt.ColorScheme.Light:
            theme = Theme.LIGHT
        elif color_scheme == Qt.ColorScheme.Dark:
            theme = Theme.DARK

    if theme == Theme.LIGHT:
        pass
    elif theme == Theme.DARK:
        draw_options.setAtomPalette(
            {
                6: (0.92, 0.92, 0.92),
                7: (0.35, 0.65, 1.00),
                8: (1.00, 0.40, 0.45),
            }
        )

    return drawer
