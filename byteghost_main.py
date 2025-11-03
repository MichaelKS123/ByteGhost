"""
ByteGhost: Educational Malware Behavior Simulator
Author: Michael Semera

DISCLAIMER: This is an EDUCATIONAL tool for learning about malware behavior.
It operates ONLY in a controlled sandbox environment and does NOT contain
actual malicious code. Use responsibly and only in isolated test environments.

Purpose: Demonstrate how different types of malware behave for cybersecurity education.
"""

import os
import sys
import time
import shutil
import hashlib
import threading
import json
import random
import string
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Optional
import base64


class ByteGhostException(Exception):
    """Custom exception for ByteGhost operations."""
    pass


class SandboxEnvironment:
    """
    Creates and manages an isolated sandbox environment for safe simulation.
    All operations are contained within this sandbox.
    """
    
    def __init__(self, base_path: str = "byteghost_sandbox"):
        self.base_path = Path(base_path)
        self.is_initialized = False
        self.creation_time = None
        
    def initialize(self):
        """Create sandbox directory structure."""
        print("🏗️  Initializing ByteGhost Sandbox...")
        
        # Create main sandbox directory
        self.base_path.mkdir(exist_ok=True)
        
        # Create subdirectories
        directories = [
            "documents",
            "images",
            "videos",
            "system",
            "logs",
            "quarantine",
            "backup"
        ]
        
        for directory in directories:
            (self.base_path / directory).mkdir(exist_ok=True)
        
        # Create sample files
        self._create_sample_files()
        
        self.is_initialized = True
        self.creation_time = datetime.now()
        
        print(f"✓ Sandbox initialized at: {self.base_path.absolute()}")
        print(f"✓ Created {len(directories)} directories")
        
    def _create_sample_files(self):
        """Create dummy files for simulation."""
        
        # Sample documents
        documents = [
            ("report.txt", "This is a sample document file.\nImportant business data."),
            ("memo.txt", "Company memo regarding quarterly results."),
            ("notes.txt", "Personal notes and reminders."),
            ("contract.txt", "Legal contract document."),
            ("invoice.txt", "Invoice #12345 - Payment due.")
        ]
        
        for filename, content in documents:
            file_path = self.base_path / "documents" / filename
            with open(file_path, 'w') as f:
                f.write(content)
        
        # Sample images (text placeholders)
        images = ["photo1.jpg", "screenshot.png", "diagram.bmp"]
        for filename in images:
            file_path = self.base_path / "images" / filename
            with open(file_path, 'w') as f:
                f.write(f"[Image Data: {filename}]\n" + "X" * 100)
        
        # Sample videos (text placeholders)
        videos = ["presentation.mp4", "recording.avi"]
        for filename in videos:
            file_path = self.base_path / "videos" / filename
            with open(file_path, 'w') as f:
                f.write(f"[Video Data: {filename}]\n" + "V" * 200)
        
        print(f"✓ Created {len(documents) + len(images) + len(videos)} sample files")
    
    def cleanup(self):
        """Remove sandbox and all contents."""
        if self.base_path.exists():
            shutil.rmtree(self.base_path)
            print(f"🗑️  Sandbox cleaned up: {self.base_path}")
    
    def get_all_files(self) -> List[Path]:
        """Get list of all files in sandbox."""
        return [f for f in self.base_path.rglob("*") if f.is_file()]
    
    def get_files_by_type(self, extensions: List[str]) -> List[Path]:
        """Get files matching specific extensions."""
        all_files = self.get_all_files()
        return [f for f in all_files if f.suffix.lower() in extensions]


