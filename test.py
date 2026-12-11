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
from io import BytesIO
from rdkit import Chem
from rdkit.Chem import Draw

app = QApplication()

smiles = "CC#N"
if not smiles:
    exit(1)
molecule = Chem.MolFromSmiles(smiles)
if molecule is None:
    QMessageBox.warning(app, "Invalid structure", "The SMILES value could not be rendered.")
    exit(1)
image = Draw.MolToImage(molecule, size=(600, 600))
buffer = BytesIO()
image.save(buffer, format="PNG")
pixmap = QPixmap()
pixmap.loadFromData(buffer.getvalue())
dialog = QDialog()
dialog.setWindowTitle("LEWIS structure")
layout = QVBoxLayout(dialog)
image_label = QLabel()
image_label.setPixmap(pixmap)
layout.addWidget(image_label)
dialog.exec()
