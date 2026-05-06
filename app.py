"""
Personal Website Flask Application
===================================
A Flask-based personal portfolio website with:
- Personal Profile
- Skills Showcase
- Project Portfolio
- Contact Information
"""

import os
import json
from datetime import datetime
from flask import Flask, render_template, jsonify, send_from_directory


# Application Configuration
# =========================

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key')

# Data directory path
DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')


# Data Loading Functions
# ======================

def load_json_data(filename):
    """
    Load JSON data from the data directory.
    
    Args:
        filename: Name of the JSON file (e.g., 'profile.json')
    
    Returns:
        dict: Parsed JSON data or empty dict if error
    """
    filepath = os.path.join(DATA_DIR, filename)
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        app.logger.error(f"Data file not found: {filepath}")
        return {}
    except json.JSONDecodeError:
        app.logger.error(f"Invalid JSON in file: {filepath}")
        return {}


def get_profile_data():
    """Load personal profile information."""
    return load_json_data('profile.json')


def get_skills_data():
    """Load skills and expertise data."""
    return load_json_data('skills.json')


def get_projects_data():
    """Load projects portfolio data."""
    return load_json_data('projects.json')


# Template Context Processors
# ===========================

@app.context_processor
def inject_globals():
    """
    Inject global variables available to all templates.
    """
    return {
        'current_year': datetime.now().year,
        'site_name': '张三的个人网站',
        'site_description': '全栈开发工程师 | Python | JavaScript | AI'
    }


# Route Handlers
# ==============

@app.route('/')
def index():
    """
    Home page - renders the complete portfolio.
    Includes: Hero, About, Skills, Projects, Contact sections
    """
    profile = get_profile_data()
    skills = get_skills_data()
    projects = get_projects_data()
    
    return render_template('index.html',
                         profile=profile,
                         skills=skills,
                         projects=projects)


@app.route('/about')
def about():
    """
    About page - detailed personal information.
    """
    profile = get_profile_data()
    return render_template('about.html', profile=profile)


@app.route('/skills')
def skills():
    """
    Skills page - detailed skills showcase.
    """
    skills_data = get_skills_data()
    return render_template('skills.html', skills=skills_data)


@app.route('/projects')
def projects_list():
    """
    Projects list page - all projects.
    """
    projects_data = get_projects_data()
    return render_template('projects.html', projects=projects_data)


@app.route('/projects/<project_id>')
def project_detail(project_id):
    """
    Individual project detail page.
    
    Args:
        project_id: Unique project identifier
    """
    projects_data = get_projects_data()
    project = None
    
    if 'projects' in projects_data:
        for p in projects_data['projects']:
            if p.get('id') == project_id:
                project = p
                break
    
    if project is None:
        return render_template('404.html'), 404
    
    return render_template('project_detail.html', project=project)


@app.route('/contact')
def contact():
    """
    Contact page - contact form and information.
    """
    profile = get_profile_data()
    return render_template('contact.html', profile=profile)


# API Endpoints
# =============

@app.route('/api/profile')
def api_profile():
    """
    API endpoint - returns profile data as JSON.
    """
    return jsonify(get_profile_data())


@app.route('/api/skills')
def api_skills():
    """
    API endpoint - returns skills data as JSON.
    """
    return jsonify(get_skills_data())


@app.route('/api/projects')
def api_projects():
    """
    API endpoint - returns projects data as JSON.
    """
    return jsonify(get_projects_data())


@app.route('/api/projects/<project_id>')
def api_project_detail(project_id):
    """
    API endpoint - returns single project data.
    """
    projects_data = get_projects_data()
    
    if 'projects' in projects_data:
        for project in projects_data['projects']:
            if project.get('id') == project_id:
                return jsonify(project)
    
    return jsonify({'error': 'Project not found'}), 404


# Static File Handling
# ====================

@app.route('/static/<path:filename>')
def serve_static(filename):
    """
    Serve static files.
    """
    return send_from_directory('static', filename)


# Error Handlers
# ==============

@app.errorhandler(404)
def not_found_error(error):
    """
    Handle 404 errors.
    """
    return render_template('404.html'), 404


@app.errorhandler(500)
def internal_error(error):
    """
    Handle 500 errors.
    """
    return render_template('500.html'), 500


# Template Filters
# ================

@app.template_filter('format_date')
def format_date_filter(value, format_str='%Y.%m'):
    """
    Custom template filter for date formatting.
    
    Usage in template: {{ date_string | format_date }}
    """
    if value and value != '进行中':
        try:
            date_obj = datetime.strptime(value, '%Y-%m')
            return date_obj.strftime(format_str)
        except ValueError:
            return value
    return value


@app.template_filter('skill_level_text')
def skill_level_text(level):
    """
    Convert skill level number to text.
    
    Usage in template: {{ skill.level | skill_level_text }}
    """
    if level >= 90:
        return '精通'
    elif level >= 80:
        return '熟练'
    elif level >= 70:
        return '良好'
    elif level >= 60:
        return '掌握'
    else:
        return '入门'


# Development Server
# ==================

if __name__ == '__main__':
    # Development configuration
    debug_mode = os.environ.get('FLASK_DEBUG', 'True').lower() == 'true'
    port = int(os.environ.get('PORT', 5000))
    
    print(f"""
    ╔═══════════════════════════════════════════════════╗
    ║       Personal Website - Flask Application      ║
    ╠═══════════════════════════════════════════════════╣
    ║  Server: http://localhost:{port:<4}                  ║
    ║  Debug Mode: {str(debug_mode):<5}                           ║
    ╚═══════════════════════════════════════════════════╝
    """)
    
    app.run(host='0.0.0.0', port=port, debug=debug_mode)