class ActivityLogger:
    """
    Logs all malware simulation activities for analysis and visualization.
    """
    
    def __init__(self, log_file: str = "byteghost_activity.log"):
        self.log_file = Path(log_file)
        self.activities = []
        self.start_time = datetime.now()
        
    def log(self, activity_type: str, details: Dict, severity: str = "INFO"):
        """Log an activity with timestamp."""
        entry = {
            'timestamp': datetime.now().isoformat(),
            'type': activity_type,
            'severity': severity,
            'details': details
        }
        
        self.activities.append(entry)
        
        # Write to file
        with open(self.log_file, 'a') as f:
            f.write(f"[{entry['timestamp']}] [{severity}] {activity_type}: {details}\n")
        
        # Print to console
        severity_icon = {
            'INFO': 'ℹ️',
            'WARNING': '⚠️',
            'CRITICAL': '🔴',
            'SUCCESS': '✓'
        }
        icon = severity_icon.get(severity, 'ℹ️')
        print(f"{icon} [{activity_type}] {details.get('message', details)}")
    
    def get_statistics(self) -> Dict:
        """Generate statistics from logged activities."""
        stats = {
            'total_activities': len(self.activities),
            'by_type': {},
            'by_severity': {},
            'duration': (datetime.now() - self.start_time).total_seconds()
        }
        
        for activity in self.activities:
            # Count by type
            activity_type = activity['type']
            stats['by_type'][activity_type] = stats['by_type'].get(activity_type, 0) + 1
            
            # Count by severity
            severity = activity['severity']
            stats['by_severity'][severity] = stats['by_severity'].get(severity, 0) + 1
        
        return stats
    
    def generate_report(self, output_file: str = "byteghost_report.txt"):
        """Generate detailed activity report."""
        stats = self.get_statistics()
        
        report = f"""
{'='*80}
BYTEGHOST MALWARE BEHAVIOR SIMULATION REPORT
Author: Michael Semera
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
{'='*80}

SIMULATION SUMMARY
{'-'*80}
Duration: {stats['duration']:.2f} seconds
Total Activities: {stats['total_activities']}

ACTIVITIES BY TYPE
{'-'*80}
"""
        
        for activity_type, count in stats['by_type'].items():
            report += f"  {activity_type}: {count}\n"
        
        report += f"\nACTIVITIES BY SEVERITY\n{'-'*80}\n"
        
        for severity, count in stats['by_severity'].items():
            report += f"  {severity}: {count}\n"
        
        report += f"\nDETAILED ACTIVITY LOG\n{'-'*80}\n"
        
        for activity in self.activities:
            report += f"\n[{activity['timestamp']}] [{activity['severity']}]\n"
            report += f"Type: {activity['type']}\n"
            report += f"Details: {activity['details']}\n"
            report += "-" * 40 + "\n"
        
        report += f"\n{'='*80}\n"
        report += "END OF REPORT\n"
        report += f"{'='*80}\n"
        
        with open(output_file, 'w') as f:
            f.write(report)
        
        print(f"\n✓ Report saved to: {output_file}")
        return report


