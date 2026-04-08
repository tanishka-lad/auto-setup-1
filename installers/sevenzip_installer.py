from .base_installer import BaseInstaller

class SevenZipInstaller(BaseInstaller):
    name = "7-Zip"
    requires_admin = True
    min_ram_gb = 1

    def install_windows(self):
        cmd = ["winget", "install", "--id", "7zip.7zip", "--exact", "--silent", "--accept-package-agreements", "--accept-source-agreements"]
        return self.run_command(cmd)

    def install_linux(self):
        cmd = ["sudo", "apt-get", "install", "-y", "p7zip-full"]
        return self.run_command(cmd)
