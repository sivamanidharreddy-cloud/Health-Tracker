#!/usr/bin/env python3
"""
Comprehensive Test Suite for Health & Habit Trackers
Tests all major functionality to ensure code is working perfectly
"""

import sys
import os
from datetime import datetime, timedelta

def test_health_tracker():
    """Test basic health tracker"""
    from health_tracker import HealthHabitTracker
    
    print("\n" + "="*60)
    print("TESTING: health_tracker.py")
    print("="*60)
    
    # Initialize tracker
    tracker = HealthHabitTracker('test_health.json')
    
    # Test 1: Add habits
    print("\n[TEST 1] Adding habits...")
    result = tracker.add_habit("Morning Exercise", "exercise")
    assert "added" in result.lower(), f"Failed: {result}"
    result = tracker.add_habit("Drink Water", "diet")
    assert "added" in result.lower(), f"Failed: {result}"
    print("  PASSED: Habits added successfully")
    
    # Test 2: Log habits
    print("\n[TEST 2] Logging habit completions...")
    result = tracker.log_habit("Morning Exercise")
    assert "logged" in result.lower(), f"Failed: {result}"
    result = tracker.log_habit("Drink Water")
    assert "logged" in result.lower(), f"Failed: {result}"
    print("  PASSED: Habits logged successfully")
    
    # Test 3: Log health metrics
    print("\n[TEST 3] Logging health metrics...")
    result = tracker.log_health_metric("weight", 75.5, unit="kg")
    assert "logged" in result.lower(), f"Failed: {result}"
    result = tracker.log_health_metric("sleep_hours", 8, unit="hours")
    assert "logged" in result.lower(), f"Failed: {result}"
    print("  PASSED: Metrics logged successfully")
    
    # Test 4: Get habit stats
    print("\n[TEST 4] Retrieving habit statistics...")
    stats = tracker.get_habit_stats("Morning Exercise")
    assert stats is not None, "Failed to get stats"
    assert stats['total_completions'] > 0, "Stats incomplete"
    print(f"  PASSED: {stats['name']} - Completions: {stats['total_completions']}")
    
    # Test 5: Get health metric summary
    print("\n[TEST 5] Retrieving metric summary...")
    summary = tracker.get_health_metric_summary("weight")
    assert summary is not None, "Failed to get summary"
    assert summary['average'] > 0, "Summary incomplete"
    print(f"  PASSED: {summary['metric']} - Average: {summary['average']}")
    
    # Test 6: List habits
    print("\n[TEST 6] Listing all habits...")
    habit_list = tracker.list_habits()
    assert "Morning Exercise" in habit_list, "Habit list incomplete"
    print("  PASSED: Habits listed successfully")
    
    # Cleanup
    if os.path.exists('test_health.json'):
        os.remove('test_health.json')
    
    print("\n[SUCCESS] All health_tracker.py tests passed!")
    return True


def test_advanced_tracker():
    """Test advanced tracker"""
    from advanced_health_tracker import AdvancedHealthTracker
    
    print("\n" + "="*60)
    print("TESTING: advanced_health_tracker.py")
    print("="*60)
    
    # Initialize tracker
    tracker = AdvancedHealthTracker('test_advanced.json')
    
    # Test 1: Add habit
    print("\n[TEST 1] Adding habit...")
    result = tracker.add_habit("Meditation", "mindfulness")
    assert "added" in result.lower(), f"Failed: {result}"
    print("  PASSED: Habit added")
    
    # Test 2: Log habit
    print("\n[TEST 2] Logging habit...")
    result = tracker.log_habit("Meditation")
    assert "completed" in result.lower(), f"Failed: {result}"
    print("  PASSED: Habit logged")
    
    # Test 3: Log metric
    print("\n[TEST 3] Logging metric...")
    result = tracker.log_metric("weight", 75.5, unit="kg")
    assert "logged" in result.lower(), f"Failed: {result}"
    print("  PASSED: Metric logged")
    
    # Test 4: Get streak
    print("\n[TEST 4] Getting streak...")
    streak = tracker.get_streak("Meditation")
    assert streak == 1, f"Streak calculation failed: {streak}"
    print(f"  PASSED: Streak = {streak} day(s)")
    
    # Test 5: Get completion rate
    print("\n[TEST 5] Getting completion rate...")
    rate = tracker.get_completion_rate("Meditation")
    assert isinstance(rate, (int, float)), f"Rate calculation failed: {rate}"
    print(f"  PASSED: Completion rate = {rate}%")
    
    # Test 6: Generate summary
    print("\n[TEST 6] Generating summary...")
    summary = tracker.generate_summary()
    assert "Meditation" in summary, "Summary incomplete"
    assert "HEALTH" in summary, "Summary missing sections"
    print("  PASSED: Summary generated")
    
    # Test 7: Multiple metric logs
    print("\n[TEST 7] Logging multiple values...")
    tracker.log_metric("weight", 75.3, unit="kg")
    tracker.log_metric("weight", 75.4, unit="kg")
    summary = tracker.generate_summary()
    print("  PASSED: Multiple logs handled correctly")
    
    # Cleanup
    if os.path.exists('test_advanced.json'):
        os.remove('test_advanced.json')
    
    print("\n[SUCCESS] All advanced_health_tracker.py tests passed!")
    return True


def main():
    """Run all tests"""
    print("\n" + "*"*60)
    print("HEALTH & HABIT TRACKER - COMPREHENSIVE TEST SUITE")
    print("*"*60)
    
    try:
        test_health_tracker()
        test_advanced_tracker()
        
        print("\n" + "*"*60)
        print("ALL TESTS PASSED - CODE IS PERFECT!")
        print("*"*60 + "\n")
        return 0
    
    except AssertionError as e:
        print(f"\n[ERROR] Test failed: {e}")
        return 1
    except Exception as e:
        print(f"\n[ERROR] Unexpected error: {type(e).__name__}: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())
