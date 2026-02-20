import json
import os
from datetime import datetime, timedelta
from pathlib import Path

class HealthHabitTracker:
    def __init__(self, data_file='health_data.json'):
        self.data_file = data_file
        self.data = self.load_data()
    
    def load_data(self):
        """Load data from JSON file or create new"""
        if os.path.exists(self.data_file):
            with open(self.data_file, 'r') as f:
                return json.load(f)
        return {
            'habits': {},
            'health_metrics': {},
            'daily_logs': {}
        }
    
    def save_data(self):
        """Save data to JSON file"""
        with open(self.data_file, 'w') as f:
            json.dump(self.data, f, indent=2)
    
    def add_habit(self, habit_name, category='general'):
        """Add a new habit to track"""
        if habit_name in self.data['habits']:
            return f"Habit '{habit_name}' already exists!"
        
        self.data['habits'][habit_name] = {
            'category': category,
            'created_date': datetime.now().isoformat(),
            'completed_days': []
        }
        self.save_data()
        return f"Habit '{habit_name}' added successfully!"
    
    def log_habit(self, habit_name, date=None):
        """Mark a habit as completed for the day"""
        if date is None:
            date = datetime.now().strftime('%Y-%m-%d')
        
        if habit_name not in self.data['habits']:
            return f"Habit '{habit_name}' not found!"
        
        if date not in self.data['habits'][habit_name]['completed_days']:
            self.data['habits'][habit_name]['completed_days'].append(date)
            self.save_data()
            return f"Logged '{habit_name}' for {date}"
        return f"'{habit_name}' already logged for {date}"
    
    def log_health_metric(self, metric_name, value, unit=''):
        """Log a health metric"""
        date = datetime.now().strftime('%Y-%m-%d')
        
        if metric_name not in self.data['health_metrics']:
            self.data['health_metrics'][metric_name] = []
        
        entry = {
            'date': date,
            'value': value,
            'unit': unit,
            'timestamp': datetime.now().isoformat()
        }
        self.data['health_metrics'][metric_name].append(entry)
        self.save_data()
        return f"{metric_name}: {value}{unit} logged for {date}"
    
    def get_habit_streak(self, habit_name):
        """Calculate current streak for a habit"""
        if habit_name not in self.data['habits']:
            return 0, "Habit not found"
        
        completed_days = sorted(self.data['habits'][habit_name]['completed_days'])
        if not completed_days:
            return 0, "No completions yet"
        
        streak = 1
        current_date = datetime.strptime(completed_days[-1], '%Y-%m-%d').date()
        
        for i in range(len(completed_days) - 2, -1, -1):
            prev_date = datetime.strptime(completed_days[i], '%Y-%m-%d').date()
            if (current_date - prev_date).days == 1:
                streak += 1
                current_date = prev_date
            else:
                break
        
        return streak, completed_days[-1]
    
    def get_habit_stats(self, habit_name):
        """Get statistics for a habit"""
        if habit_name not in self.data['habits']:
            return None
        
        habit = self.data['habits'][habit_name]
        total_days = len(habit['completed_days'])
        current_streak, last_completed = self.get_habit_streak(habit_name)
        
        # Calculate completion rate (last 30 days)
        today = datetime.now().date()
        thirty_days_ago = (today - timedelta(days=30)).strftime('%Y-%m-%d')
        recent_completions = [d for d in habit['completed_days'] if d >= thirty_days_ago]
        completion_rate = (len(recent_completions) / 30) * 100
        
        return {
            'name': habit_name,
            'category': habit['category'],
            'total_completions': total_days,
            'current_streak': current_streak,
            'last_completed': last_completed,
            'completion_rate_30d': round(completion_rate, 2)
        }
    
    def get_health_metric_summary(self, metric_name, days=30):
        """Get summary of health metrics"""
        if metric_name not in self.data['health_metrics']:
            return None
        
        metrics = self.data['health_metrics'][metric_name]
        
        # Filter by date range
        cutoff_date = (datetime.now() - timedelta(days=days)).strftime('%Y-%m-%d')
        recent_metrics = [m for m in metrics if m['date'] >= cutoff_date]
        
        if not recent_metrics:
            return None
        
        values = [m['value'] for m in recent_metrics]
        
        return {
            'metric': metric_name,
            'unit': recent_metrics[0]['unit'],
            'count': len(recent_metrics),
            'latest': recent_metrics[-1]['value'],
            'average': round(sum(values) / len(values), 2),
            'min': min(values),
            'max': max(values),
            'dates': [m['date'] for m in recent_metrics]
        }
    
    def display_dashboard(self):
        """Display overall health and habit dashboard"""
        print("\n" + "="*60)
        print("HEALTH & HABIT TRACKER DASHBOARD".center(60))
        print("="*60)
        
        print("\n[HABITS OVERVIEW]")
        print("-"*60)
        if self.data['habits']:
            for habit_name in self.data['habits']:
                stats = self.get_habit_stats(habit_name)
                print(f"\n[OK] {habit_name} ({stats['category']})")
                print(f"  Current Streak: {stats['current_streak']} days")
                print(f"  Total Completions: {stats['total_completions']}")
                print(f"  30-Day Rate: {stats['completion_rate_30d']}%")
                print(f"  Last Completed: {stats['last_completed']}")
        else:
            print("No habits tracked yet.")
        
        print("\n\n[HEALTH METRICS]")
        print("-"*60)
        if self.data['health_metrics']:
            for metric_name in self.data['health_metrics']:
                summary = self.get_health_metric_summary(metric_name)
                if summary:
                    print(f"\n{metric_name} ({summary['unit']})")
                    print(f"  Latest: {summary['latest']}")
                    print(f"  Average (30d): {summary['average']}")
                    print(f"  Range: {summary['min']} - {summary['max']}")
                    print(f"  Tracked Days: {summary['count']}")
        else:
            print("No health metrics tracked yet.")
        
        print("\n" + "="*60 + "\n")
    
    def list_habits(self):
        """List all habits"""
        if not self.data['habits']:
            return "No habits yet."
        
        habits_str = "Current Habits:\n"
        for habit_name, habit_info in self.data['habits'].items():
            habits_str += f"  - {habit_name} ({habit_info['category']})\n"
        return habits_str
    
    def delete_habit(self, habit_name):
        """Delete a habit"""
        if habit_name in self.data['habits']:
            del self.data['habits'][habit_name]
            self.save_data()
            return f"Habit '{habit_name}' deleted."
        return f"Habit '{habit_name}' not found."


