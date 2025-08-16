
from flask import Flask, render_template, request, redirect, url_for, flash
from datetime import datetime
import csv
import os

def create_app():
    app = Flask(__name__, instance_relative_config=True)
    app.config['SECRET_KEY'] = 'dev-key'  # replace in production
    os.makedirs(app.instance_path, exist_ok=True)

    # Sample "database" of projects
    PROJECTS = [
        {
            "title": "Smart Expiry Tracker",
            "stack": ["Flask", "SQLite", "Bootstrap"],
            "desc": "Tracks product expiry dates and sends alerts one month in advance.",
            "link": "https://example.com/expiry-tracker"
        },
        {
            "title": "CopBot (Citizen–Police Chatbot)",
            "stack": ["Python", "NLP", "Rasa"],
            "desc": "Bridges the gap between citizens and police for quick queries and complaint triage.",
            "link": "https://example.com/copbot"
        },
        {
            "title": "Sustainable Dining Dashboard",
            "stack": ["React", "Node.js", "MySQL"],
            "desc": "Analytics for reducing food waste and improving sustainable operations.",
            "link": "https://example.com/sustainable-dining"
        }
    ]

    @app.route('/')
    def home():
        return render_template('index.html', projects=PROJECTS)

    @app.route('/projects')
    def projects():
        return render_template('projects.html', projects=PROJECTS)

    @app.route('/contact', methods=['GET', 'POST'])
    def contact():
        if request.method == 'POST':
            name = request.form.get('name', '').strip()
            email = request.form.get('email', '').strip()
            message = request.form.get('message', '').strip()

            if not name or not email or not message:
                flash('All fields are required.', 'error')
                return redirect(url_for('contact'))

            csv_path = os.path.join(app.instance_path, 'contact_messages.csv')
            file_exists = os.path.isfile(csv_path)
            with open(csv_path, 'a', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                if not file_exists:
                    writer.writerow(['timestamp', 'name', 'email', 'message'])
                writer.writerow([datetime.utcnow().isoformat(), name, email, message])

            flash('Thanks! Your message was sent.', 'success')
            return redirect(url_for('contact'))

        return render_template('contact.html')

    @app.errorhandler(404)
    def not_found(e):
        return render_template('404.html'), 404

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
