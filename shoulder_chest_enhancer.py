#!/usr/bin/env python3
"""
Shoulder & Chest Enhancement Recommendations
Provides suggestions for adding more shoulder and chest volume to workouts
"""


def get_shoulder_exercises():
    """Return categorized shoulder exercises"""
    return {
        "Primary Compound": [
            "Overhead Press (Barbell)",
            "Overhead Press (Dumbbell)",
            "Push Press",
            "Arnold Press"
        ],
        "Front Delts": [
            "Front Raises (Dumbbell)",
            "Front Raises (Plate)",
            "Pike Push-ups"
        ],
        "Side Delts": [
            "Lateral Raises (Dumbbell)",
            "Lateral Raises (Cable)",
            "Upright Rows",
            "Face Pulls (hits rear too)"
        ],
        "Rear Delts": [
            "Rear Delt Flyes (Dumbbell)",
            "Rear Delt Flyes (Cable)",
            "Face Pulls",
            "Reverse Pec Deck"
        ]
    }


def get_chest_exercises():
    """Return categorized chest exercises"""
    return {
        "Upper Chest": [
            "Incline Barbell Press",
            "Incline Dumbbell Press",
            "Incline Cable Flyes",
            "Low-to-High Cable Flyes"
        ],
        "Mid Chest": [
            "Flat Barbell Bench Press",
            "Flat Dumbbell Bench Press",
            "Flat Flyes (Dumbbell/Cable)",
            "Push-ups"
        ],
        "Lower Chest": [
            "Decline Barbell Press",
            "Decline Dumbbell Press",
            "Chest Dips",
            "High-to-Low Cable Flyes"
        ],
        "Overall Mass": [
            "Weighted Dips",
            "Dumbbell Pullovers"
        ]
    }


def suggest_additions(current_exercises, focus="both"):
    """Suggest exercises to add based on what's already in the workout"""

    current_lower = [ex.lower() for ex in current_exercises]

    shoulder_exercises = get_shoulder_exercises()
    chest_exercises = get_chest_exercises()

    print("=" * 60)
    print("SHOULDER & CHEST ENHANCEMENT RECOMMENDATIONS")
    print("=" * 60)
    print()

    # Analyze current workout
    has_shoulder_press = any('press' in ex and 'shoulder' in ex or 'overhead' in ex for ex in current_lower)
    has_lateral_raise = any('lateral' in ex or 'side raise' in ex for ex in current_lower)
    has_rear_delt = any('rear' in ex or 'face pull' in ex for ex in current_lower)
    has_bench = any('bench' in ex for ex in current_lower)
    has_incline = any('incline' in ex for ex in current_lower)
    has_flyes = any('fly' in ex or 'flye' in ex for ex in current_lower)

    print("Current Workout Analysis:")
    print(f"  ✓ Shoulder Press movement: {'Yes' if has_shoulder_press else 'No'}")
    print(f"  ✓ Lateral raises: {'Yes' if has_lateral_raise else 'No'}")
    print(f"  ✓ Rear delt work: {'Yes' if has_rear_delt else 'No'}")
    print(f"  ✓ Chest press movement: {'Yes' if has_bench else 'No'}")
    print(f"  ✓ Incline work: {'Yes' if has_incline else 'No'}")
    print(f"  ✓ Chest isolation (flyes): {'Yes' if has_flyes else 'No'}")
    print()

    # Provide recommendations
    print("=" * 60)
    print("RECOMMENDED ADDITIONS:")
    print("=" * 60)
    print()

    if focus in ["shoulders", "both"]:
        print("🔥 SHOULDER ADDITIONS:")
        print()

        if not has_shoulder_press:
            print("  1. Add a Shoulder Press (3-4 sets of 6-10 reps)")
            print("     → Choose: Overhead Press (Barbell or Dumbbell)")
            print()

        if not has_lateral_raise:
            print("  2. Add Lateral Raises (3-4 sets of 12-15 reps)")
            print("     → This is CRUCIAL for shoulder width")
            print("     → Do them at the END of your workout")
            print()

        if not has_rear_delt:
            print("  3. Add Rear Delt Work (3 sets of 12-15 reps)")
            print("     → Choose: Face Pulls or Rear Delt Flyes")
            print("     → Important for shoulder health and aesthetics")
            print()

    if focus in ["chest", "both"]:
        print("🔥 CHEST ADDITIONS:")
        print()

        if not has_bench:
            print("  1. Add a Compound Press (3-4 sets of 6-10 reps)")
            print("     → Choose: Barbell or Dumbbell Bench Press")
            print()

        if not has_incline:
            print("  2. Add Incline Press (3-4 sets of 8-12 reps)")
            print("     → This targets upper chest (most important for aesthetics)")
            print("     → Choose: Incline Dumbbell or Barbell Press")
            print()

        if not has_flyes:
            print("  3. Add Chest Flyes (3 sets of 12-15 reps)")
            print("     → Great for chest stretch and pump")
            print("     → Choose: Cable or Dumbbell Flyes")
            print()

    print()
    print("=" * 60)
    print("VOLUME RECOMMENDATIONS:")
    print("=" * 60)
    print()
    print("For optimal growth, aim for:")
    print("  • CHEST: 12-20 sets per week")
    print("  • SHOULDERS: 12-18 sets per week")
    print()
    print("Split this across 2-3 workouts for best recovery!")
    print()

    # Sample workout template
    print("=" * 60)
    print("SAMPLE ENHANCED PUSH WORKOUT:")
    print("=" * 60)
    print()
    print("1. Flat Barbell Bench Press      - 4 sets x 6-8 reps")
    print("2. Incline Dumbbell Press        - 4 sets x 8-10 reps")
    print("3. Overhead Press (Dumbbell)     - 3 sets x 8-10 reps")
    print("4. Cable Flyes (Mid)             - 3 sets x 12-15 reps")
    print("5. Lateral Raises                - 4 sets x 12-15 reps")
    print("6. Face Pulls                    - 3 sets x 15-20 reps")
    print("7. Tricep Pushdowns              - 3 sets x 12-15 reps")
    print()
    print("Total Chest Sets: 11 | Total Shoulder Sets: 10")
    print()


def main():
    print()
    print("=" * 60)
    print("SHOULDER & CHEST WORKOUT ENHANCER")
    print("=" * 60)
    print()
    print("This tool helps you add more shoulder and chest volume")
    print("to your current workout routine.")
    print()

    # Example: User can input their current exercises
    print("Enter your current exercises (one per line).")
    print("Type 'done' when finished:")
    print()

    current_exercises = []

    # For demo purposes, let's show with a sample workout
    print("(Using sample workout for demonstration)")
    current_exercises = [
        "Bench Press",
        "Overhead Press",
        "Tricep Dips",
        "Tricep Extension"
    ]

    print("\nCurrent exercises:")
    for i, ex in enumerate(current_exercises, 1):
        print(f"  {i}. {ex}")
    print()

    suggest_additions(current_exercises, focus="both")

    # Show all available exercises
    print("=" * 60)
    print("COMPLETE EXERCISE LIBRARY:")
    print("=" * 60)
    print()

    print("SHOULDER EXERCISES:")
    for category, exercises in get_shoulder_exercises().items():
        print(f"\n  {category}:")
        for ex in exercises:
            print(f"    • {ex}")

    print()
    print("\nCHEST EXERCISES:")
    for category, exercises in get_chest_exercises().items():
        print(f"\n  {category}:")
        for ex in exercises:
            print(f"    • {ex}")

    print()
    print("=" * 60)


if __name__ == "__main__":
    main()
