from PySide6.QtCore import Qt, QThread, Signal
from PySide6.QtGui import QCloseEvent, QMouseEvent, QPixmap
from PySide6.QtWidgets import (
    QApplication,
    QComboBox,
    QDialog,
    QDialogButtonBox,
    QFormLayout,
    QHBoxLayout,
    QInputDialog,
    QLabel,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QScrollArea,
    QTabWidget,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)
from rdkit import Chem
from rdkit.Chem.Draw import rdMolDraw2D

app = QApplication()

smiles = "CC#N"  # acetonitrile
smiles = "COc1cc(OC)c(C(=O)Cl)c(OC)c1"
if not smiles:
    exit(1)
molecule = Chem.MolFromSmiles(smiles)
if molecule is None:
    QMessageBox.warning(app, "Invalid structure", "The SMILES value could not be rendered.")
    exit(1)
drawer = rdMolDraw2D.MolDraw2DCairo(600, 600)
draw_options = drawer.drawOptions()
draw_options.clearBackground = False
# draw_options.setBackgroundColour((0.12, 0.12, 0.14))
draw_options.setAtomPalette(
    {
        6: (0.92, 0.92, 0.92),
        7: (0.35, 0.65, 1.00),
        8: (1.00, 0.40, 0.45),
    }
)
drawer.DrawMolecule(molecule)
drawer.FinishDrawing()
pixmap = QPixmap()
pixmap.loadFromData(drawer.GetDrawingText())
dialog = QDialog()
dialog.setWindowTitle("LEWIS structure")
layout = QVBoxLayout(dialog)
image_label = QLabel()
image_label.setPixmap(pixmap)
layout.addWidget(image_label)
dialog.exec()
