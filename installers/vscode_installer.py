from .base_installer import BaseInstaller

class VSCodeInstaller(BaseInstaller):
    name = "Visual Studio Code"
    requires_admin = False
    min_ram_gb = 2

    def install_windows(self):
        cmd = ["winget", "install", "--id", "Microsoft.VisualStudioCode", "--exact", "--silent", "--accept-package-agreements", "--accept-source-agreements"]
        return self.run_command(cmd)

    def install_linux(self):
        cmd = ["sudo", "snap", "install", "code", "--classic"]
        return self.run_command(cmd)
