#!/usr/bin/env python3
"""
Hevy Workout Analyzer - Demo Version
Uses mock data to demonstrate functionality
"""

from datetime import datetime, timedelta
from collections import defaultdict


def get_mock_workouts():
    """Generate mock workout data for demonstration"""
    base_date = datetime.now()

    workouts = {
        "workouts": [
            {
                "created_at": (base_date - timedelta(days=1)).isoformat(),
                "title": "Push Day A",
                "exercises": [
                    {"title": "Bench Press"},
                    {"title": "Incline Dumbbell Press"},
                    {"title": "Shoulder Press"},
                    {"title": "Lateral Raises"},
                    {"title": "Tricep Dips"},
                    {"title": "Overhead Tricep Extension"}
                ]
            },
            {
                "created_at": (base_date - timedelta(days=3)).isoformat(),
                "title": "Pull Day B",
                "exercises": [
                    {"title": "Pull-ups"},
                    {"title": "Barbell Rows"},
                    {"title": "Face Pulls"},
                    {"title": "Bicep Curls"},
                    {"title": "Hammer Curls"}
                ]
            },
            {
                "created_at": (base_date - timedelta(days=5)).isoformat(),
                "title": "Push Day A",
                "exercises": [
                    {"title": "Bench Press"},
                    {"title": "Incline Dumbbell Press"},
                    {"title": "Shoulder Press"},
                    {"title": "Lateral Raises"},
                    {"title": "Tricep Dips"}
                ]
            },
            {
                "created_at": (base_date - timedelta(days=7)).isoformat(),
                "title": "Pull Day B",
                "exercises": [
                    {"title": "Deadlift"},
                    {"title": "Pull-ups"},
                    {"title": "Cable Rows"},
                    {"title": "Bicep Curls"}
                ]
            },
            {
                "created_at": (base_date - timedelta(days=12)).isoformat(),
                "title": "Leg Day",
                "exercises": [
                    {"title": "Squats"},
                    {"title": "Leg Press"},
                    {"title": "Romanian Deadlifts"},
                    {"title": "Leg Curls"},
                    {"title": "Calf Raises"}
                ]
            },
            {
                "created_at": (base_date - timedelta(days=14)).isoformat(),
                "title": "Push Day A",
                "exercises": [
                    {"title": "Bench Press"},
                    {"title": "Incline Dumbbell Press"},
                    {"title": "Shoulder Press"}
                ]
            }
        ]
    }
    return workouts


def get_mock_routines():
    """Generate mock routine data for demonstration"""
    routines = {
        "routines": [
            {
                "title": "Push Day A",
                "exercises": [
                    {"title": "Bench Press"},
                    {"title": "Incline Dumbbell Press"},
                    {"title": "Shoulder Press"},
                    {"title": "Lateral Raises"},
                    {"title": "Tricep Dips"},
                    {"title": "Overhead Tricep Extension"}
                ]
            },
            {
                "title": "Pull Day B",
                "exercises": [
                    {"title": "Deadlift"},
                    {"title": "Pull-ups"},
                    {"title": "Barbell Rows"},
                    {"title": "Face Pulls"},
                    {"title": "Bicep Curls"},
                    {"title": "Hammer Curls"},
                    {"title": "Shrugs"}
                ]
            },
            {
                "title": "Leg Day",
                "exercises": [
                    {"title": "Squats"},
                    {"title": "Leg Press"},
                    {"title": "Romanian Deadlifts"},
                    {"title": "Leg Curls"},
                    {"title": "Leg Extensions"},
                    {"title": "Calf Raises"},
                    {"title": "Hip Thrusts"},
                    {"title": "Walking Lunges"}
                ]
            },
            {
                "title": "Upper Body Circuit",
                "exercises": [
                    {"title": "Push-ups"},
                    {"title": "Pull-ups"},
                    {"title": "Dips"},
                    {"title": "Rows"},
                    {"title": "Shoulder Press"},
                    {"title": "Curls"}
                ]
            },
            {
                "title": "Full Body Power",
                "exercises": [
                    {"title": "Deadlift"},
                    {"title": "Squats"},
                    {"title": "Bench Press"},
                    {"title": "Overhead Press"},
                    {"title": "Barbell Rows"}
                ]
            }
        ]
    }
    return routines


def analyze_workouts(workouts_data):
    """Analyze workout history to understand patterns"""
    if not workouts_data or 'workouts' not in workouts_data:
        return None

    workouts = workouts_data.get('workouts', [])

    # Track workout frequency by routine/muscle groups
    routine_frequency = defaultdict(int)
    recent_workouts = []

    for workout in workouts:
        created_at = workout.get('created_at', '')
        title = workout.get('title', 'Untitled')
        exercises = workout.get('exercises', [])

        routine_frequency[title] += 1

        # Track when this workout was done
        try:
            workout_date = datetime.fromisoformat(created_at.replace('Z', '+00:00'))
            days_ago = (datetime.now(workout_date.tzinfo) - workout_date).days
            recent_workouts.append({
                'title': title,
                'date': workout_date,
                'days_ago': days_ago,
                'exercises': [ex.get('title', 'Unknown') for ex in exercises]
            })
        except:
            pass

    # Sort by most recent
    recent_workouts.sort(key=lambda x: x['days_ago'])

    return {
        'routine_frequency': dict(routine_frequency),
        'recent_workouts': recent_workouts,
        'total_workouts': len(workouts)
    }


