#!/usr/bin/env python3
"""
Hevy Workout Analyzer - Web App
A mobile-friendly web app to analyze your Hevy workouts
"""

from flask import Flask, render_template_string
import requests
from datetime import datetime
from collections import defaultdict
import os

app = Flask(__name__)

# API Configuration
API_KEY = os.environ.get("HEVY_API_KEY", "394e6674-32e8-4955-925e-19189d01d0e3")
BASE_URL = "https://api.hevyapp.com/v1"

# Create a session with no proxy
session = requests.Session()
session.trust_env = False

headers = {
    "api-key": API_KEY,
    "Content-Type": "application/json"
}

# Muscle group mapping
MUSCLE_GROUPS = {
    'bench press': ['chest', 'triceps', 'shoulders'],
    'chest press': ['chest', 'triceps', 'shoulders'],
    'chest fly': ['chest'],
    'incline bench': ['chest', 'shoulders', 'triceps'],
    'incline press': ['chest', 'shoulders', 'triceps'],
    'decline bench': ['chest', 'triceps'],
    'push up': ['chest', 'triceps', 'shoulders'],
    'dip': ['chest', 'triceps'],
    'pec': ['chest'],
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
    'shoulder press': ['shoulders', 'triceps'],
    'overhead press': ['shoulders', 'triceps'],
    'military press': ['shoulders', 'triceps'],
    'lateral raise': ['shoulders'],
    'front raise': ['shoulders'],
    'rear delt': ['shoulders', 'back'],
    'upright row': ['shoulders', 'traps'],
    'bicep curl': ['biceps'],
    'hammer curl': ['biceps', 'forearms'],
    'preacher curl': ['biceps'],
    'concentration curl': ['biceps'],
    'cable curl': ['biceps'],
    'tricep': ['triceps'],
    'pushdown': ['triceps'],
    'skull crusher': ['triceps'],
    'overhead extension': ['triceps'],
    'kickback': ['triceps'],
    'squat': ['quads', 'glutes'],
    'leg press': ['quads', 'glutes'],
    'leg extension': ['quads'],
    'lunge': ['quads', 'glutes'],
    'hack squat': ['quads', 'glutes'],
    'front squat': ['quads', 'glutes'],
    'leg curl': ['hamstrings'],
    'romanian deadlift': ['hamstrings', 'glutes', 'back'],
    'stiff leg': ['hamstrings', 'glutes'],
    'glute ham raise': ['hamstrings', 'glutes'],
    'hip thrust': ['glutes'],
    'glute bridge': ['glutes'],
    'hip abduction': ['glutes'],
    'hip adduction': ['adductors'],
    'calf raise': ['calves'],
    'calf extension': ['calves'],
    'seated calf': ['calves'],
    'standing calf': ['calves'],
    'plank': ['core'],
    'crunch': ['core'],
    'sit up': ['core'],
    'leg raise': ['core'],
    'ab': ['core'],
    'cable crunch': ['core'],
    'russian twist': ['core'],
    'mountain climber': ['core'],
    'walking': ['cardio'],
    'running': ['cardio'],
    'cycling': ['cardio'],
    'swimming': ['cardio', 'full_body'],
    'rowing machine': ['cardio', 'back'],
    'elliptical': ['cardio'],
}

RECOVERY_HOURS = {
    'chest': 48, 'back': 48, 'shoulders': 48, 'biceps': 48, 'triceps': 48,
    'quads': 72, 'hamstrings': 72, 'glutes': 72, 'calves': 48, 'core': 24,
    'cardio': 24, 'forearms': 48, 'traps': 48, 'adductors': 48, 'full_body': 48,
}

TARGET_WEEKLY_FREQUENCY = {
    'chest': 2, 'back': 2, 'shoulders': 2, 'biceps': 2, 'triceps': 2,
    'quads': 2, 'hamstrings': 2, 'glutes': 2, 'calves': 2, 'core': 3,
    'cardio': 3, 'forearms': 2, 'traps': 2, 'adductors': 1, 'full_body': 2,
}


