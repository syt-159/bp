import json
import sys
from pathlib import Path

REPORT_PATH = (
Path(__file__).parent.parent / 'zap-results' / 'report_json.json'
)
try:
    with REPORT_PATH.open('r', encoding='utf-8') as f:
        zap_report = json.load(f)

        counts = {
            'high': 0,
            'medium': 0,
            'low': 0,
            'informational': 0
        }

        risk_levels = {
            '3': 'high',
            '2': 'medium',
            '1': 'low',
            '0': 'informational'
        }

        sites = zap_report.get('site')

        if not isinstance(sites, list) or not sites:
            print("No sites found in the ZAP report.")
            sys.exit(1)

        for site in sites:
            alerts = site.get('alerts')

            if not isinstance(alerts, list):
                print(f"No alerts found for site: {site.get('name', 'Unknown')}")
                sys.exit(1)

            for alert in alerts:
                risk = risk_levels[alert['riskcode']]
                counts[risk] += 1

        print('ZAP Report Summary:')

        for level, count in counts.items():
            print(f"  {level.capitalize()}: {count}")

        if counts['high'] or counts['medium'] or counts['low']:
            print("Security issues found. Please review the ZAP report for details.")
            sys.exit(1)

        print('Security check passed. No high, medium, or low risk issues found.')
        sys.exit(0)

except (OSError, ValueError, KeyError, TypeError, IndexError) as error:
    print(f"Invalid or missing ZAP report: {error}")
    sys.exit(1)