def main():
    tracker = HealthHabitTracker()
    
    while True:
        print("\n" + "="*50)
        print("HEALTH & HABIT TRACKER".center(50))
        print("="*50)
        print("\n1. Add Habit")
        print("2. Log Habit Completion")
        print("3. Log Health Metric")
        print("4. View Dashboard")
        print("5. View Habit Statistics")
        print("6. View Health Metric Summary")
        print("7. List All Habits")
        print("8. Delete Habit")
        print("9. Exit")
        
        choice = input("\nSelect option (1-9): ").strip()
        
        if choice == '1':
            habit_name = input("Habit name: ").strip()
            category = input("Category (exercise/sleep/diet/mindfulness/general): ").strip() or 'general'
            print(tracker.add_habit(habit_name, category))
        
        elif choice == '2':
            print(tracker.list_habits())
            habit_name = input("Habit name to log: ").strip()
            date = input("Date (YYYY-MM-DD) or press Enter for today: ").strip() or None
            print(tracker.log_habit(habit_name, date))
        
        elif choice == '3':
            metric_name = input("Metric name (e.g., weight, water intake, sleep hours): ").strip()
            value = float(input("Value: "))
            unit = input("Unit (kg, liters, hours, etc.): ").strip()
            print(tracker.log_health_metric(metric_name, value, unit))
        
        elif choice == '4':
            tracker.display_dashboard()
        
        elif choice == '5':
            habit_name = input("Habit name: ").strip()
            stats = tracker.get_habit_stats(habit_name)
            if stats:
                print("\nHabit Statistics:")
                for key, value in stats.items():
                    print(f"  {key}: {value}")
            else:
                print("Habit not found.")
        
        elif choice == '6':
            metric_name = input("Metric name: ").strip()
            days = input("Days to analyze (default 30): ").strip()
            days = int(days) if days else 30
            summary = tracker.get_health_metric_summary(metric_name, days)
            if summary:
                print("\nMetric Summary:")
                for key, value in summary.items():
                    print(f"  {key}: {value}")
            else:
                print("Metric not found.")
        
        elif choice == '7':
            print(tracker.list_habits())
        
        elif choice == '8':
            habit_name = input("Habit name to delete: ").strip()
            print(tracker.delete_habit(habit_name))
        
        elif choice == '9':
            print("Goodbye! Keep tracking your health! 💪")
            break
        
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
