# Hevy Workout Analyzer

A Python tool to analyze your Hevy workout data and provide personalized recommendations for your next gym sessions.

## Features

- Fetches your recent workout history from Hevy API
- Analyzes your training patterns and routine frequency
- Provides intelligent recommendations for today and tomorrow
- Identifies routines you haven't done recently for better variety

## Setup

### Prerequisites

- Python 3.7 or higher
- Hevy Pro subscription (required for API access)
- Your Hevy API key

### Installation

1. Clone or download this repository

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set your API key (optional - you can also edit the script directly):
```bash
export HEVY_API_KEY="your-api-key-here"
```

## Usage

Simply run the analyzer:

```bash
python3 hevy_workout_analyzer.py
```

The script will:
1. Fetch your recent workouts (last 50)
2. Fetch all your saved routines
3. Analyze patterns and frequency
4. Recommend which routines to focus on today and tomorrow

## How It Works

The analyzer considers:
- **Recency**: Which routines you haven't done in a while
- **Frequency**: How often you've done each routine
- **Variety**: Prioritizes routines you haven't done recently
- **Your schedule**: Takes into account rest days (like Pilates on Monday)

## API Information

- **Base URL**: https://api.hevyapp.com/v1
- **Documentation**: https://api.hevyapp.com/docs/
- **Get your API key**: https://hevy.com/settings?developer

## Example Output

```
============================================================
HEVY WORKOUT ANALYZER
============================================================

Fetching your workout data...
✓ Data fetched successfully

============================================================
RECENT WORKOUT HISTORY
============================================================

1. Push Day A
   Date: 2026-01-07 10:30
   Days ago: 2
   Exercises: Bench Press, Shoulder Press, Tricep Dips, ...

2. Pull Day B
   Date: 2026-01-05 09:15
   Days ago: 4
   Exercises: Pull-ups, Barbell Rows, Face Pulls, ...

============================================================
YOUR AVAILABLE ROUTINES
============================================================

1. Push Day A
   Exercises (6): Bench Press, Incline DB Press, ...

2. Pull Day B
   Exercises (7): Deadlift, Pull-ups, Barbell Rows, ...

3. Leg Day
   Exercises (8): Squats, Leg Press, Romanian Deadlifts, ...

============================================================
RECOMMENDATIONS FOR TODAY & TOMORROW
============================================================
Note: You have Pilates on Monday and won't go to the gym

Based on your workout history, here are the routines you haven't
done recently (or at all), ranked by priority:

1. Leg Day
   Status: Last done 8 days ago

2. Upper Body Circuit
   Status: Never done (or very old)

RECOMMENDATION:
• TODAY: Consider doing 'Leg Day'
• TOMORROW: Consider doing 'Upper Body Circuit'

These recommendations prioritize variety and muscle recovery
by focusing on routines you haven't done recently.
```

## Troubleshooting

### Network Issues
If you encounter proxy or network errors, the script is configured to bypass system proxies. If issues persist:
- Check your internet connection
- Verify your API key is valid
- Ensure you have an active Hevy Pro subscription

### Authentication Errors
- Verify your API key at https://hevy.com/settings?developer
- Make sure your API key has not been revoked

## Demo Mode

To see how the analyzer works without API access, run the demo version:
```bash
python3 hevy_workout_analyzer_demo.py
```

## License

This tool is for personal use with your Hevy workout data.
