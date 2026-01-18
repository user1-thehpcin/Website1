from flask import Flask, render_template, jsonify, request
import requests

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/items')
def get_items():
    try:
        # Get custom URL from query parameter, or use default
        custom_url = request.args.get('url')
        api_url = custom_url if custom_url else 'https://webapp-api-py-bqhwepd6bufdcxbc.centralindia-01.azurewebsites.net/items'
        
        # Proxy the request to the external API
        response = requests.get(api_url, timeout=10)

        if response.status_code == 200:
            return jsonify(response.json())
        else:
            return jsonify({'error': f'API returned status code {response.status_code}'}), response.status_code

    except requests.exceptions.RequestException as e:
        return jsonify({'error': f'Request failed: {str(e)}'}), 500
    except Exception as e:
        return jsonify({'error': f'Unexpected error: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True)