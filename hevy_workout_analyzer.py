#!/usr/bin/env python3
"""
Hevy Workout Analyzer
Connects to Hevy API to fetch workout data and provide recommendations
Enhanced with muscle group tracking for optimal muscle growth
"""

import requests
import json
from datetime import datetime, timedelta
from collections import defaultdict
import os

# API Configuration
API_KEY = os.environ.get("HEVY_API_KEY", "394e6674-32e8-4955-925e-19189d01d0e3")
BASE_URL = "https://api.hevyapp.com/v1"

# Create a session with no proxy
session = requests.Session()
session.trust_env = False  # Disable proxy

headers = {
    "api-key": API_KEY,
    "Content-Type": "application/json"
}

# =============================================================================
# MUSCLE GROUP MAPPING
# Maps exercise keywords to primary and secondary muscle groups
# =============================================================================

MUSCLE_GROUPS = {
    # Chest exercises
    'bench press': ['chest', 'triceps', 'shoulders'],
    'chest press': ['chest', 'triceps', 'shoulders'],
    'chest fly': ['chest'],
    'incline bench': ['chest', 'shoulders', 'triceps'],
    'incline press': ['chest', 'shoulders', 'triceps'],
    'decline bench': ['chest', 'triceps'],
    'push up': ['chest', 'triceps', 'shoulders'],
    'dip': ['chest', 'triceps'],
    'pec': ['chest'],

    # Back exercises
    'pull up': ['back', 'biceps'],
    'chin up': ['back', 'biceps'],
    'lat pulldown': ['back', 'biceps'],
    'row': ['back', 'biceps'],
    'seated row': ['back', 'biceps'],
    'barbell row': ['back', 'biceps'],
    'cable row': ['back', 'biceps'],
    'deadlift': ['back', 'legs', 'glutes'],
    'straight arm pulldown': ['back'],
    'face pull': ['back', 'shoulders'],
    'shrug': ['back', 'traps'],

    # Shoulder exercises
    'shoulder press': ['shoulders', 'triceps'],
    'overhead press': ['shoulders', 'triceps'],
    'military press': ['shoulders', 'triceps'],
    'lateral raise': ['shoulders'],
    'front raise': ['shoulders'],
    'rear delt': ['shoulders', 'back'],
    'upright row': ['shoulders', 'traps'],

    # Arm exercises - Biceps
    'bicep curl': ['biceps'],
    'hammer curl': ['biceps', 'forearms'],
    'preacher curl': ['biceps'],
    'concentration curl': ['biceps'],
    'cable curl': ['biceps'],

    # Arm exercises - Triceps
    'tricep': ['triceps'],
    'pushdown': ['triceps'],
    'skull crusher': ['triceps'],
    'overhead extension': ['triceps'],
    'kickback': ['triceps'],

    # Leg exercises - Quads
    'squat': ['quads', 'glutes'],
    'leg press': ['quads', 'glutes'],
    'leg extension': ['quads'],
    'lunge': ['quads', 'glutes'],
    'hack squat': ['quads', 'glutes'],
    'front squat': ['quads', 'glutes'],

    # Leg exercises - Hamstrings
    'leg curl': ['hamstrings'],
    'romanian deadlift': ['hamstrings', 'glutes', 'back'],
    'stiff leg': ['hamstrings', 'glutes'],
    'glute ham raise': ['hamstrings', 'glutes'],

    # Leg exercises - Glutes
    'hip thrust': ['glutes'],
    'glute bridge': ['glutes'],
    'kickback': ['glutes'],
    'hip abduction': ['glutes'],
    'hip adduction': ['adductors'],

    # Leg exercises - Calves
    'calf raise': ['calves'],
    'calf extension': ['calves'],
    'seated calf': ['calves'],
    'standing calf': ['calves'],

    # Core exercises
    'plank': ['core'],
    'crunch': ['core'],
    'sit up': ['core'],
    'leg raise': ['core'],
    'ab': ['core'],
    'cable crunch': ['core'],
    'russian twist': ['core'],
    'mountain climber': ['core'],

    # Cardio/Other
    'walking': ['cardio'],
    'running': ['cardio'],
    'cycling': ['cardio'],
    'swimming': ['cardio', 'full_body'],
    'rowing machine': ['cardio', 'back'],
    'elliptical': ['cardio'],
}

