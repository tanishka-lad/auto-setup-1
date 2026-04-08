import subprocess
import os

class BaseInstaller:
    name = "Base Software"
    requires_admin = False
    min_ram_gb = 1

    def __init__(self, system_info, log_callback=None):
        self.system_info = system_info
        self.log_callback = log_callback

    def log(self, message):
        if self.log_callback:
            self.log_callback(f"[{self.name}] {message}")
        else:
            print(f"[{self.name}] {message}")

    def run_command(self, cmd, shell=False):
        self.log(f"Running command: {' '.join(cmd) if isinstance(cmd, list) else cmd}")
        try:
            kwargs = {
                'stdout': subprocess.PIPE,
                'stderr': subprocess.STDOUT,
                'text': True
            }
            if os.name == 'nt':
                kwargs['creationflags'] = subprocess.CREATE_NO_WINDOW
                
            process = subprocess.Popen(cmd, shell=shell, **kwargs)
            
            for line in iter(process.stdout.readline, ''):
                if line:
                    self.log(line.strip())
            
            process.stdout.close()
            return_code = process.wait()
            
            if return_code == 0:
                self.log("Installation successful.")
                return True
            else:
                self.log(f"Process failed with return code {return_code}")
                return False
        except Exception as e:
            self.log(f"Exception during installation: {e}")
            return False

    def check_requirements(self):
        if self.requires_admin and not self.system_info.get('is_admin', False):
            self.log("Error: Administrator/Root privileges required.")
            return False
            
        system_ram = self.system_info.get('total_ram_gb', 0)
        if system_ram > 0 and system_ram < self.min_ram_gb:
            self.log(f"Warning: Minimum RAM recommended is {self.min_ram_gb}GB, but you have {system_ram}GB. Proceeding anyway, but you may experience degraded performance.")
            # Note: We'll allow it to continue after a warning
            
        return True

    def install(self):
        self.log(f"Starting installation for {self.name}...")
        if not self.check_requirements():
            return False
            
        os_type = self.system_info.get('os')
        if os_type == 'Windows':
            return self.install_windows()
        elif os_type == 'Linux':
            return self.install_linux()
        else:
            self.log(f"Error: Unsupported OS {os_type}")
            return False

    def install_windows(self):
        raise NotImplementedError

    def install_linux(self):
        raise NotImplementedError
