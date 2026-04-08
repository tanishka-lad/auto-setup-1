import platform
import psutil
import os
import ctypes

def get_system_info():
    info = {}
    
    # OS Type & Version
    info['os'] = platform.system()
    info['os_release'] = platform.release()
    try:
        info['os_version'] = platform.version()
    except Exception:
        info['os_version'] = "Unknown"
        
    # Architecture
    info['architecture'] = platform.machine()
    
    # Check if x64 or x86
    if '64' in info['architecture']:
        info['arch_type'] = 'x64'
    else:
        info['arch_type'] = 'x86'
    
    # RAM
    ram = psutil.virtual_memory()
    info['total_ram_gb'] = round(ram.total / (1024 ** 3), 2)
    info['available_ram_gb'] = round(ram.available / (1024 ** 3), 2)
    
    # Disk Space (Root/C: drive)
    disk_path = 'C:\\' if info['os'] == 'Windows' else '/'
    try:
        disk = psutil.disk_usage(disk_path)
        info['total_disk_gb'] = round(disk.total / (1024 ** 3), 2)
        info['free_disk_gb'] = round(disk.free / (1024 ** 3), 2)
    except Exception:
        info['total_disk_gb'] = 0
        info['free_disk_gb'] = 0
        
    # Admin / Root Check
    info['is_admin'] = False
    if info['os'] == 'Windows':
        try:
            info['is_admin'] = ctypes.windll.shell32.IsUserAnAdmin() != 0
        except Exception:
            pass
    else:  # Linux/Mac
        try:
            info['is_admin'] = os.geteuid() == 0
        except AttributeError:
            pass

    return info

if __name__ == "__main__":
    import json
    print(json.dumps(get_system_info(), indent=4))
