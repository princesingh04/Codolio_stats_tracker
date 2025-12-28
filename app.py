from flask import Flask, render_template, jsonify, request
import requests
from datetime import datetime
import os

app = Flask(__name__)

# Constants
CODOLIO_API_URL = "https://api.codolio.com/profile?userKey={}"

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/stats/<user_id>', methods=['GET'])
def get_stats(user_id):
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0"
        }
        # Fetch data from Codolio API
        response = requests.get(CODOLIO_API_URL.format(user_id), headers=headers)
        
        if response.status_code != 200:
            return jsonify({"error": "Failed to fetch data. Invalid User ID or API issue.", "details": str(response.status_code)}), 404
            
        data = response.json()
        
        # Validating structure
        if not data.get('status', {}).get('success'):
             return jsonify({"error": "API returned error status", "payload": data}), 400

        profile_data = data.get('data', {})
        # Robustly access platform profiles
        # Structure seems to be data -> platformProfiles -> platformProfiles (list)
        platforms_wrapper = profile_data.get('platformProfiles', {})
        if isinstance(platforms_wrapper, dict):
             platforms = platforms_wrapper.get('platformProfiles', [])
        else:
             platforms = []
        
        monthly_stats = {}
        found_data = False
        
        # Iterate through all linked platforms
        for platform in platforms:
            if not isinstance(platform, dict):
                continue
            
            # 1. Check for dailyQuestionStats (Simple dict of timestamp: count)
            daily_stats = platform.get('dailyQuestionStats')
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

            # 2. Check for dailyActivityStatsResponse -> submissionCalendar (GitHub/LeetCode style)
            activity_stats = platform.get('dailyActivityStatsResponse')
            if activity_stats and isinstance(activity_stats, dict):
                calendar = activity_stats.get('submissionCalendar')
                
                # Handle stringified JSON if necessary
                if isinstance(calendar, str):
                    try:
                        import json
                        calendar = json.loads(calendar)
                    except:
                        calendar = None
                
                if calendar and isinstance(calendar, dict):
                    found_data = True
                    for ts_str, count in calendar.items():
                        try:
                            ts = float(ts_str)
                            dt = datetime.fromtimestamp(ts)
                            month_key = dt.strftime("%B %Y")
                            monthly_stats[month_key] = monthly_stats.get(month_key, 0) + count
                        except:
                            continue

        if not monthly_stats:
            if found_data:
                 return jsonify({"error": "Data found but failed to parse into monthly stats."}), 500
            else:
                 return jsonify({"error": "No problem solving data found for this user."}), 404
            
        # Sort by date
        sorted_months = sorted(monthly_stats.keys(), key=lambda x: datetime.strptime(x, "%B %Y"))
        
        processed_data = {
            "labels": sorted_months,
            "data": [monthly_stats[m] for m in sorted_months]
        }
        
        return jsonify(processed_data)

    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({"error": f"Server Error: {str(e)}"}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
