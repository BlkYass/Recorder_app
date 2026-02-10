#!/usr/bin/env python3
"""
Simple Screen Recorder - Like Screenity
Clean, simple, and working solution
"""

import tkinter as tk
from tkinter import ttk, messagebox
import subprocess
import threading
import os
from datetime import datetime

class SimpleRecorder:
    def __init__(self, root):
        self.root = root
        self.root.title("Screen Recorder")
        self.root.geometry("500x600")
        self.root.resizable(False, False)
        
        self.recording = False
        self.process = None
        self.output_file = None
        
        # Data
        self.monitors = []
        self.windows = []
        self.audio_devices = []
        
        self.create_ui()
        
    def create_ui(self):
        # Title
        tk.Label(self.root, text="🎥 Screen Recorder", 
                font=("Arial", 20, "bold")).pack(pady=15)
        
        # === SCREEN SELECTION ===
        screen_frame = tk.LabelFrame(self.root, text="Screen to Record", 
                                    font=("Arial", 10, "bold"), padx=15, pady=10)
        screen_frame.pack(fill="x", padx=20, pady=5)
        
        self.screen_mode = tk.StringVar(value="full")
        
        tk.Radiobutton(screen_frame, text="Full Desktop", 
                      variable=self.screen_mode, value="full",
                      font=("Arial", 10)).pack(anchor="w", pady=2)
        
        tk.Radiobutton(screen_frame, text="Specific Monitor", 
                      variable=self.screen_mode, value="monitor",
                      font=("Arial", 10)).pack(anchor="w", pady=2)
        
        monitor_select = tk.Frame(screen_frame)
        monitor_select.pack(fill="x", padx=20, pady=2)
        
        tk.Button(monitor_select, text="Scan Monitors", 
                 command=self.scan_monitors, width=12).pack(side="left", padx=2)
        
        self.monitor_combo = ttk.Combobox(monitor_select, state="readonly", width=35)
        self.monitor_combo.pack(side="left", fill="x", expand=True, padx=2)
        
        tk.Radiobutton(screen_frame, text="Specific Window", 
                      variable=self.screen_mode, value="window",
                      font=("Arial", 10)).pack(anchor="w", pady=2)
        
        window_select = tk.Frame(screen_frame)
        window_select.pack(fill="x", padx=20, pady=2)
        
        tk.Button(window_select, text="Scan Windows", 
                 command=self.scan_windows, width=12).pack(side="left", padx=2)
        
        self.window_combo = ttk.Combobox(window_select, state="readonly", width=35)
        self.window_combo.pack(side="left", fill="x", expand=True, padx=2)
        
        # === AUDIO SELECTION ===
        audio_frame = tk.LabelFrame(self.root, text="Audio to Record", 
                                   font=("Arial", 10, "bold"), padx=15, pady=10)
        audio_frame.pack(fill="x", padx=20, pady=5)
        
        tk.Button(audio_frame, text="🔄 Scan Audio Devices", 
                 command=self.scan_audio, 
                 bg="#3b82f6", fg="white", font=("Arial", 9, "bold")).pack(pady=5)
        
        self.use_system_audio = tk.BooleanVar(value=False)
        tk.Checkbutton(audio_frame, text="System Audio (speakers/apps)", 
                      variable=self.use_system_audio, 
                      font=("Arial", 10)).pack(anchor="w", pady=2)
        
        self.system_combo = ttk.Combobox(audio_frame, state="readonly", width=50)
        self.system_combo.pack(fill="x", padx=20, pady=2)
        
        self.use_mic = tk.BooleanVar(value=False)
        tk.Checkbutton(audio_frame, text="Microphone", 
                      variable=self.use_mic, 
                      font=("Arial", 10)).pack(anchor="w", pady=2)
        
        self.mic_combo = ttk.Combobox(audio_frame, state="readonly", width=50)
        self.mic_combo.pack(fill="x", padx=20, pady=2)
        
        # === SETTINGS ===
        settings_frame = tk.LabelFrame(self.root, text="Settings", 
                                      font=("Arial", 10, "bold"), padx=15, pady=10)
        settings_frame.pack(fill="x", padx=20, pady=5)
        
        quality_row = tk.Frame(settings_frame)
        quality_row.pack(fill="x", pady=2)
        tk.Label(quality_row, text="Quality:", width=10, anchor="w").pack(side="left")
        self.quality = ttk.Combobox(quality_row, state="readonly", width=15,
                                   values=["Low", "Medium", "High"])
        self.quality.set("Medium")
        self.quality.pack(side="left")
        
        # === STATUS ===
        status_frame = tk.Frame(self.root)
        status_frame.pack(pady=15)
        
        self.status_label = tk.Label(status_frame, text="Ready", 
                                     font=("Arial", 12, "bold"), fg="green")
        self.status_label.pack()
        
        self.timer_label = tk.Label(status_frame, text="00:00:00", 
                                    font=("Arial", 18))
        self.timer_label.pack()
        
        # === BUTTONS ===
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=10)
        
        self.start_btn = tk.Button(btn_frame, text="🔴 START", 
                                   command=self.start_recording,
                                   bg="#dc2626", fg="white",
                                   font=("Arial", 14, "bold"),
                                   width=12, height=2)
        self.start_btn.pack(side="left", padx=5)
        
        self.stop_btn = tk.Button(btn_frame, text="⏹ STOP", 
                                  command=self.stop_recording,
                                  bg="gray", fg="white",
                                  font=("Arial", 14, "bold"),
                                  width=12, height=2,
                                  state="disabled")
        self.stop_btn.pack(side="left", padx=5)
        
        self.info_label = tk.Label(self.root, text="", 
                                   font=("Arial", 8), fg="gray")
        self.info_label.pack()
    
    def scan_monitors(self):
        """Scan for monitors"""
        try:
            ps = '''
Add-Type -AssemblyName System.Windows.Forms
[System.Windows.Forms.Screen]::AllScreens | ForEach-Object {
    $primary = if ($_.Primary) { "PRIMARY" } else { "" }
    Write-Output "$($_.DeviceName)|$($_.Bounds.X)|$($_.Bounds.Y)|$($_.Bounds.Width)|$($_.Bounds.Height)|$primary"
}
'''
            result = subprocess.run(['powershell', '-Command', ps],
                                  capture_output=True, text=True, timeout=5)
            
            self.monitors = []
            for line in result.stdout.strip().split('\n'):
                parts = line.split('|')
                if len(parts) >= 5:
                    self.monitors.append({
                        'name': parts[0],
                        'x': int(parts[1]),
                        'y': int(parts[2]),
                        'width': int(parts[3]),
                        'height': int(parts[4]),
                        'primary': parts[5] if len(parts) > 5 else ''
                    })
            
            options = []
            for i, m in enumerate(self.monitors, 1):
                primary = " (PRIMARY)" if m['primary'] else ""
                options.append(f"Monitor {i}{primary} - {m['width']}x{m['height']}")
            
            self.monitor_combo['values'] = options
            if options:
                self.monitor_combo.current(0)
            
            messagebox.showinfo("Monitors", f"Found {len(self.monitors)} monitor(s)")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to scan monitors:\n{e}")
    
    def scan_windows(self):
        """Scan for windows"""
        try:
            ps = 'Get-Process | Where-Object {$_.MainWindowTitle} | Select-Object -ExpandProperty MainWindowTitle'
            result = subprocess.run(['powershell', '-Command', ps],
                                  capture_output=True, text=True, timeout=5)
            
            self.windows = [w.strip() for w in result.stdout.split('\n') if w.strip()]
            
            self.window_combo['values'] = self.windows
            if self.windows:
                self.window_combo.current(0)
            
            messagebox.showinfo("Windows", f"Found {len(self.windows)} window(s)")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to scan windows:\n{e}")
    
    def scan_audio(self):
        """Scan for audio devices"""
        try:
            result = subprocess.run(
                ['ffmpeg', '-list_devices', 'true', '-f', 'dshow', '-i', 'dummy'],
                capture_output=True, text=True, timeout=10
            )
            
            # Parse devices from stderr
            lines = result.stderr.split('\n')
            
            system_devices = []
            mic_devices = []
            
            for line in lines:
                if '(audio)' in line and '"' in line:
                    start = line.find('"') + 1
                    end = line.find('"', start)
                    if start > 0 and end > start:
                        device = line[start:end]
                        
                        # Categorize devices
                        lower = device.lower()
                        if 'stereo mix' in lower or 'wave out' in lower or 'what u hear' in lower or 'loopback' in lower:
                            system_devices.append(device)
                        elif 'microphone' in lower or 'mic' in lower:
                            mic_devices.append(device)
                        else:
                            # Add to both if unsure
                            system_devices.append(device)
                            mic_devices.append(device)
            
            # Update comboboxes
            if system_devices:
                self.system_combo['values'] = system_devices
                self.system_combo.current(0)
            
            if mic_devices:
                self.mic_combo['values'] = mic_devices
                self.mic_combo.current(0)
            
            total = len(set(system_devices + mic_devices))
            
            if total == 0:
                messagebox.showwarning("No Audio Devices",
                    "No audio devices found!\n\n" +
                    "To enable:\n" +
                    "1. Right-click speaker icon → Sounds\n" +
                    "2. Recording tab\n" +
                    "3. Right-click → Show Disabled Devices\n" +
                    "4. Enable 'Stereo Mix' and/or Microphone")
            else:
                msg = f"Found {total} audio device(s):\n\n"
                if system_devices:
                    msg += f"System Audio: {len(system_devices)} device(s)\n"
                if mic_devices:
                    msg += f"Microphones: {len(mic_devices)} device(s)\n"
                messagebox.showinfo("Audio Devices", msg)
                
        except FileNotFoundError:
            messagebox.showerror("Error", "FFmpeg not found!\n\nPlease install FFmpeg first.")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to scan audio:\n{e}")
    
    def build_command(self):
        """Build FFmpeg command"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.output_file = f"recording_{timestamp}.mp4"
        
        cmd = ['ffmpeg']
        
        # === VIDEO INPUT ===
        mode = self.screen_mode.get()
        
        if mode == "full":
            cmd.extend(['-f', 'gdigrab', '-framerate', '30', '-i', 'desktop'])
            
        elif mode == "monitor":
            idx = self.monitor_combo.current()
            if idx < 0 or idx >= len(self.monitors):
                raise ValueError("Please select a monitor")
            
            m = self.monitors[idx]
            cmd.extend([
                '-f', 'gdigrab',
                '-framerate', '30',
                '-offset_x', str(m['x']),
                '-offset_y', str(m['y']),
                '-video_size', f"{m['width']}x{m['height']}",
                '-i', 'desktop'
            ])
            
        elif mode == "window":
            window = self.window_combo.get()
            if not window:
                raise ValueError("Please select a window")
            cmd.extend(['-f', 'gdigrab', '-framerate', '30', '-i', f'title={window}'])
        
        # === AUDIO INPUTS ===
        audio_inputs = []
        
        if self.use_system_audio.get():
            device = self.system_combo.get()
            if device:
                audio_inputs.append(device)
        
        if self.use_mic.get():
            device = self.mic_combo.get()
            if device:
                audio_inputs.append(device)
        
        # Add audio inputs to command
        for device in audio_inputs:
            cmd.extend(['-f', 'dshow', '-i', f'audio={device}'])
        
        # Mix audio if multiple sources
        if len(audio_inputs) > 1:
            cmd.extend(['-filter_complex', f'amix=inputs={len(audio_inputs)}:duration=longest'])
        
        # === ENCODING ===
        quality_map = {
            'Low': '28',
            'Medium': '23',
            'High': '18'
        }
        crf = quality_map[self.quality.get()]
        
        cmd.extend([
            '-c:v', 'libx264',
            '-preset', 'ultrafast',
            '-crf', crf,
            '-pix_fmt', 'yuv420p'
        ])
        
        if audio_inputs:
            cmd.extend(['-c:a', 'aac', '-b:a', '192k'])
        
        cmd.append(self.output_file)
        
        return cmd
    
    def start_recording(self):
        """Start recording"""
        try:
            cmd = self.build_command()
            
            # Update UI
            self.recording = True
            self.start_btn.config(state="disabled")
            self.stop_btn.config(state="normal", bg="#dc2626")
            self.status_label.config(text="● RECORDING", fg="red")
            self.info_label.config(text=f"Saving to: {self.output_file}")
            
            # Start FFmpeg
            def run():
                self.process = subprocess.Popen(
                    cmd,
                    stdin=subprocess.PIPE,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE
                )
                self.process.wait()
            
            threading.Thread(target=run, daemon=True).start()
            
            # Start timer
            self.start_time = datetime.now()
            self.update_timer()
            
        except ValueError as e:
            messagebox.showerror("Error", str(e))
        except Exception as e:
            messagebox.showerror("Error", f"Failed to start recording:\n{e}")
            self.reset_ui()
    
    def stop_recording(self):
        """Stop recording"""
        if self.process:
            try:
                # Send quit command to FFmpeg
                self.process.stdin.write(b'q')
                self.process.stdin.flush()
                self.process.wait(timeout=5)
            except:
                self.process.terminate()
        
        self.recording = False
        self.reset_ui()
        
        # Show result
        if self.output_file and os.path.exists(self.output_file):
            size_mb = os.path.getsize(self.output_file) / (1024 * 1024)
            messagebox.showinfo("Recording Saved",
                f"File: {self.output_file}\n"
                f"Size: {size_mb:.1f} MB\n\n"
                f"Location: {os.path.abspath(self.output_file)}")
        else:
            messagebox.showerror("Error", "Recording file was not created!")
    
    def reset_ui(self):
        """Reset UI to ready state"""
        self.status_label.config(text="Ready", fg="green")
        self.start_btn.config(state="normal")
        self.stop_btn.config(state="disabled", bg="gray")
        self.timer_label.config(text="00:00:00")
        self.info_label.config(text="")
    
    def update_timer(self):
        """Update recording timer"""
        if self.recording:
            elapsed = (datetime.now() - self.start_time).total_seconds()
            hours = int(elapsed // 3600)
            minutes = int((elapsed % 3600) // 60)
            seconds = int(elapsed % 60)
            self.timer_label.config(text=f"{hours:02d}:{minutes:02d}:{seconds:02d}")
            self.root.after(1000, self.update_timer)

def check_ffmpeg():
    """Check if FFmpeg is installed"""
    try:
        subprocess.run(['ffmpeg', '-version'], 
                      capture_output=True, check=True, timeout=5)
        return True
    except:
        return False

def main():
    if not check_ffmpeg():
        root = tk.Tk()
        root.withdraw()
        messagebox.showerror("FFmpeg Required",
            "FFmpeg is not installed or not in PATH.\n\n" +
            "Download from: https://www.gyan.dev/ffmpeg/builds/\n" +
            "Extract and add to PATH, or place this script in the bin folder.")
        return
    
    root = tk.Tk()
    app = SimpleRecorder(root)
    root.mainloop()

if __name__ == "__main__":
    main()