# Recovery time recommendations (in hours) for each muscle group
RECOVERY_HOURS = {
    'chest': 48,
    'back': 48,
    'shoulders': 48,
    'biceps': 48,
    'triceps': 48,
    'quads': 72,
    'hamstrings': 72,
    'glutes': 72,
    'calves': 48,
    'core': 24,
    'cardio': 24,
    'forearms': 48,
    'traps': 48,
    'adductors': 48,
    'full_body': 48,
}

# Target weekly frequency for hypertrophy (times per week)
TARGET_WEEKLY_FREQUENCY = {
    'chest': 2,
    'back': 2,
    'shoulders': 2,
    'biceps': 2,
    'triceps': 2,
    'quads': 2,
    'hamstrings': 2,
    'glutes': 2,
    'calves': 2,
    'core': 3,
    'cardio': 3,
    'forearms': 2,
    'traps': 2,
    'adductors': 1,
    'full_body': 2,
}


def get_muscle_groups_for_exercise(exercise_name):
    """Get the muscle groups targeted by an exercise"""
    exercise_lower = exercise_name.lower()

    # Check each keyword in our mapping
    for keyword, muscles in MUSCLE_GROUPS.items():
        if keyword in exercise_lower:
            return muscles

    # Return empty list if no match found
    return []


def get_routine_muscle_groups(routine):
    """Get all muscle groups targeted by a routine"""
    all_muscles = set()
    exercises = routine.get('exercises', [])

    for exercise in exercises:
        ex_title = exercise.get('title', '')
        muscles = get_muscle_groups_for_exercise(ex_title)
        all_muscles.update(muscles)

    return list(all_muscles)


def get_workouts(total_workouts=50):
    """Fetch recent workouts (paginated, max 10 per page)"""
    all_workouts = []
    page = 1
    page_size = 10  # API max is 10

    while len(all_workouts) < total_workouts:
        try:
            url = f"{BASE_URL}/workouts"
            params = {"page": page, "pageSize": page_size}
            response = session.get(url, headers=headers, params=params)

            # 404 means no more pages - return what we have
            if response.status_code == 404:
                break

            response.raise_for_status()
            data = response.json()

            workouts = data.get('workouts', [])
            if not workouts:
                break

            all_workouts.extend(workouts)
            page += 1

        except requests.exceptions.RequestException as e:
            print(f"Error fetching workouts: {e}")
            if 'response' in locals():
                print(f"Response status: {response.status_code}")
                print(f"Response text: {response.text[:200]}")
            return None

    if all_workouts:
        return {'workouts': all_workouts[:total_workouts]}
    return None


def get_routines():
    """Fetch all routines"""
    try:
        url = f"{BASE_URL}/routines"
        response = session.get(url, headers=headers)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching routines: {e}")
        print(f"Response status: {response.status_code if 'response' in locals() else 'N/A'}")
        if 'response' in locals():
            print(f"Response text: {response.text[:200]}")
        return None


def get_exercise_templates():
    """Fetch exercise templates"""
    try:
        url = f"{BASE_URL}/exercise_templates"
        response = session.get(url, headers=headers)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching exercise templates: {e}")
        return None


