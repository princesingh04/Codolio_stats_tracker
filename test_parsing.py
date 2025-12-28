import json
from datetime import datetime

# Load data with utf-16
with open('profile_full.json', encoding='utf-16') as f:
    data = json.load(f)

profile_data = data.get('data', {})
platforms_wrapper = profile_data.get('platformProfiles', {})
if isinstance(platforms_wrapper, dict):
     platforms = platforms_wrapper.get('platformProfiles', [])
else:
     platforms = []

monthly_stats = {}
found_data = False

print(f"Found {len(platforms)} platforms.")

for i, platform in enumerate(platforms):
    if not isinstance(platform, dict):
        continue
    
    print(f"Platform {i}: {platform.get('platform')}")

    # 1. DailyQuestionStats
    daily_stats = platform.get('dailyQuestionStats')
    if daily_stats:
        print(f"  - Has dailyQuestionStats: {len(daily_stats)} items")
    
    if daily_stats and isinstance(daily_stats, dict):
        found_data = True
        for ts_str, count in daily_stats.items():
            try:
                ts = float(ts_str)
                dt = datetime.fromtimestamp(ts)
                month_key = dt.strftime("%B %Y")
                monthly_stats[month_key] = monthly_stats.get(month_key, 0) + count
            except:
                continue

    # 2. ActivityStats -> submissionCalendar
    activity_stats = platform.get('dailyActivityStatsResponse')
    if activity_stats: # It might be None
        calendar = activity_stats.get('submissionCalendar') if isinstance(activity_stats, dict) else None
        if calendar:
            print(f"  - Has submissionCalendar (Type: {type(calendar)})")
            
            # Handle stringified JSON
            if isinstance(calendar, str):
                try:
                    import json
                    calendar = json.loads(calendar)
                except:
                    calendar = None
            
            if calendar and isinstance(calendar, dict):
                print(f"    -> Parsed {len(calendar)} items")
                found_data = True
                for ts_str, count in calendar.items():
                    try:
                        ts = float(ts_str)
                        dt = datetime.fromtimestamp(ts)
                        month_key = dt.strftime("%B %Y")
                        monthly_stats[month_key] = monthly_stats.get(month_key, 0) + count
                    except:
                        continue

print("\n--- Monthly Stats Result ---")
for k, v in monthly_stats.items():
    print(f"{k}: {v}")

if not monthly_stats:
    print("FAILURE: No stats found.")
else:
    print("SUCCESS: Stats found.")