class RansomwareSimulator:
    """
    Simulates ransomware behavior: file encryption (renaming) and ransom note creation.
    """
    
    def __init__(self, sandbox: SandboxEnvironment, logger: ActivityLogger):
        self.sandbox = sandbox
        self.logger = logger
        self.encryption_extension = ".ghost"
        self.files_affected = []
        
    def simulate_encryption(self, target_extensions: List[str] = None):
        """
        Simulate file encryption by renaming files with .ghost extension.
        Creates backup before modification for safety.
        """
        if target_extensions is None:
            target_extensions = ['.txt', '.jpg', '.png', '.mp4', '.avi']
        
        print("\n🔒 Starting Ransomware Simulation...")
        self.logger.log("RANSOMWARE_START", {
            'message': 'Ransomware simulation initiated',
            'target_extensions': target_extensions
        }, 'WARNING')
        
        # Get target files
        target_files = self.sandbox.get_files_by_type(target_extensions)
        
        print(f"📂 Found {len(target_files)} target files")
        
        # Create backups
        backup_dir = self.sandbox.base_path / "backup"
        for file_path in target_files:
            backup_path = backup_dir / file_path.name
            shutil.copy2(file_path, backup_path)
        
        self.logger.log("BACKUP_CREATED", {
            'message': f'Backed up {len(target_files)} files',
            'location': str(backup_dir)
        }, 'INFO')
        
        # Simulate encryption (rename files)
        for i, file_path in enumerate(target_files, 1):
            time.sleep(0.1)  # Simulate processing time
            
            # Generate encrypted filename
            new_name = file_path.stem + self.encryption_extension
            new_path = file_path.parent / new_name
            
            # Rename file
            file_path.rename(new_path)
            self.files_affected.append(new_path)
            
            self.logger.log("FILE_ENCRYPTED", {
                'message': f'File encrypted: {file_path.name} → {new_name}',
                'original': str(file_path),
                'encrypted': str(new_path)
            }, 'CRITICAL')
            
            # Progress indicator
            print(f"  [{i}/{len(target_files)}] Encrypted: {file_path.name}", end='\r')
        
        print(f"\n✓ Encrypted {len(self.files_affected)} files")
        
        # Create ransom note
        self._create_ransom_note()
        
        return self.files_affected
    
    def _create_ransom_note(self):
        """Create a ransom note file (educational demonstration)."""
        ransom_note = """
╔══════════════════════════════════════════════════════════════╗
║                  ⚠️ BYTEGHOST ENCRYPTION ⚠️                  ║
╚══════════════════════════════════════════════════════════════╝

THIS IS AN EDUCATIONAL SIMULATION - NO ACTUAL HARM HAS BEEN DONE

Your files have been "encrypted" with the ByteGhost simulator.

In a real ransomware attack, you would see a message demanding payment
to decrypt your files. This is how ransomware works:

1. Malware infiltrates system
2. Encrypts user files with strong encryption
3. Demands payment (usually cryptocurrency)
4. Threatens permanent data loss

WHAT THIS SIMULATION DID:
✓ Renamed files with .ghost extension
✓ Created backups in /backup folder
✓ Logged all activities
✓ Created this informational note

WHAT REAL RANSOMWARE DOES:
✗ Actual encryption (unrecoverable without key)
✗ No backups created
✗ Spreads to network shares
✗ Exfiltrates sensitive data

TO RESTORE FILES:
Run the restoration function in ByteGhost to restore all files
from backup. In a real attack, this would not be possible without
paying the ransom (and even then, recovery is not guaranteed).

PROTECTION AGAINST REAL RANSOMWARE:
• Regular backups (3-2-1 rule)
• Updated antivirus software
• Email attachment caution
• Network segmentation
• User education and training
• Patch management

═══════════════════════════════════════════════════════════════
Educational Tool by Michael Semera
For cybersecurity awareness and training purposes only
═══════════════════════════════════════════════════════════════
"""
        
        note_path = self.sandbox.base_path / "RANSOM_NOTE.txt"
        with open(note_path, 'w') as f:
            f.write(ransom_note)
        
        self.logger.log("RANSOM_NOTE_CREATED", {
            'message': 'Ransom note created',
            'location': str(note_path)
        }, 'WARNING')
        
        print(f"📝 Ransom note created: {note_path.name}")
    
    def restore_files(self):
        """Restore files from backup."""
        print("\n🔓 Restoring encrypted files...")
        
        backup_dir = self.sandbox.base_path / "backup"
        
        if not backup_dir.exists():
            print("❌ No backup directory found")
            return
        
        # Get backup files
        backup_files = list(backup_dir.glob("*"))
        
        for backup_file in backup_files:
            # Find corresponding encrypted file
            encrypted_name = backup_file.stem + self.encryption_extension
            
            # Search for encrypted file
            for encrypted_file in self.sandbox.get_all_files():
                if encrypted_file.name == encrypted_name:
                    # Restore original file
                    original_path = encrypted_file.parent / backup_file.name
                    shutil.copy2(backup_file, original_path)
                    encrypted_file.unlink()  # Remove encrypted version
                    
                    self.logger.log("FILE_RESTORED", {
                        'message': f'Restored: {backup_file.name}',
                        'from': str(backup_file),
                        'to': str(original_path)
                    }, 'SUCCESS')
                    break
        
        print(f"✓ Restored {len(backup_files)} files from backup")