def get_muscle_groups_for_exercise(exercise_name):
    exercise_lower = exercise_name.lower()
    for keyword, muscles in MUSCLE_GROUPS.items():
        if keyword in exercise_lower:
            return muscles
    return []


def get_workouts(total_workouts=50):
    all_workouts = []
    page = 1
    page_size = 10

    while len(all_workouts) < total_workouts:
        try:
            url = f"{BASE_URL}/workouts"
            params = {"page": page, "pageSize": page_size}
            response = session.get(url, headers=headers, params=params)
            if response.status_code == 404:
                break
            response.raise_for_status()
            data = response.json()
            workouts = data.get('workouts', [])
            if not workouts:
                break
            all_workouts.extend(workouts)
            page += 1
        except:
            return None

    if all_workouts:
        return {'workouts': all_workouts[:total_workouts]}
    return None


def get_routines():
    try:
        url = f"{BASE_URL}/routines"
        response = session.get(url, headers=headers)
        response.raise_for_status()
        return response.json()
    except:
        return None


def analyze_workouts(workouts_data):
    if not workouts_data or 'workouts' not in workouts_data:
        return None

    workouts = workouts_data.get('workouts', [])
    routine_frequency = defaultdict(int)
    muscle_group_history = defaultdict(list)
    recent_workouts = []

    for workout in workouts:
        created_at = workout.get('created_at', '')
        title = workout.get('title', 'Untitled')
        exercises = workout.get('exercises', [])
        routine_frequency[title] += 1

        try:
            workout_date = datetime.fromisoformat(created_at.replace('Z', '+00:00'))
            days_ago = (datetime.now(workout_date.tzinfo) - workout_date).days
            hours_ago = (datetime.now(workout_date.tzinfo) - workout_date).total_seconds() / 3600

            workout_muscles = set()
            for exercise in exercises:
                ex_title = exercise.get('title', '')
                muscles = get_muscle_groups_for_exercise(ex_title)
                workout_muscles.update(muscles)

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

    recent_workouts.sort(key=lambda x: x['days_ago'])

    muscle_recovery_status = {}
    for muscle, history in muscle_group_history.items():
        if history:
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

    weekly_frequency = defaultdict(int)
    for muscle, history in muscle_group_history.items():
        for sess in history:
            if sess['days_ago'] <= 7:
                weekly_frequency[muscle] += 1

    return {
        'routine_frequency': dict(routine_frequency),
        'recent_workouts': recent_workouts[:10],
        'total_workouts': len(workouts),
        'muscle_recovery_status': muscle_recovery_status,
        'weekly_frequency': dict(weekly_frequency)
    }


def analyze_routines(routines_data):
    if not routines_data or 'routines' not in routines_data:
        return None

    routines = routines_data.get('routines', [])
    routine_info = []

    for routine in routines:
        title = routine.get('title', 'Untitled')
        exercises = routine.get('exercises', [])

        all_muscles = set()
        for exercise in exercises:
            ex_title = exercise.get('title', '')
            muscles = get_muscle_groups_for_exercise(ex_title)
            all_muscles.update(muscles)

        routine_info.append({
            'title': title,
            'exercise_count': len(exercises),
            'exercises': [ex.get('title', 'Unknown') for ex in exercises],
            'muscle_groups': list(all_muscles)
        })

    return routine_info


