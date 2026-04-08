from .vscode_installer import VSCodeInstaller
from .python_installer import PythonInstaller
from .git_installer import GitInstaller
from .notepadpp_installer import NotepadPPInstaller
from .sevenzip_installer import SevenZipInstaller

INSTALLERS = {
    'Visual Studio Code': VSCodeInstaller,
    'Python': PythonInstaller,
    'Git': GitInstaller,
    'Notepad++': NotepadPPInstaller,
    '7-Zip': SevenZipInstaller
}