class FileMonitor:
    """
    Monitors file system changes in real-time.
    Demonstrates how malware detection systems watch for suspicious activity.
    """
    
    def __init__(self, sandbox: SandboxEnvironment, logger: ActivityLogger):
        self.sandbox = sandbox
        self.logger = logger
        self.monitoring = False
        self.file_states = {}
        self.monitor_thread = None
        
    def start_monitoring(self, interval: float = 1.0):
        """Start monitoring file system changes."""
        print("\n👁️  Starting File System Monitor...")
        
        # Take initial snapshot
        self._take_snapshot()
        
        self.monitoring = True
        self.monitor_thread = threading.Thread(
            target=self._monitor_loop,
            args=(interval,),
            daemon=True
        )
        self.monitor_thread.start()
        
        self.logger.log("MONITOR_START", {
            'message': 'File system monitoring started',
            'interval': interval
        }, 'INFO')
    
    def stop_monitoring(self):
        """Stop monitoring."""
        self.monitoring = False
        if self.monitor_thread:
            self.monitor_thread.join(timeout=2)
        
        print("⏹️  File system monitoring stopped")
        self.logger.log("MONITOR_STOP", {
            'message': 'File system monitoring stopped'
        }, 'INFO')
    
    def _take_snapshot(self):
        """Take snapshot of current file states."""
        self.file_states = {}
        
        for file_path in self.sandbox.get_all_files():
            self.file_states[str(file_path)] = {
                'size': file_path.stat().st_size,
                'mtime': file_path.stat().st_mtime,
                'name': file_path.name
            }
    
    def _monitor_loop(self, interval: float):
        """Monitoring loop running in separate thread."""
        while self.monitoring:
            time.sleep(interval)
            self._check_changes()
    
    def _check_changes(self):
        """Check for file system changes."""
        current_files = {str(f): f for f in self.sandbox.get_all_files()}
        
        # Check for new files
        for file_path_str, file_path in current_files.items():
            if file_path_str not in self.file_states:
                self.logger.log("FILE_CREATED", {
                    'message': f'New file detected: {file_path.name}',
                    'path': file_path_str
                }, 'WARNING')
                
                # Add to tracking
                self.file_states[file_path_str] = {
                    'size': file_path.stat().st_size,
                    'mtime': file_path.stat().st_mtime,
                    'name': file_path.name
                }
        
        # Check for deleted files
        for file_path_str in list(self.file_states.keys()):
            if file_path_str not in current_files:
                self.logger.log("FILE_DELETED", {
                    'message': f'File deleted: {self.file_states[file_path_str]["name"]}',
                    'path': file_path_str
                }, 'WARNING')
                
                del self.file_states[file_path_str]
        
        # Check for modifications
        for file_path_str, file_path in current_files.items():
            if file_path_str in self.file_states:
                old_state = self.file_states[file_path_str]
                new_mtime = file_path.stat().st_mtime
                
                if new_mtime > old_state['mtime']:
                    self.logger.log("FILE_MODIFIED", {
                        'message': f'File modified: {file_path.name}',
                        'path': file_path_str
                    }, 'WARNING')
                    
                    # Update state
                    self.file_states[file_path_str]['mtime'] = new_mtime
                    self.file_states[file_path_str]['size'] = file_path.stat().st_size


