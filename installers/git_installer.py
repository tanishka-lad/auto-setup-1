from .base_installer import BaseInstaller

class GitInstaller(BaseInstaller):
    name = "Git"
    requires_admin = True
    min_ram_gb = 1

    def install_windows(self):
        cmd = ["winget", "install", "--id", "Git.Git", "--exact", "--silent", "--accept-package-agreements", "--accept-source-agreements"]
        return self.run_command(cmd)

    def install_linux(self):
        cmd = ["sudo", "apt-get", "install", "-y", "git"]
        return self.run_command(cmd)