def analyze_routines(routines_data):
    """Analyze available routines"""
    if not routines_data or 'routines' not in routines_data:
        return None

    routines = routines_data.get('routines', [])
    routine_info = []

    for routine in routines:
        title = routine.get('title', 'Untitled')
        exercises = routine.get('exercises', [])
        exercise_list = [ex.get('title', 'Unknown') for ex in exercises]

        routine_info.append({
            'title': title,
            'exercise_count': len(exercises),
            'exercises': exercise_list
        })

    return routine_info


def get_recommendation(workout_analysis, routine_info):
    """Provide workout recommendations based on history and routines"""
    if not workout_analysis or not routine_info:
        return "Unable to provide recommendations - missing data"

    recent = workout_analysis.get('recent_workouts', [])

    # Find routines that haven't been done recently
    routine_titles = [r['title'] for r in routine_info]

    # Calculate which routines are least recently done
    routine_last_done = {}
    for routine_title in routine_titles:
        for workout in recent:
            if workout['title'] == routine_title:
                routine_last_done[routine_title] = workout['days_ago']
                break
        if routine_title not in routine_last_done:
            routine_last_done[routine_title] = 999  # Never done or very old

    # Sort routines by last done (oldest first)
    sorted_routines = sorted(routine_last_done.items(), key=lambda x: x[1], reverse=True)

    return sorted_routines, recent


def main():
    print("=" * 60)
    print("HEVY WORKOUT ANALYZER - DEMO MODE")
    print("=" * 60)
    print("Using mock data to demonstrate functionality")
    print()

    # Get mock data
    workouts_data = get_mock_workouts()
    routines_data = get_mock_routines()

    print("✓ Mock data loaded successfully")
    print()

    # Analyze data
    workout_analysis = analyze_workouts(workouts_data)
    routine_info = analyze_routines(routines_data)

    # Display recent workouts
    print("=" * 60)
    print("RECENT WORKOUT HISTORY")
    print("=" * 60)
    if workout_analysis and workout_analysis['recent_workouts']:
        for i, workout in enumerate(workout_analysis['recent_workouts'][:10], 1):
            print(f"\n{i}. {workout['title']}")
            print(f"   Date: {workout['date'].strftime('%Y-%m-%d %H:%M')}")
            print(f"   Days ago: {workout['days_ago']}")
            print(f"   Exercises: {', '.join(workout['exercises'][:5])}")
            if len(workout['exercises']) > 5:
                print(f"              ... and {len(workout['exercises']) - 5} more")

    print()
    print("=" * 60)
    print("YOUR AVAILABLE ROUTINES")
    print("=" * 60)
    if routine_info:
        for i, routine in enumerate(routine_info, 1):
            print(f"\n{i}. {routine['title']}")
            print(f"   Exercises ({routine['exercise_count']}): {', '.join(routine['exercises'][:5])}")
            if len(routine['exercises']) > 5:
                print(f"                        ... and {len(routine['exercises']) - 5} more")

    # Get recommendations
    print()
    print("=" * 60)
    print("RECOMMENDATIONS FOR TODAY & TOMORROW")
    print("=" * 60)
    print("Note: You have Pilates on Monday and won't go to the gym")
    print()

    sorted_routines, recent = get_recommendation(workout_analysis, routine_info)

    if sorted_routines:
        print("Based on your workout history, here are the routines you haven't")
        print("done recently (or at all), ranked by priority:")
        print()

        for i, (routine_name, days_ago) in enumerate(sorted_routines[:5], 1):
            if days_ago == 999:
                status = "Never done (or very old)"
            else:
                status = f"Last done {days_ago} days ago"
            print(f"{i}. {routine_name}")
            print(f"   Status: {status}")
            print()

        print("RECOMMENDATION:")
        print(f"• TODAY: Consider doing '{sorted_routines[0][0]}'")
        if len(sorted_routines) > 1:
            print(f"• TOMORROW: Consider doing '{sorted_routines[1][0]}'")
        print()
        print("These recommendations prioritize variety and muscle recovery")
        print("by focusing on routines you haven't done recently.")

    print()
    print("=" * 60)
    print()
    print("This was a DEMO using mock data.")
    print("Run 'python3 hevy_workout_analyzer.py' with your API key")
    print("to analyze your actual workout data!")
    print()


if __name__ == "__main__":
    main()