class ProcessSimulator:
    """
    Simulates malware process behaviors: persistence, propagation, data exfiltration.
    """
    
    def __init__(self, sandbox: SandboxEnvironment, logger: ActivityLogger):
        self.sandbox = sandbox
        self.logger = logger
        
    def simulate_persistence(self):
        """Simulate creating persistence mechanisms."""
        print("\n🔄 Simulating Persistence Mechanisms...")
        
        # Simulate startup script creation
        startup_script = self.sandbox.base_path / "system" / "startup.sh"
        with open(startup_script, 'w') as f:
            f.write("#!/bin/bash\n")
            f.write("# [SIMULATED] Malware startup script\n")
            f.write("# In real malware, this would ensure the malware runs on boot\n")
            f.write("echo 'ByteGhost simulation running...'\n")
        
        self.logger.log("PERSISTENCE_CREATED", {
            'message': 'Startup script created',
            'location': str(startup_script),
            'type': 'startup_script'
        }, 'CRITICAL')
        
        # Simulate registry modification (simulated via file)
        registry_file = self.sandbox.base_path / "system" / "registry_modification.txt"
        with open(registry_file, 'w') as f:
            f.write("[SIMULATED] Registry Modification\n")
            f.write("Key: HKEY_CURRENT_USER\\Software\\Microsoft\\Windows\\CurrentVersion\\Run\n")
            f.write("Value: ByteGhost\n")
            f.write("Data: C:\\malware\\byteghost.exe\n")
        
        self.logger.log("REGISTRY_MODIFIED", {
            'message': 'Registry modification simulated',
            'key': 'Run',
            'purpose': 'Auto-start on boot'
        }, 'CRITICAL')
        
        print("✓ Persistence mechanisms simulated")
    
    def simulate_propagation(self):
        """Simulate malware attempting to spread."""
        print("\n🌐 Simulating Propagation Attempts...")
        
        # Simulate network scanning
        target_ips = [
            '192.168.1.1', '192.168.1.100', '192.168.1.150',
            '10.0.0.1', '10.0.0.50'
        ]
        
        for ip in target_ips:
            time.sleep(0.2)
            self.logger.log("NETWORK_SCAN", {
                'message': f'Scanning network target: {ip}',
                'target': ip,
                'ports': [22, 80, 443, 445, 3389]
            }, 'WARNING')
        
        # Simulate USB propagation
        usb_path = self.sandbox.base_path / "system" / "usb_autorun.inf"
        with open(usb_path, 'w') as f:
            f.write("[SIMULATED] USB Autorun\n")
            f.write("[autorun]\n")
            f.write("open=byteghost.exe\n")
            f.write("action=Open Folder\n")
        
        self.logger.log("USB_PROPAGATION", {
            'message': 'USB autorun file created',
            'location': str(usb_path),
            'purpose': 'Spread via removable media'
        }, 'CRITICAL')
        
        print(f"✓ Scanned {len(target_ips)} network targets")
        print("✓ USB propagation mechanism simulated")
    
    def simulate_data_exfiltration(self):
        """Simulate data collection and exfiltration."""
        print("\n📤 Simulating Data Exfiltration...")
        
        # Collect sensitive file information
        target_files = self.sandbox.get_files_by_type(['.txt'])
        
        exfil_data = {
            'timestamp': datetime.now().isoformat(),
            'files_collected': [],
            'total_size': 0
        }
        
        for file_path in target_files:
            file_info = {
                'name': file_path.name,
                'path': str(file_path),
                'size': file_path.stat().st_size,
                'modified': datetime.fromtimestamp(file_path.stat().st_mtime).isoformat()
            }
            exfil_data['files_collected'].append(file_info)
            exfil_data['total_size'] += file_info['size']
        
        # Save exfiltration manifest
        exfil_file = self.sandbox.base_path / "system" / "exfiltration_manifest.json"
        with open(exfil_file, 'w') as f:
            json.dump(exfil_data, f, indent=2)
        
        self.logger.log("DATA_EXFILTRATION", {
            'message': f'Data exfiltration simulated',
            'files_collected': len(target_files),
            'total_size': exfil_data['total_size'],
            'destination': 'command_and_control_server (simulated)'
        }, 'CRITICAL')
        
        print(f"✓ Collected information on {len(target_files)} files")
        print(f"✓ Total size: {exfil_data['total_size']} bytes")


