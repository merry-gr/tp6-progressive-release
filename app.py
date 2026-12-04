import argparse
import os
from datetime import datetime, timezone

# Change these values during the lab to simulate new releases
APP_VERSION = "1.0.0"
BANNER_TEXT = "System Operational - Welcome to Release 1.0"
THEME_COLOR = "#2563eb"  # Blue for v1.0

def generate_html(env_name: str, commit_sha: str) -> str:
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Release Dashboard - {env_name.upper()}</title>
    <style>
        body {{ font-family: system-ui, sans-serif; background: #f8fafc; color: #1e293b; padding: 3rem; }}
        .card {{ max-width: 600px; margin: auto; background: white; border-radius: 12px;
                box-shadow: 0 4px 12px rgba(0,0,0,0.1); overflow: hidden; }}
        .header {{ background: {THEME_COLOR}; color: white; padding: 1.5rem; }}
        .badge {{ display: inline-block; background: rgba(255,255,255,0.2); padding: 0.25rem 0.75rem;
                 border-radius: 999px; font-size: 0.85rem; font-weight: bold; text-transform: uppercase; }}
        .content {{ padding: 1.5rem; line-height: 1.6; }}
        code {{ background: #e2e8f0; padding: 0.2rem 0.4rem; border-radius: 4px; }}
    </style>
</head>
<body>
    <div class="card">
        <div class="header">
            <span class="badge">Environment: {env_name}</span>
            <h1>{BANNER_TEXT}</h1>
        </div>
        <div class="content">
            <p><strong>App Version:</strong> <code>{APP_VERSION}</code></p>
            <p><strong>Commit SHA:</strong> <code>{commit_sha}</code></p>
            <p><strong>Deployed At:</strong> {timestamp}</p>
        </div>
    </div>
</body>
</html>
"""

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--env", default=os.getenv("DEPLOY_ENV", "local"))
    parser.add_argument("--sha", default=os.getenv("CI_COMMIT_SHORT_SHA", "0000000"))
    args = parser.parse_args()
    print(generate_html(args.env, args.sha))