def get_recommendation(workout_analysis, routine_info):
    if not workout_analysis or not routine_info:
        return None

    recovery_status = workout_analysis.get('muscle_recovery_status', {})
    weekly_freq = workout_analysis.get('weekly_frequency', {})
    recent = workout_analysis.get('recent_workouts', [])

    routine_scores = []

    for routine in routine_info:
        title = routine['title']
        muscles = routine.get('muscle_groups', [])

        if not muscles:
            continue

        score = 0
        reasons = []

        recovered_muscles = 0
        total_recovery_percent = 0
        for muscle in muscles:
            if muscle in recovery_status:
                status = recovery_status[muscle]
                total_recovery_percent += status['recovery_percent']
                if status['is_recovered']:
                    recovered_muscles += 1
            else:
                total_recovery_percent += 100
                recovered_muscles += 1

        if muscles:
            avg_recovery = total_recovery_percent / len(muscles)
            score += avg_recovery * 0.5

            if avg_recovery >= 100:
                reasons.append("Muscles fully recovered")
            elif avg_recovery >= 75:
                reasons.append(f"Muscles {avg_recovery:.0f}% recovered")
            else:
                reasons.append(f"Only {avg_recovery:.0f}% recovered")

        under_trained_muscles = []
        for muscle in muscles:
            current_freq = weekly_freq.get(muscle, 0)
            target_freq = TARGET_WEEKLY_FREQUENCY.get(muscle, 2)
            if current_freq < target_freq:
                under_trained_muscles.append(muscle)

        if under_trained_muscles:
            freq_score = (len(under_trained_muscles) / len(muscles)) * 30
            score += freq_score
            reasons.append(f"Need more: {', '.join(under_trained_muscles[:3])}")

        last_done_days = 999
        for workout in recent:
            if workout['title'] == title:
                last_done_days = workout['days_ago']
                break

        if last_done_days >= 7:
            score += 20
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

    routine_scores.sort(key=lambda x: x['score'], reverse=True)
    return routine_scores


HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Hevy Workout Analyzer</title>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
            color: #fff;
            min-height: 100vh;
            padding: 16px;
        }
        h1 {
            text-align: center;
            font-size: 24px;
            margin-bottom: 20px;
            color: #00d4ff;
        }
        h2 {
            font-size: 18px;
            margin: 20px 0 12px 0;
            color: #00d4ff;
            border-bottom: 1px solid #00d4ff33;
            padding-bottom: 8px;
        }
        .card {
            background: rgba(255,255,255,0.05);
            border-radius: 12px;
            padding: 16px;
            margin-bottom: 12px;
            border: 1px solid rgba(255,255,255,0.1);
        }
        .recommendation {
            background: linear-gradient(135deg, #00d4ff22, #00ff8822);
            border: 2px solid #00d4ff;
        }
        .recommendation h3 {
            font-size: 20px;
            margin-bottom: 8px;
        }
        .score {
            display: inline-block;
            background: #00d4ff;
            color: #1a1a2e;
            padding: 4px 10px;
            border-radius: 20px;
            font-weight: bold;
            font-size: 14px;
        }
        .muscles {
            display: flex;
            flex-wrap: wrap;
            gap: 6px;
            margin: 10px 0;
        }
        .muscle-tag {
            background: rgba(255,255,255,0.1);
            padding: 4px 10px;
            border-radius: 15px;
            font-size: 12px;
        }
        .muscle-tag.ready { background: #00ff8844; color: #00ff88; }
        .muscle-tag.almost { background: #ffaa0044; color: #ffaa00; }
        .muscle-tag.resting { background: #ff444444; color: #ff4444; }
        .reason {
            font-size: 14px;
            color: #aaa;
            margin: 4px 0;
        }
        .recent-workout {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 10px 0;
            border-bottom: 1px solid rgba(255,255,255,0.1);
        }
        .recent-workout:last-child { border-bottom: none; }
        .workout-title { font-weight: 600; }
        .workout-date { color: #888; font-size: 14px; }
        .recovery-bar {
            height: 8px;
            background: rgba(255,255,255,0.1);
            border-radius: 4px;
            overflow: hidden;
            margin-top: 6px;
        }
        .recovery-fill {
            height: 100%;
            border-radius: 4px;
            transition: width 0.3s;
        }
        .recovery-fill.ready { background: #00ff88; }
        .recovery-fill.almost { background: #ffaa00; }
        .recovery-fill.resting { background: #ff4444; }
        .refresh-btn {
            display: block;
            width: 100%;
            padding: 16px;
            background: #00d4ff;
            color: #1a1a2e;
            border: none;
            border-radius: 12px;
            font-size: 16px;
            font-weight: bold;
            cursor: pointer;
            margin-top: 20px;
        }
        .error {
            text-align: center;
            padding: 40px;
            color: #ff4444;
        }
        .loading {
            text-align: center;
            padding: 60px 20px;
        }
    </style>
</head>
<body>
    <h1>Hevy Workout Analyzer</h1>

    {% if error %}
    <div class="error">
        <p>Failed to fetch data from Hevy API</p>
        <p>Check your API key</p>
    </div>
    {% else %}

    {% if recommendations %}
    <h2>Today's Recommendation</h2>
    <div class="card recommendation">
        <h3>{{ recommendations[0].title }}</h3>
        <span class="score">Score: {{ recommendations[0].score|int }}</span>
        <div class="muscles">
            {% for muscle in recommendations[0].muscles|sort %}
            <span class="muscle-tag">{{ muscle }}</span>
            {% endfor %}
        </div>
        {% for reason in recommendations[0].reasons %}
        <p class="reason">{{ reason }}</p>
        {% endfor %}
    </div>

    {% if recommendations|length > 1 %}
    <p style="color: #888; margin: 10px 0;">Tomorrow: <strong>{{ recommendations[1].title }}</strong></p>
    {% endif %}
    {% endif %}

    <h2>Muscle Recovery</h2>
    {% for muscle, status in recovery_status|dictsort %}
    <div class="card" style="padding: 12px 16px;">
        <div style="display: flex; justify-content: space-between; align-items: center;">
            <span>{{ muscle|capitalize }}</span>
            <span class="muscle-tag {% if status.recovery_percent >= 100 %}ready{% elif status.recovery_percent >= 75 %}almost{% else %}resting{% endif %}">
                {% if status.recovery_percent >= 100 %}Ready{% elif status.recovery_percent >= 75 %}Almost{% else %}Resting{% endif %}
            </span>
        </div>
        <div class="recovery-bar">
            <div class="recovery-fill {% if status.recovery_percent >= 100 %}ready{% elif status.recovery_percent >= 75 %}almost{% else %}resting{% endif %}"
                 style="width: {{ [status.recovery_percent, 100]|min }}%"></div>
        </div>
        <p style="font-size: 12px; color: #666; margin-top: 6px;">
            Last: {{ status.last_trained_days_ago }}d ago
        </p>
    </div>
    {% endfor %}

    <h2>Recent Workouts</h2>
    <div class="card">
        {% for workout in recent_workouts[:5] %}
        <div class="recent-workout">
            <div>
                <div class="workout-title">{{ workout.title }}</div>
                <div class="workout-date">{{ workout.date.strftime('%b %d') }}</div>
            </div>
            <div style="text-align: right;">
                <div style="font-size: 14px; color: #00d4ff;">{{ workout.days_ago }}d ago</div>
            </div>
        </div>
        {% endfor %}
    </div>

    {% endif %}

    <button class="refresh-btn" onclick="location.reload()">Refresh</button>

    <p style="text-align: center; color: #444; margin-top: 20px; font-size: 12px;">
        Updated: {{ now.strftime('%Y-%m-%d %H:%M') }}
    </p>
</body>
</html>
"""


@app.route('/')
def index():
    workouts_data = get_workouts(total_workouts=50)
    routines_data = get_routines()

    if not workouts_data or not routines_data:
        return render_template_string(HTML_TEMPLATE, error=True, now=datetime.now())

    workout_analysis = analyze_workouts(workouts_data)
    routine_info = analyze_routines(routines_data)
    recommendations = get_recommendation(workout_analysis, routine_info)

    return render_template_string(
        HTML_TEMPLATE,
        error=False,
        recommendations=recommendations,
        recovery_status=workout_analysis.get('muscle_recovery_status', {}),
        weekly_frequency=workout_analysis.get('weekly_frequency', {}),
        recent_workouts=workout_analysis.get('recent_workouts', []),
        now=datetime.now()
    )


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
