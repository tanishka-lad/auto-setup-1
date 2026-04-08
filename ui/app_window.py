import sys
import os
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
    QCheckBox, QPushButton, QProgressBar, QTextEdit, 
    QGroupBox, QMessageBox
)
from PyQt5.QtCore import Qt, QThread, pyqtSignal
from utils.system_info import get_system_info
from installers import INSTALLERS

class WorkerThread(QThread):
    log_signal = pyqtSignal(str)
    progress_signal = pyqtSignal(int)
    finished_signal = pyqtSignal(bool)

    def __init__(self, selected_apps, system_info):
        super().__init__()
        self.selected_apps = selected_apps
        self.system_info = system_info

    def run(self):
        total = len(self.selected_apps)
        if total == 0:
            self.finished_signal.emit(True)
            return

        success_all = True
        for idx, app_name in enumerate(self.selected_apps):
            if app_name in INSTALLERS:
                installer_class = INSTALLERS[app_name]
                installer_instance = installer_class(self.system_info, self.emit_log)
                self.emit_log(f"\n--- Starting Installation for {app_name} ---")
                
                # Execute install
                success = installer_instance.install()
                if not success:
                    success_all = False
                    self.emit_log(f"--- FAILED Installation for {app_name} ---")
                else:
                    self.emit_log(f"--- SUCCESS Installation for {app_name} ---")
                
            progress = int(((idx + 1) / total) * 100)
            self.progress_signal.emit(progress)
            
        self.finished_signal.emit(success_all)

    def emit_log(self, message):
        self.log_signal.emit(message)

class InstallerApp(QWidget):
    def __init__(self):
        super().__init__()
        self.system_info = get_system_info()
        self.checkboxes = []
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Smart One-Click Software Installer")
        self.resize(600, 600)
        
        main_layout = QVBoxLayout()
        
        # --- System Info Group ---
        sys_info_group = QGroupBox("Detected System Information")
        sys_layout = QVBoxLayout()
        
        os_text = f"OS: {self.system_info['os']} {self.system_info['os_release']} ({self.system_info.get('arch_type', 'Unknown')})"
        ram_text = f"RAM: {self.system_info['total_ram_gb']} GB (Available: {self.system_info['available_ram_gb']} GB)"
        disk_text = f"Disk Space C:/Root: {self.system_info.get('total_disk_gb', 0)} GB (Free: {self.system_info.get('free_disk_gb', 0)} GB)"
        admin_text = f"Admin/Root Privileges: {'YES' if self.system_info['is_admin'] else 'NO'}"
        
        sys_layout.addWidget(QLabel(os_text))
        sys_layout.addWidget(QLabel(ram_text))
        sys_layout.addWidget(QLabel(disk_text))
        
        admin_label = QLabel(admin_text)
        if not self.system_info['is_admin']:
            admin_label.setStyleSheet("color: red; font-weight: bold;")
        else:
            admin_label.setStyleSheet("color: green; font-weight: bold;")
            
        sys_layout.addWidget(admin_label)
        sys_info_group.setLayout(sys_layout)
        main_layout.addWidget(sys_info_group)
        
        # --- Software Selection Group ---
        software_group = QGroupBox("Select Software to Install")
        soft_layout = QVBoxLayout()
        
        # Select All checkbox
        self.select_all_cb = QCheckBox("Select All")
        self.select_all_cb.stateChanged.connect(self.toggle_all)
        soft_layout.addWidget(self.select_all_cb)
        
        # Individual checkboxes
        for app_name in INSTALLERS.keys():
            cb = QCheckBox(app_name)
            cb.stateChanged.connect(self.check_select_all_state)
            self.checkboxes.append(cb)
            soft_layout.addWidget(cb)
            
        software_group.setLayout(soft_layout)
        main_layout.addWidget(software_group)
        
        # --- Action Buttons ---
        btn_layout = QHBoxLayout()
        self.install_btn = QPushButton("Install Selected")
        self.install_btn.clicked.connect(self.start_installation)
        btn_layout.addWidget(self.install_btn)
        main_layout.addLayout(btn_layout)
        
        # --- Progress & Logs ---
        self.progress_bar = QProgressBar()
        self.progress_bar.setValue(0)
        main_layout.addWidget(self.progress_bar)
        
        self.log_output = QTextEdit()
        self.log_output.setReadOnly(True)
        main_layout.addWidget(self.log_output)
        
        self.setLayout(main_layout)
        
        # Warn if memory is very low
        if self.system_info['total_ram_gb'] > 0 and self.system_info['total_ram_gb'] < 2:
            QMessageBox.warning(self, "Low RAM Warning", "Your system has less than 2GB of RAM. Heavy applications may fail or cause instability.")

    def toggle_all(self, state):
        for cb in self.checkboxes:
            cb.setChecked(state == Qt.Checked)

    def check_select_all_state(self):
        all_checked = all(cb.isChecked() for cb in self.checkboxes)
        self.select_all_cb.blockSignals(True)
        self.select_all_cb.setChecked(all_checked)
        self.select_all_cb.blockSignals(False)

    def start_installation(self):
        selected_apps = [cb.text() for cb in self.checkboxes if cb.isChecked()]
        if not selected_apps:
            QMessageBox.information(self, "No Selection", "Please select at least one application to install.")
            return

        self.install_btn.setEnabled(False)
        self.progress_bar.setValue(0)
        self.log_output.clear()
        
        # Save logs to file
        if not os.path.exists("logs"):
            os.makedirs("logs")
        self.log_file = open("logs/install_log.txt", "w", encoding="utf-8")

        self.worker = WorkerThread(selected_apps, self.system_info)
        self.worker.log_signal.connect(self.update_log)
        self.worker.progress_signal.connect(self.update_progress)
        self.worker.finished_signal.connect(self.installation_finished)
        self.worker.start()

    def update_log(self, message):
        self.log_output.append(message)
        if hasattr(self, 'log_file') and self.log_file:
            self.log_file.write(message + "\n")
            self.log_file.flush()
        # Scroll to bottom
        self.log_output.verticalScrollBar().setValue(self.log_output.verticalScrollBar().maximum())

    def update_progress(self, value):
        self.progress_bar.setValue(value)

    def installation_finished(self, success):
        self.install_btn.setEnabled(True)
        if hasattr(self, 'log_file') and self.log_file:
            self.log_file.close()
            
        if success:
            QMessageBox.information(self, "Finished", "All selected installations completed successfully.")
        else:
            QMessageBox.warning(self, "Finished with Errors", "Installations completed, but some failed. Please check the logs.")
