#!/usr/bin/env python3
"""
Web Server for SQL to MongoDB Transpiler
Provides a simple Flask API to serve the frontend and handle conversions
"""

import sys
import os
import json
from pathlib import Path

# Add parent directory to path for imports
sys.path.append(str(Path(__file__).parent.parent))

from flask import Flask, render_template, request, jsonify, send_from_directory
from flask_cors import CORS

# Import our transpiler components
from sql_parser.sql_parser import SQLParser, SQLSyntaxError
from sql_parser.ast_builder import build_ast
from ast_to_uast import convert_ast_to_uast
from transformer.sql_to_mongo import generate_mongo_query

app = Flask(__name__)
CORS(app)  # Enable CORS for frontend

# Configuration
app.config['SECRET_KEY'] = 'sql-to-mongo-transpiler-secret-key'

@app.route('/')
def index():
    """Serve the main frontend"""
    return render_template('index.html')

@app.route('/styles.css')
def styles():
    """Serve the CSS file"""
    return send_from_directory('.', 'styles.css', mimetype='text/css')

@app.route('/script.js')
def script():
    """Serve the JavaScript file"""
    return send_from_directory('.', 'script.js', mimetype='application/javascript')

@app.route('/convert', methods=['POST'])
def convert():
    """Handle SQL to MongoDB conversion"""
    try:
        data = request.get_json()
        if not data or 'sql' not in data:
            return jsonify({'error': 'No SQL query provided'}), 400
        
        sql_query = data['sql'].strip()
        if not sql_query:
            return jsonify({'error': 'SQL query cannot be empty'}), 400
        
        # Step 1: Parse SQL
        parser = SQLParser()
        parse_tree = parser.parse(sql_query)
        
        # Step 2: Build AST
        ast = build_ast(parse_tree)
        
        # Step 3: Convert to UAST
        uast = convert_ast_to_uast(ast)
        
        # Step 4: Generate MongoDB query
        mongo_query = generate_mongo_query(uast)
        
        return jsonify({
            'ast': json.dumps(ast, indent=2),
            'uast': json.dumps(uast, indent=2),
            'target': mongo_query
        })
        
    except SQLSyntaxError as e:
        return jsonify({'error': f'SQL Syntax Error: {str(e)}'}), 400
    except ValueError as e:
        return jsonify({'error': f'Conversion Error: {str(e)}'}), 400
    except Exception as e:
        return jsonify({'error': f'Unexpected error: {str(e)}'}), 500

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'service': 'sql-to-mongo-transpiler'})

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    # Check if templates directory exists
    template_dir = Path(__file__).parent / 'templates'
    if not template_dir.exists():
        print(f"Warning: Templates directory not found at {template_dir}")
        print("Please ensure index.html is in the templates directory")
        sys.exit(1)
    
    print("🌐 Starting SQL to MongoDB Transpiler Web Server")
    print("📱 Open your browser and navigate to: http://localhost:5000")
    print("🛑 Press Ctrl+C to stop the server")
    
    try:
        app.run(host='0.0.0.0', port=5000, debug=False)
    except KeyboardInterrupt:
        print("\n👋 Server stopped gracefully")
    except Exception as e:
        print(f"❌ Failed to start server: {e}")
        sys.exit(1)
