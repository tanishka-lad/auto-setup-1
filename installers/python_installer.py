from .base_installer import BaseInstaller

class PythonInstaller(BaseInstaller):
    name = "Python 3"
    requires_admin = True # Recommended to run as admin when installing system python via package manager
    min_ram_gb = 1

    def install_windows(self):
        cmd = ["winget", "install", "--id", "Python.Python.3.11", "--exact", "--silent", "--accept-package-agreements", "--accept-source-agreements"]
        return self.run_command(cmd)

    def install_linux(self):
        cmd = ["sudo", "apt-get", "install", "-y", "python3", "python3-pip"]
        return self.run_command(cmd)
