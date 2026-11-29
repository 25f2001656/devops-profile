from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    profile = {
        "name": "Chirag Alva",
        "tagline": "BE Computer Science (SJEC) & BS Data Science (IIT Madras) | AI & Software Developer",
        "about": "Dual-degree student focused on Data Science, AI, and full-stack software engineering, building resilient offline systems and cloud-native applications.",
        "education": [
            {"degree": "B.E. in Computer Science", "institution": "St. Joseph Engineering College (SJEC), Mangaluru", "year": "Expected 2029"},
            {"degree": "B.S. in Data Science and Applications", "institution": "IIT Madras", "year": "Ongoing"}
        ],
        "skills": ["Python", "Java", "C", "SQL", "Next.js", "Flask", "TypeScript", "Docker", "Git", "Linux"],
        "projects": [
            {"title": "Link (Ozone)", "desc": "Offline peer-to-peer mesh messaging app using BLE and Wi-Fi Direct with multi-hop routing and E2E encryption."},
            {"title": "Vibillow", "desc": "ESP32-based smart pillow IoT prototype with heart-rate/pressure sensing and MQTT telemetry."},
            {"title": "ResQTravel", "desc": "AI-powered travel disruption recovery assistant built with the Gemini API."}
        ],
        "contact": {
            "github": "https://github.com/chirag-exists",
            "location": "Mangaluru, Karnataka, India",
            "email": "chirag.alva@example.com"
        }
    }
    return render_template("index.html", profile=profile)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)