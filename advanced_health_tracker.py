"""
Advanced Health & Habit Tracker with Visualization
Dependencies: matplotlib, pandas
Install with: pip install matplotlib pandas
"""

import json
import os
from datetime import datetime, timedelta
from pathlib import Path
import csv

try:
    import matplotlib.pyplot as plt
    import pandas as pd
    VISUALIZATION_AVAILABLE = True
except ImportError:
    VISUALIZATION_AVAILABLE = False
    print("Note: Install matplotlib and pandas for visualization: pip install matplotlib pandas")

class AdvancedHealthTracker:
    def __init__(self, data_file='health_data.json'):
        self.data_file = data_file
        self.data = self.load_data()
    
    def load_data(self):
        """Load data from JSON file"""
        if os.path.exists(self.data_file):
            with open(self.data_file, 'r') as f:
                return json.load(f)
        return {'habits': {}, 'health_metrics': {}}
    
    def save_data(self):
        """Save data to JSON"""
        with open(self.data_file, 'w') as f:
            json.dump(self.data, f, indent=2)
    
    def add_habit(self, name, category='general'):
        """Add new habit"""
        if name in self.data['habits']:
            return f"Habit already exists!"
        
        self.data['habits'][name] = {
            'category': category,
            'created': datetime.now().isoformat(),
            'log': {}
        }
        self.save_data()
        return f"[OK] Habit '{name}' added!"
    
    def log_habit(self, name, date=None, completed=True):
        """Log habit completion"""
        if name not in self.data['habits']:
            return f"Habit '{name}' not found!"
        
        if date is None:
            date = datetime.now().strftime('%Y-%m-%d')
        
        self.data['habits'][name]['log'][date] = completed
        self.save_data()
        status = "completed" if completed else "skipped"
        return f"[OK] {name} {status} on {date}"
    
    def log_metric(self, metric, value, date=None, unit=''):
        """Log health metric"""
        if date is None:
            date = datetime.now().strftime('%Y-%m-%d')
        
        if metric not in self.data['health_metrics']:
            self.data['health_metrics'][metric] = {'unit': unit, 'log': {}}
        
        if date not in self.data['health_metrics'][metric]['log']:
            self.data['health_metrics'][metric]['log'][date] = []
        
        self.data['health_metrics'][metric]['log'][date].append(value)
        self.data['health_metrics'][metric]['unit'] = unit
        self.save_data()
        return f"[OK] {metric}: {value}{unit} logged on {date}"
    
    def get_streak(self, habit_name):
        """Get current streak"""
        if habit_name not in self.data['habits']:
            return 0
        
        dates = sorted(self.data['habits'][habit_name]['log'].keys())
        if not dates:
            return 0
        
        streak = 0
        current = datetime.now().date()
        
        for date_str in reversed(dates):
            log_date = datetime.strptime(date_str, '%Y-%m-%d').date()
            if log_date == current and self.data['habits'][habit_name]['log'][date_str]:
                streak += 1
                current -= timedelta(days=1)
            elif log_date == current:
                current -= timedelta(days=1)
            elif (current - log_date).days > 1:
                break
        
        return streak
    
    def get_completion_rate(self, habit_name, days=30):
        """Get completion percentage"""
        if habit_name not in self.data['habits']:
            return 0
        
        dates = self.data['habits'][habit_name]['log']
        cutoff = (datetime.now() - timedelta(days=days)).strftime('%Y-%m-%d')
        
        recent = [(d, dates[d]) for d in dates if d >= cutoff]
        if not recent:
            return 0
        
        completed = sum(1 for _, v in recent if v)
        return round((completed / len(recent)) * 100, 1)
    
    def plot_habit_progress(self, habit_name):
        """Plot habit completion over time"""
        if not VISUALIZATION_AVAILABLE:
            return "Matplotlib not installed. Use: pip install matplotlib"
        
        if habit_name not in self.data['habits']:
            return "Habit not found"
        
        dates = sorted(self.data['habits'][habit_name]['log'].keys())
        if not dates:
            return "No data to plot"
        
        completions = [1 if self.data['habits'][habit_name]['log'][d] else 0 for d in dates]
        
        plt.figure(figsize=(12, 5))
        plt.bar(dates, completions, color='#4CAF50', alpha=0.7)
        plt.title(f"Habit Progress: {habit_name}", fontsize=14, fontweight='bold')
        plt.xlabel("Date")
        plt.ylabel("Completed")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()
        return "Chart displayed"
    
    def plot_health_metric(self, metric_name):
        """Plot health metric trend"""
        if not VISUALIZATION_AVAILABLE:
            return "Matplotlib not installed"
        
        if metric_name not in self.data['health_metrics']:
            return "Metric not found"
        
        metric_data = self.data['health_metrics'][metric_name]['log']
        dates = sorted(metric_data.keys())
        
        # Average values for each date
        values = [sum(metric_data[d]) / len(metric_data[d]) for d in dates]
        
        plt.figure(figsize=(12, 5))
        plt.plot(dates, values, marker='o', linestyle='-', color='#2196F3', linewidth=2)
        plt.fill_between(range(len(dates)), values, alpha=0.3, color='#2196F3')
        plt.title(f"{metric_name} Trend", fontsize=14, fontweight='bold')
        plt.xlabel("Date")
        plt.ylabel(f"{metric_name} ({self.data['health_metrics'][metric_name]['unit']})")
        plt.xticks(rotation=45)
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.show()
        return "Chart displayed"
    
    def export_csv(self, filename='health_data.csv'):
        """Export all data to CSV"""
        with open(filename, 'w', newline='') as f:
            writer = csv.writer(f)
            
            # Export habits
            writer.writerow(['HABITS'])
            writer.writerow(['Habit', 'Category', 'Created', 'Streak', 'Completion Rate (30d)'])
            
            for habit_name, habit_data in self.data['habits'].items():
                streak = self.get_streak(habit_name)
                rate = self.get_completion_rate(habit_name)
                writer.writerow([habit_name, habit_data['category'], habit_data['created'], streak, f"{rate}%"])
            
            writer.writerow([])
            writer.writerow(['HEALTH METRICS'])
            writer.writerow(['Metric', 'Unit', 'Latest', 'Average', 'Min', 'Max'])
            
            for metric_name, metric_data in self.data['health_metrics'].items():
                log = metric_data['log']
                all_values = [v for values in log.values() for v in values]
                
                if all_values:
                    latest_date = sorted(log.keys())[-1]
                    latest = sum(log[latest_date]) / len(log[latest_date])
                    avg = sum(all_values) / len(all_values)
                    
                    writer.writerow([
                        metric_name,
                        metric_data['unit'],
                        round(latest, 2),
                        round(avg, 2),
                        min(all_values),
                        max(all_values)
                    ])
        
        return f"Data exported to {filename}"
    
    def generate_summary(self):
        """Generate text summary"""
        summary = "\n" + "="*60 + "\n"
        summary += "HEALTH & HABIT TRACKER SUMMARY\n"
        summary += "="*60 + "\n\n"
        
        # Habits summary
        summary += "HABITS:\n" + "-"*60 + "\n"
        if self.data['habits']:
            for habit_name, habit_data in self.data['habits'].items():
                streak = self.get_streak(habit_name)
                rate = self.get_completion_rate(habit_name)
                summary += f"\n{habit_name} ({habit_data['category']})\n"
                summary += f"  [STREAK] {streak} days\n"
                summary += f"  [RATE] Completion Rate (30d): {rate}%\n"
                summary += f"  [LOGS] Total Logs: {len(habit_data['log'])}\n"
        else:
            summary += "No habits tracked.\n"
        
        # Metrics summary
        summary += "\n\nHEALTH METRICS:\n" + "-"*60 + "\n"
        if self.data['health_metrics']:
            for metric_name, metric_data in self.data['health_metrics'].items():
                log = metric_data['log']
                all_values = [v for values in log.values() for v in values]
                
                if all_values:
                    latest_date = sorted(log.keys())[-1]
                    latest = sum(log[latest_date]) / len(log[latest_date])
                    avg = sum(all_values) / len(all_values)
                    
                    summary += f"\n{metric_name} ({metric_data['unit']})\n"
                    summary += f"  Latest: {latest:.2f}\n"
                    summary += f"  Average: {avg:.2f}\n"
                    summary += f"  Range: {min(all_values):.2f} - {max(all_values):.2f}\n"
        else:
            summary += "No metrics tracked.\n"
        
        summary += "\n" + "="*60 + "\n"
        return summary

