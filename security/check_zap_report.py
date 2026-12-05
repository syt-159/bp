import json
import sys
from pathlib import Path

REPORT_PATH = (
Path(__file__).resolve().parent.parent / 'zap-results' / 'report_json.json'
)

def load_zap_report():
    with REPORT_PATH.open('r', encoding='utf-8') as f:
        return json.load(f)

def analyze_zap_report(zap_report):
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
    
    if not isinstance(zap_report, dict):
        raise ValueError("Invalid ZAP report format. Expected a dictionary.")

    sites = zap_report.get('site')

    if not isinstance(sites, list) or not sites:
        raise ValueError("Invalid or empty 'site' data in ZAP report.")

    for site in sites:

        if not isinstance(site, dict):
            raise ValueError("Invalid 'site' data in ZAP report.")
        
        alerts = site.get('alerts')

        if not isinstance(alerts, list):
            raise ValueError("Invalid 'alerts' data in ZAP report.")

        for alert in alerts:
            risk = risk_levels[alert['riskcode']]
            counts[risk] += 1

    return counts
        

def main():
    try:
        zap_report = load_zap_report()
        counts = analyze_zap_report(zap_report)

        print('ZAP Report Summary:')

        for level, count in counts.items():
            print(f'{level.capitalize()}: {count}')

        if counts['high'] or counts['medium'] or counts['low']:
            print('Security issues detected. Failing the build.')
            return 1
        print('No high, medium or low security issues detected. Build passed.')
        return 0
    except (OSError, ValueError, KeyError, TypeError) as e:
        print(f'Error processing ZAP report: {e}')
        return 1

if __name__ == '__main__':
    sys.exit(main())