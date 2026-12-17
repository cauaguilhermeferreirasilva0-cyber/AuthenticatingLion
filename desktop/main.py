import sys
try:
 from PySide6.QtWidgets import QApplication,QMainWindow,QLabel,QVBoxLayout,QWidget,QPushButton
except ImportError:
 print("Instale o extra desktop: pip install -e '.[desktop]'"); raise
class MainWindow(QMainWindow):
 def __init__(self):
  super().__init__(); self.setWindowTitle("AUTHENTICATING LION"); self.resize(900,560)
  box=QVBoxLayout(); box.addWidget(QLabel("AUTHENTICATING LION")); box.addWidget(QLabel("Central de autenticação, projetos e atualizações"))
  for text in ["Entrar na conta","Criar uma conta","Meus projetos","Publicar atualização"]:
   b=QPushButton(text); b.setMinimumHeight(42); box.addWidget(b)
  w=QWidget(); w.setLayout(box); self.setCentralWidget(w)
app=QApplication(sys.argv); win=MainWindow(); win.show(); sys.exit(app.exec())