def analyze_workouts(workouts_data):
    """Analyze workout history to understand patterns and muscle group training"""
    if not workouts_data or 'workouts' not in workouts_data:
        return None

    workouts = workouts_data.get('workouts', [])

    # Track workout frequency by routine/muscle groups
    routine_frequency = defaultdict(int)
    muscle_group_history = defaultdict(list)  # muscle_group -> list of dates trained
    recent_workouts = []

    now = datetime.now()

    for workout in workouts:
        created_at = workout.get('created_at', '')
        title = workout.get('title', 'Untitled')
        exercises = workout.get('exercises', [])

        routine_frequency[title] += 1

        # Track when this workout was done
        try:
            workout_date = datetime.fromisoformat(created_at.replace('Z', '+00:00'))
            days_ago = (datetime.now(workout_date.tzinfo) - workout_date).days
            hours_ago = (datetime.now(workout_date.tzinfo) - workout_date).total_seconds() / 3600

            # Get muscle groups from each exercise
            workout_muscles = set()
            for exercise in exercises:
                ex_title = exercise.get('title', '')
                muscles = get_muscle_groups_for_exercise(ex_title)
                workout_muscles.update(muscles)

            # Track when each muscle group was trained
            for muscle in workout_muscles:
                muscle_group_history[muscle].append({
                    'date': workout_date,
                    'days_ago': days_ago,
                    'hours_ago': hours_ago,
                    'workout_title': title
                })

            recent_workouts.append({
                'title': title,
                'date': workout_date,
                'days_ago': days_ago,
                'hours_ago': hours_ago,
                'exercises': [ex.get('title', 'Unknown') for ex in exercises],
                'muscle_groups': list(workout_muscles)
            })
        except:
            pass

    # Sort by most recent
    recent_workouts.sort(key=lambda x: x['days_ago'])

    # Calculate muscle group recovery status
    muscle_recovery_status = {}
    for muscle, history in muscle_group_history.items():
        if history:
            # Sort by most recent
            history.sort(key=lambda x: x['hours_ago'])
            last_trained = history[0]
            hours_since = last_trained['hours_ago']
            recovery_needed = RECOVERY_HOURS.get(muscle, 48)
            recovery_percent = min(100, (hours_since / recovery_needed) * 100)

            muscle_recovery_status[muscle] = {
                'last_trained_hours_ago': hours_since,
                'last_trained_days_ago': last_trained['days_ago'],
                'recovery_needed_hours': recovery_needed,
                'recovery_percent': recovery_percent,
                'is_recovered': hours_since >= recovery_needed,
                'last_workout': last_trained['workout_title']
            }

    # Calculate weekly frequency (last 7 days)
    weekly_frequency = defaultdict(int)
    for muscle, history in muscle_group_history.items():
        for session in history:
            if session['days_ago'] <= 7:
                weekly_frequency[muscle] += 1

    return {
        'routine_frequency': dict(routine_frequency),
        'recent_workouts': recent_workouts[:10],
        'total_workouts': len(workouts),
        'muscle_group_history': dict(muscle_group_history),
        'muscle_recovery_status': muscle_recovery_status,
        'weekly_frequency': dict(weekly_frequency)
    }


def analyze_routines(routines_data):
    """Analyze available routines with muscle group information"""
    if not routines_data or 'routines' not in routines_data:
        return None

    routines = routines_data.get('routines', [])
    routine_info = []

    for routine in routines:
        title = routine.get('title', 'Untitled')
        exercises = routine.get('exercises', [])
        exercise_list = [ex.get('title', 'Unknown') for ex in exercises]

        # Get muscle groups for this routine
        muscle_groups = get_routine_muscle_groups(routine)

        routine_info.append({
            'title': title,
            'exercise_count': len(exercises),
            'exercises': exercise_list,
            'muscle_groups': muscle_groups
        })

    return routine_info


