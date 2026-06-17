import os

OUT = os.path.join(os.path.dirname(__file__), "..", "static", "images")
os.makedirs(OUT, exist_ok=True)


def write_svg(name, title, subtitle, color1, color2, emoji=""):
    content = f"""<svg xmlns="http://www.w3.org/2000/svg" width="400" height="300" viewBox="0 0 400 300" role="img" aria-label="{title}">
  <defs>
    <linearGradient id="g" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{color1}"/>
      <stop offset="100%" stop-color="{color2}"/>
    </linearGradient>
  </defs>
  <rect width="400" height="300" fill="#f8fafc"/>
  <rect x="20" y="20" width="360" height="260" rx="16" fill="url(#g)" opacity="0.15"/>
  <circle cx="200" cy="115" r="52" fill="url(#g)" opacity="0.35"/>
  <text x="200" y="128" text-anchor="middle" font-size="42" font-family="Segoe UI, Arial, sans-serif">{emoji}</text>
  <text x="200" y="205" text-anchor="middle" fill="#1a3c6c" font-size="22" font-weight="700" font-family="Segoe UI, Arial, sans-serif">{title}</text>
  <text x="200" y="235" text-anchor="middle" fill="#64748b" font-size="14" font-family="Segoe UI, Arial, sans-serif">{subtitle}</text>
</svg>"""
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as handle:
        handle.write(content)


PRODUCTS = [
    ("p11.svg", "Tennis Racket", "Professional Sports Gear", "#2563eb", "#1d4ed8", "Tennis"),
    ("p10.svg", "Cricket Set", "Complete Kit", "#16a34a", "#15803d", "Cricket"),
    ("bicycle.svg", "Bicycle", "RockRider Series", "#0891b2", "#0e7490", "Cycle"),
    ("p3.svg", "Skipping Rope", "Cardio Training", "#ea580c", "#c2410c", "Rope"),
    ("p4.svg", "Gym Dumbbell", "2kg Strength", "#7c3aed", "#6d28d9", "Weights"),
    ("p6.svg", "Hand Gripper", "Adjustable Grip", "#db2777", "#be185d", "Grip"),
    ("p7.svg", "Catch Game", "Reflex Trainer", "#0d9488", "#0f766e", "Reflex"),
    ("p8.svg", "Sports Gloves", "Anti-Static Fit", "#475569", "#334155", "Gloves"),
    ("p9.svg", "Cricket Bat", "Premium Willow", "#ca8a04", "#a16207", "Bat"),
    ("default-product.svg", "Sports Product", "CoachMePlay Store", "#64748b", "#475569", "Gear"),
]

ASSETS = [
    ("coach-icon.svg", "Coach", "CoachMePlay", "#2563eb", "#1a3c6c", "Coach"),
    ("alex-runner.svg", "Alex Runner", "Athlete", "#10b981", "#059669", "AR"),
    ("samira-khan.svg", "Samira Khan", "Athlete", "#8b5cf6", "#7c3aed", "SK"),
    ("running-session.svg", "Running Session", "Morning Training", "#f97316", "#ea580c", "Run"),
    ("tennis-session.svg", "Tennis Session", "Court Practice", "#22c55e", "#16a34a", "Tennis"),
    ("top-performer.svg", "Top Performer", "This Month", "#eab308", "#ca8a04", "Top"),
    ("new-signups.svg", "New Sign-ups", "Recent Athletes", "#06b6d4", "#0891b2", "New"),
    ("nutrition-discussion.svg", "Nutrition Talk", "Coach Forum", "#84cc16", "#65a30d", "Diet"),
    ("training-webinar.svg", "Training Webinar", "Live Session", "#6366f1", "#4f46e5", "Live"),
    ("manage-athletes.svg", "Manage Athletes", "Coach Hub", "#2563eb", "#1d4ed8", "Team"),
    ("schedule.svg", "Schedule", "Sessions", "#14b8a6", "#0d9488", "Plan"),
    ("analytics.svg", "Analytics", "Performance", "#a855f7", "#9333ea", "Stats"),
    ("feedback.svg", "Feedback", "Reviews", "#f43f5e", "#e11d48", "Rate"),
    ("community.svg", "Community", "Connect", "#22d3ee", "#06b6d4", "Club"),
    ("earnings.svg", "Earnings", "Revenue", "#f59e0b", "#d97706", "Pay"),
    ("hero-gym.svg", "Elevate Your Game", "CoachMePlay Fitness", "#1a3c6c", "#2563eb", "GYM"),
]

for item in PRODUCTS + ASSETS:
    write_svg(*item)

print(f"Generated {len(os.listdir(OUT))} images in {OUT}")
