#!/usr/bin/env python3
"""
Bauch - Hauptanwendung für Bauch-Tracking und Analyse
"""

import os
import sys
from datetime import datetime

class BauchTracker:
    def __init__(self):
        self.data_file = "bauch_data.txt"
        self.log_file = "bauch_log.txt"
        
    def log(self, message):
        """Loggt eine Nachricht mit Zeitstempel"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{timestamp}] {message}"
        print(log_entry)
        
        with open(self.log_file, "a", encoding="utf-8") as f:
            f.write(log_entry + "\n")
    
    def track_measurement(self, measurement, value, unit="cm"):
        """Speichert eine neue Messung"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        entry = f"{timestamp},{measurement},{value},{unit}"
        
        with open(self.data_file, "a", encoding="utf-8") as f:
            f.write(entry + "\n")
        
        self.log(f"Messung gespeichert: {measurement} = {value}{unit}")
    
    def show_measurements(self):
        """Zeigt alle gespeicherten Messungen"""
        if not os.path.exists(self.data_file):
            print("Keine Daten vorhanden.")
            return
        
        print("\n=== Bauch-Messungen ===")
        with open(self.data_file, "r", encoding="utf-8") as f:
            for line in f:
                timestamp, measurement, value, unit = line.strip().split(",")
                print(f"{timestamp}: {measurement} = {value}{unit}")
        print()
    
    def analyze_trends(self):
        """Analysiert Trends in den Daten"""
        if not os.path.exists(self.data_file):
            print("Keine Daten für Analyse vorhanden.")
            return
        
        print("\n=== Trend-Analyse ===")
        # Hier könnten komplexere Analysen implementiert werden
        print("Trend-Analyse noch nicht implementiert.")
        print()

def main():
    tracker = BauchTracker()
    
    print("=== Bauch Tracker ===")
    print("1. Neue Messung hinzufügen")
    print("2. Messungen anzeigen")
    print("3. Trends analysieren")
    print("4. Beenden")
    
    while True:
        choice = input("\nWähle eine Option (1-4): ").strip()
        
        if choice == "1":
            measurement = input("Messung (z.B. Bauchumfang): ").strip()
            value = input("Wert: ").strip()
            unit = input("Einheit (Standard: cm): ").strip() or "cm"
            
            try:
                float(value)
                tracker.track_measurement(measurement, value, unit)
            except ValueError:
                print("Fehler: Wert muss eine Zahl sein.")
        
        elif choice == "2":
            tracker.show_measurements()
        
        elif choice == "3":
            tracker.analyze_trends()
        
        elif choice == "4":
            print("Auf Wiedersehen!")
            break
        
        else:
            print("Ungültige Auswahl. Bitte 1-4 eingeben.")

if __name__ == "__main__":
    main()