def get_recommendation(workout_analysis, routine_info):
    """Provide workout recommendations based on muscle recovery and hypertrophy principles"""
    if not workout_analysis or not routine_info:
        return None, None, None

    recovery_status = workout_analysis.get('muscle_recovery_status', {})
    weekly_freq = workout_analysis.get('weekly_frequency', {})
    recent = workout_analysis.get('recent_workouts', [])

    # Score each routine based on:
    # 1. How recovered are the muscle groups it targets?
    # 2. Are we hitting each muscle group 2x per week?
    # 3. Have we done this routine recently?

    routine_scores = []

    for routine in routine_info:
        title = routine['title']
        muscles = routine.get('muscle_groups', [])

        if not muscles:
            continue  # Skip routines with no identified muscles (like "Walk")

        score = 0
        reasons = []

        # Factor 1: Recovery status (higher score if muscles are recovered)
        recovered_muscles = 0
        total_recovery_percent = 0
        for muscle in muscles:
            if muscle in recovery_status:
                status = recovery_status[muscle]
                total_recovery_percent += status['recovery_percent']
                if status['is_recovered']:
                    recovered_muscles += 1
            else:
                # Never trained - give full recovery score
                total_recovery_percent += 100
                recovered_muscles += 1

        if muscles:
            avg_recovery = total_recovery_percent / len(muscles)
            recovery_score = avg_recovery * 0.5  # Weight: 50%
            score += recovery_score

            if avg_recovery >= 100:
                reasons.append("Muscles fully recovered")
            elif avg_recovery >= 75:
                reasons.append(f"Muscles {avg_recovery:.0f}% recovered")
            else:
                reasons.append(f"Warning: Only {avg_recovery:.0f}% recovered")

        # Factor 2: Weekly frequency - prioritize muscles under-trained this week
        under_trained_muscles = []
        for muscle in muscles:
            current_freq = weekly_freq.get(muscle, 0)
            target_freq = TARGET_WEEKLY_FREQUENCY.get(muscle, 2)
            if current_freq < target_freq:
                under_trained_muscles.append(muscle)

        if under_trained_muscles:
            freq_score = (len(under_trained_muscles) / len(muscles)) * 30  # Weight: 30%
            score += freq_score
            reasons.append(f"Need more: {', '.join(under_trained_muscles[:3])}")

        # Factor 3: Routine variety - boost if not done recently
        last_done_days = 999
        for workout in recent:
            if workout['title'] == title:
                last_done_days = workout['days_ago']
                break

        if last_done_days >= 7:
            score += 20  # Weight: 20%
            if last_done_days == 999:
                reasons.append("Never done before")
            else:
                reasons.append(f"Last done {last_done_days} days ago")
        elif last_done_days >= 3:
            score += 10
            reasons.append(f"Last done {last_done_days} days ago")

        routine_scores.append({
            'title': title,
            'score': score,
            'muscles': muscles,
            'reasons': reasons,
            'last_done_days': last_done_days
        })

    # Sort by score (highest first)
    routine_scores.sort(key=lambda x: x['score'], reverse=True)

    return routine_scores, recovery_status, weekly_freq


