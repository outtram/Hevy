# Context for Building Remote Hevy MCP Server

## Current Project Structure

We have a working Hevy integration with:
- Flask web app (app.py)
- Python analyzer script (hevy_workout_analyzer.py)
- Local MCP config (.mcp.json) for stdio hevy-mcp

## Hevy API Details

**Base URL:** https://api.hevyapp.com/v1
**Authentication:** Header `api-key: <your-key>`
**My API Key:** 394e6674-32e8-4955-925e-19189d01d0e3

## Key Endpoints:
- GET /workouts?page=1&pageSize=10
- GET /workouts/{id}
- GET /routines
- GET /routines/{id}
- GET /exercise_templates
- POST /workouts (create new workout)
- PUT /workouts/{id} (update workout)

## Existing Analysis Logic

We have muscle group tracking and recovery calculation logic in app.py:
- Maps exercises to muscle groups
- Calculates recovery hours needed per muscle (chest: 48h, legs: 72h, etc.)
- Scores routines based on recovery status and training frequency
- Recommends workouts based on what hasn't been trained recently

## Goals for Remote MCP Server

1. Make this accessible from Claude Desktop over internet
2. Keep all the smart analysis logic
3. Add conversational AI capabilities (Claude can explain WHY a workout is recommended)
4. Secure it properly for public hosting
5. Host on my domain: hevy-mcp.outtram.com

## Important Notes

- The existing hevy-mcp package (chrisdoc) only supports stdio (local)
- We need to build a NEW remote server with SSE transport
- Can reuse the Hevy API calling logic
- Need to implement MCP protocol with @modelcontextprotocol/sdk
- Must be production-ready and secure

## Muscle Group Mapping (reuse this logic)

See app.py lines 29-99 for the MUSCLE_GROUPS dictionary mapping exercise names to muscle groups.

## Recovery Hours (reuse this)

See app.py lines 101-105 for RECOVERY_HOURS dictionary.

## Target Weekly Frequency (reuse this)

See app.py lines 107-111 for TARGET_WEEKLY_FREQUENCY dictionary.

## Recommendation Algorithm

See app.py lines 266-346 for the get_recommendation() function that scores routines based on:
- Muscle recovery percentage
- Weekly training frequency vs targets
- Days since last done
- Under-trained muscle groups