def main():
    tracker = AdvancedHealthTracker()
    
    print("\n[HEALTH & HABIT TRACKER]")
    print("Welcome to Health & Habit Tracker!\n")
    
    while True:
        print("\n" + "="*50)
        print("MENU".center(50))
        print("="*50)
        print("1.  Add Habit")
        print("2.  Log Habit")
        print("3.  Log Health Metric")
        print("4.  View Summary")
        print("5.  Plot Habit Progress")
        print("6.  Plot Health Metric")
        print("7.  Export to CSV")
        print("8.  View Streak")
        print("9.  View Completion Rate")
        print("0.  Exit")
        
        choice = input("\nSelect (0-9): ").strip()
        
        if choice == '1':
            name = input("Habit name: ").strip()
            category = input("Category (exercise/sleep/diet/mindfulness/general): ").strip() or 'general'
            print(tracker.add_habit(name, category))
        
        elif choice == '2':
            name = input("Habit name: ").strip()
            print(tracker.log_habit(name))
        
        elif choice == '3':
            metric = input("Metric (weight, water, sleep hours, etc.): ").strip()
            value = float(input("Value: "))
            unit = input("Unit (kg, liters, hours, etc.): ").strip()
            print(tracker.log_metric(metric, value, unit=unit))
        
        elif choice == '4':
            print(tracker.generate_summary())
        
        elif choice == '5':
            habit = input("Habit name: ").strip()
            print(tracker.plot_habit_progress(habit))
        
        elif choice == '6':
            metric = input("Metric name: ").strip()
            print(tracker.plot_health_metric(metric))
        
        elif choice == '7':
            filename = input("Filename (default: health_data.csv): ").strip() or 'health_data.csv'
            print(tracker.export_csv(filename))
        
        elif choice == '8':
            habit = input("Habit name: ").strip()
            streak = tracker.get_streak(habit)
            print(f"Current streak: {streak} days [FIRE]")
        
        elif choice == '9':
            habit = input("Habit name: ").strip()
            rate = tracker.get_completion_rate(habit)
            print(f"30-day completion rate: {rate}%")
        
        elif choice == '0':
            print("\n[SUCCESS] Keep up the great work! Goodbye!\n")
            break
        
        else:
            print("Invalid option!")

if __name__ == "__main__":
    main()
