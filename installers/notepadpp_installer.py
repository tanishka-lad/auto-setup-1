from .base_installer import BaseInstaller

class NotepadPPInstaller(BaseInstaller):
    name = "Notepad++"
    requires_admin = True
    min_ram_gb = 1

    def install_windows(self):
        cmd = ["winget", "install", "--id", "Notepad++.Notepad++", "--exact", "--silent", "--accept-package-agreements", "--accept-source-agreements"]
        return self.run_command(cmd)

    def install_linux(self):
        self.log("Notepad++ is a Windows-only application.")
        self.log("Installing 'gedit' as an alternative...")
        cmd = ["sudo", "apt-get", "install", "-y", "gedit"]
        return self.run_command(cmd)