class ByteGhostSimulator:
    """
    Main orchestrator for ByteGhost malware behavior simulations.
    """
    
    def __init__(self):
        self.sandbox = SandboxEnvironment()
        self.logger = ActivityLogger()
        self.ransomware = None
        self.file_monitor = None
        self.process_sim = None
        
    def initialize(self):
        """Initialize all components."""
        print("\n" + "="*70)
        print(" "*20 + "👻 BYTEGHOST 👻")
        print(" "*12 + "Educational Malware Behavior Simulator")
        print(" "*20 + "by Michael Semera")
        print("="*70)
        print("\n⚠️  DISCLAIMER: Educational tool only. Safe sandbox environment.")
        print("="*70 + "\n")
        
        # Initialize sandbox
        self.sandbox.initialize()
        
        # Initialize components
        self.ransomware = RansomwareSimulator(self.sandbox, self.logger)
        self.file_monitor = FileMonitor(self.sandbox, self.logger)
        self.process_sim = ProcessSimulator(self.sandbox, self.logger)
        
        self.logger.log("BYTEGHOST_INIT", {
            'message': 'ByteGhost initialized successfully',
            'sandbox': str(self.sandbox.base_path)
        }, 'INFO')
    
    def run_full_simulation(self):
        """Run complete malware behavior simulation."""
        print("\n🎬 Starting Full Malware Behavior Simulation...\n")
        
        # Start file monitoring
        self.file_monitor.start_monitoring(interval=0.5)
        time.sleep(1)
        
        # Phase 1: Persistence
        print("\n" + "="*70)
        print("PHASE 1: ESTABLISHING PERSISTENCE")
        print("="*70)
        self.process_sim.simulate_persistence()
        time.sleep(2)
        
        # Phase 2: Reconnaissance
        print("\n" + "="*70)
        print("PHASE 2: RECONNAISSANCE & PROPAGATION")
        print("="*70)
        self.process_sim.simulate_propagation()
        time.sleep(2)
        
        # Phase 3: Data Collection
        print("\n" + "="*70)
        print("PHASE 3: DATA COLLECTION")
        print("="*70)
        self.process_sim.simulate_data_exfiltration()
        time.sleep(2)
        
        # Phase 4: Ransomware
        print("\n" + "="*70)
        print("PHASE 4: FILE ENCRYPTION (RANSOMWARE)")
        print("="*70)
        self.ransomware.simulate_encryption()
        time.sleep(2)
        
        # Stop monitoring
        self.file_monitor.stop_monitoring()
        
        print("\n" + "="*70)
        print("SIMULATION COMPLETE")
        print("="*70)
        
        # Generate report
        self.logger.generate_report()
        
        # Show statistics
        stats = self.logger.get_statistics()
        print(f"\nSimulation Statistics:")
        print(f"  Duration: {stats['duration']:.2f} seconds")
        print(f"  Total Activities: {stats['total_activities']}")
        print(f"  Critical Events: {stats['by_severity'].get('CRITICAL', 0)}")
    
    def restore_environment(self):
        """Restore files to original state."""
        print("\n🔧 Restoring Environment...")
        self.ransomware.restore_files()
        print("✓ Environment restored")
    
    def cleanup(self):
        """Clean up sandbox environment."""
        response = input("\n🗑️  Delete sandbox directory? (y/n): ")
        if response.lower() == 'y':
            self.sandbox.cleanup()
        else:
            print(f"Sandbox preserved at: {self.sandbox.base_path.absolute()}")


def main():
    """Main entry point."""
    simulator = ByteGhostSimulator()
    
    try:
        # Initialize
        simulator.initialize()
        
        # Run simulation
        input("\nPress Enter to start simulation...")
        simulator.run_full_simulation()
        
        # Offer restoration
        input("\nPress Enter to restore files...")
        simulator.restore_environment()
        
        # Show ransom note
        ransom_note_path = simulator.sandbox.base_path / "RANSOM_NOTE.txt"
        if ransom_note_path.exists():
            print("\n" + "="*70)
            print("RANSOM NOTE CONTENT:")
            print("="*70)
            with open(ransom_note_path, 'r') as f:
                print(f.read())
        
    except KeyboardInterrupt:
        print("\n\n⚠️  Simulation interrupted by user")
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()
    finally:
        # Cleanup
        simulator.cleanup()
        print("\n👋 ByteGhost simulation ended")


if __name__ == "__main__":
    main()
