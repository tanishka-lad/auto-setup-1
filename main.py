import sys
import os
from PyQt5.QtWidgets import QApplication
from ui.app_window import InstallerApp

def is_admin():
    if os.name == 'nt':
        import ctypes
        try:
            return ctypes.windll.shell32.IsUserAnAdmin()
        except Exception:
            return False
    return True  # Assuming linux sudo is handled during apt steps

def main():
    # If on Windows and not admin, prompt for elevation and restart
    if os.name == 'nt' and not is_admin():
        import ctypes
        # ShellExecute with 'runas' triggers the UAC prompt
        ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, " ".join(sys.argv), None, 1)
        sys.exit()

    app = QApplication(sys.argv)
    
    # Optional styling for a cleaner look
    app.setStyle("Fusion")
    
    window = InstallerApp()
    window.show()
    
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
