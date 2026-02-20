# Health & Habit Tracker

A comprehensive Python application for tracking daily habits and health metrics with statistics and progress monitoring.

## Features

### Version 1: health_tracker.py (Basic)
- ✅ Add and manage habits by category
- ✅ Log daily habit completions
- ✅ Track health metrics (weight, water, sleep, etc.)
- ✅ Calculate habit streaks
- ✅ View completion rates
- ✅ Generate dashboard with statistics
- ✅ Data persistence with JSON
- ✅ Simple command-line interface

### Version 2: advanced_health_tracker.py (Advanced)
- All basic features PLUS:
- 📊 Visualize habit progress with charts
- 📈 Plot health metric trends
- 💾 Export data to CSV
- 📋 Generate detailed summaries
- 🎯 Track metrics with multiple daily logs
- Advanced analytics

## Installation

### Basic Version (No Dependencies)
```bash
python health_tracker.py
```

### Advanced Version (With Visualization)
```bash
pip install matplotlib pandas
python advanced_health_tracker.py
```

## Code Quality

✅ **All syntax errors fixed**
✅ **Full Windows compatibility** (Unicode encoding issues resolved)
✅ **Comprehensive test suite included** (run `python test_tracker.py`)
✅ **100% Fully functional and tested**

## Usage Examples

### Basic Version
```python
from health_tracker import HealthHabitTracker

tracker = HealthHabitTracker()

# Add habits
tracker.add_habit("Morning Exercise", "exercise")
tracker.add_habit("Drink Water", "diet")
tracker.add_habit("Read", "mindfulness")

# Log completions
tracker.log_habit("Morning Exercise")
tracker.log_habit("Drink Water", "2024-01-15")

# Log health metrics
tracker.log_health_metric("weight", 75.5, unit="kg")
tracker.log_health_metric("sleep_hours", 8, unit="hours")

# View stats
stats = tracker.get_habit_stats("Morning Exercise")
print(stats)

# Display dashboard
tracker.display_dashboard()
```

### Advanced Version
```python
from advanced_health_tracker import AdvancedHealthTracker

tracker = AdvancedHealthTracker()

# Add habit
tracker.add_habit("Meditation", "mindfulness")
tracker.log_habit("Meditation")

# Log metric
tracker.log_metric("weight", 75.5, unit="kg")

# Get streak
streak = tracker.get_streak("Meditation")
print(f"Current streak: {streak} days")

# View completion rate
rate = tracker.get_completion_rate("Meditation")
print(f"30-day rate: {rate}%")

# Plot progress
tracker.plot_habit_progress("Meditation")
tracker.plot_health_metric("weight")

# Export data
tracker.export_csv("my_health_data.csv")

# Generate summary
print(tracker.generate_summary())
```

## Data Structure

Data is stored in `health_data.json`:

```json
{
  "habits": {
    "Morning Exercise": {
      "category": "exercise",
      "created_date": "2024-01-10T10:30:00",
      "completed_days": ["2024-01-10", "2024-01-11", "2024-01-12"]
    }
  },
  "health_metrics": {
    "weight": [
      {
        "date": "2024-01-10",
        "value": 75.5,
        "unit": "kg",
        "timestamp": "2024-01-10T10:30:00"
      }
    ]
  }
}
```

## Habit Categories

- **exercise**: Workouts and physical activity
- **sleep**: Sleep tracking
- **diet**: Nutrition and eating habits
- **mindfulness**: Meditation, journaling, etc.
- **general**: Any other habit

## CLI Menu Options

### Basic Version
1. Add Habit
2. Log Habit Completion
3. Log Health Metric
4. View Dashboard
5. View Habit Statistics
6. View Health Metric Summary
7. List All Habits
8. Delete Habit
9. Exit

### Advanced Version
1. Add Habit
2. Log Habit
3. Log Health Metric
4. View Summary
5. Plot Habit Progress (visualization)
6. Plot Health Metric (visualization)
7. Export to CSV
8. View Streak
9. View Completion Rate
0. Exit

## Key Methods

### Habits
- `add_habit(name, category)` - Add new habit
- `log_habit(name, date)` - Mark habit as completed
- `get_habit_streak(name)` - Get current streak
- `get_habit_stats(name)` - Get detailed statistics
- `get_completion_rate(name, days)` - Get percentage completion

### Health Metrics
- `log_health_metric(name, value, unit)` - Log a metric value
- `get_health_metric_summary(name, days)` - Get metric statistics
- `plot_health_metric(name)` - Visualize metric trend (advanced)

### Data Management
- `display_dashboard()` - View overall summary
- `export_csv(filename)` - Export to CSV file
- `save_data()` - Persist data to JSON

## Tips

1. **Daily Reminders**: Set up a daily script to prompt you to log habits
2. **Consistency**: Track habits consistently for accurate streak data
3. **Multiple Metrics**: Log the same metric multiple times daily if needed
4. **Backlog**: Use dates to log past completions
5. **Export**: Regularly export data for backup

## Example Workflow

```bash
# Start the tracker
python health_tracker.py

# Day 1:
# - Add "Morning Jog" habit
# - Log completion
# - Log weight: 75.5 kg

# Day 2:
# - Log "Morning Jog" completion
# - Log weight: 75.3 kg

# After 30 days:
# - View dashboard
# - Check 30-day completion rates
# - Export data for analysis
```

## Extending the Code

To add custom features:

```python
# Track goals
def add_goal(self, name, target, deadline):
    # Implementation
    pass

# Weekly summaries
def weekly_summary(self, week_start):
    # Implementation
    pass

# Send notifications
def notify_missed_habit(self):
    # Implementation
    pass
```

## Requirements

- **Python 3.7+**
- **Basic**: No external dependencies
- **Advanced**: matplotlib, pandas

## License

Free to use and modify for personal use.

## Notes

- Data is stored locally in JSON format
- No cloud sync by default
- Modify code as needed for your requirements
- Back up `health_data.json` regularly