def main():
    print("=" * 60)
    print("HEVY WORKOUT ANALYZER - MUSCLE GROWTH EDITION")
    print("=" * 60)
    print()

    # Fetch data
    print("Fetching your workout data...")
    workouts_data = get_workouts(total_workouts=50)
    routines_data = get_routines()

    if not workouts_data:
        print("Failed to fetch workouts")
        return

    if not routines_data:
        print("Failed to fetch routines")
        return

    print("Data fetched successfully")
    print()

    # Analyze data
    workout_analysis = analyze_workouts(workouts_data)
    routine_info = analyze_routines(routines_data)

    # Display recent workouts with muscle groups
    print("=" * 60)
    print("RECENT WORKOUT HISTORY")
    print("=" * 60)
    if workout_analysis and workout_analysis['recent_workouts']:
        for i, workout in enumerate(workout_analysis['recent_workouts'][:6], 1):
            print(f"\n{i}. {workout['title']}")
            print(f"   Date: {workout['date'].strftime('%Y-%m-%d %H:%M')} ({workout['days_ago']} days ago)")
            muscles = workout.get('muscle_groups', [])
            if muscles:
                print(f"   Muscles: {', '.join(sorted(muscles))}")
            print(f"   Exercises: {', '.join(workout['exercises'][:4])}")
            if len(workout['exercises']) > 4:
                print(f"              ... and {len(workout['exercises']) - 4} more")

    # Display muscle recovery status
    print()
    print("=" * 60)
    print("MUSCLE RECOVERY STATUS")
    print("=" * 60)
    recovery_status = workout_analysis.get('muscle_recovery_status', {})

    # Sort by recovery percent (least recovered first)
    sorted_recovery = sorted(recovery_status.items(), key=lambda x: x[1]['recovery_percent'])

    print("\n{:<12} {:>10} {:>12} {:>10}".format("Muscle", "Last Hit", "Recovery", "Status"))
    print("-" * 48)

    for muscle, status in sorted_recovery:
        days_ago = status['last_trained_days_ago']
        recovery_pct = status['recovery_percent']

        if recovery_pct >= 100:
            status_icon = "READY"
        elif recovery_pct >= 75:
            status_icon = "Almost"
        else:
            status_icon = "Resting"

        print(f"{muscle:<12} {days_ago:>7}d ago {recovery_pct:>10.0f}% {status_icon:>10}")

    # Display weekly frequency
    print()
    print("=" * 60)
    print("WEEKLY FREQUENCY (Last 7 Days) - Target: 2x per muscle")
    print("=" * 60)
    weekly_freq = workout_analysis.get('weekly_frequency', {})

    # Get all muscles we care about
    key_muscles = ['chest', 'back', 'shoulders', 'biceps', 'triceps', 'quads', 'hamstrings', 'glutes', 'calves', 'core']

    print("\n{:<12} {:>8} {:>8} {:>12}".format("Muscle", "Current", "Target", "Status"))
    print("-" * 44)

    for muscle in key_muscles:
        current = weekly_freq.get(muscle, 0)
        target = TARGET_WEEKLY_FREQUENCY.get(muscle, 2)

        if current >= target:
            status = "On track"
        elif current > 0:
            status = f"Need {target - current} more"
        else:
            status = "Not trained"

        print(f"{muscle:<12} {current:>8}x {target:>7}x {status:>12}")

    # Display routines with muscle groups
    print()
    print("=" * 60)
    print("YOUR ROUTINES & TARGET MUSCLES")
    print("=" * 60)
    if routine_info:
        for i, routine in enumerate(routine_info[:8], 1):
            muscles = routine.get('muscle_groups', [])
            muscles_str = ', '.join(sorted(muscles)) if muscles else 'N/A'
            print(f"\n{i}. {routine['title']}")
            print(f"   Muscles: {muscles_str}")

    # Get recommendations
    print()
    print("=" * 60)
    print("SMART RECOMMENDATIONS FOR MUSCLE GROWTH")
    print("=" * 60)
    print("\nScoring based on: recovery status, weekly frequency, variety")
    print()

    routine_scores, _, _ = get_recommendation(workout_analysis, routine_info)

    if routine_scores:
        print("TOP ROUTINES FOR TODAY:")
        print()

        for i, routine in enumerate(routine_scores[:3], 1):
            print(f"{i}. {routine['title']} (Score: {routine['score']:.0f})")
            print(f"   Targets: {', '.join(sorted(routine['muscles']))}")
            for reason in routine['reasons']:
                print(f"   - {reason}")
            print()

        print("-" * 60)
        print(f"RECOMMENDATION: Do '{routine_scores[0]['title']}' today")
        if len(routine_scores) > 1:
            print(f"                Tomorrow: '{routine_scores[1]['title']}'")
        print()
        print("This maximizes muscle growth by ensuring:")
        print("  - Muscles are recovered before training again (48-72h)")
        print("  - Each muscle group is hit 2x per week")
        print("  - You maintain variety in your routine")

    print()
    print("=" * 60)


if __name__ == "__main__":
    main()
