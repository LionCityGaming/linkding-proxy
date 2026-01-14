from flask import Flask, jsonify
import requests
import os

app = Flask(__name__)

# Allow configurable Linkding URL and API token
LINKDING_URL = os.getenv('LINKDING_URL', 'http://localhost:9090')
LINKDING_TOKEN = os.getenv('LINKDING_TOKEN', '')

def get_headers():
    return {
        'Authorization': f'Token {LINKDING_TOKEN}'
    }

@app.route('/stats')
def stats():
    try:
        # Get bookmarks
        bookmarks_response = requests.get(
            f'{LINKDING_URL}/api/bookmarks/',
            headers=get_headers(),
            params={'limit': 1},
            timeout=5
        )
        bookmarks_data = bookmarks_response.json()
        total_bookmarks = bookmarks_data.get('count', 0)

        # Get archived bookmarks
        archived_response = requests.get(
            f'{LINKDING_URL}/api/bookmarks/archived/',
            headers=get_headers(),
            params={'limit': 1},
            timeout=5
        )
        archived_data = archived_response.json()
        archived_bookmarks = archived_data.get('count', 0)

        # Get tags
        tags_response = requests.get(
            f'{LINKDING_URL}/api/tags/',
            headers=get_headers(),
            params={'limit': 1},
            timeout=5
        )
        tags_data = tags_response.json()
        total_tags = tags_data.get('count', 0)

        # Calculate active bookmarks
        active_bookmarks = total_bookmarks - archived_bookmarks

        return jsonify({
            'total': total_bookmarks,
            'active': active_bookmarks,
            'archived': archived_bookmarks,
            'tags': total_tags
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/recent')
def recent():
    try:
        # Get 5 most recent bookmarks
        response = requests.get(
            f'{LINKDING_URL}/api/bookmarks/',
            headers=get_headers(),
            params={'limit': 5, 'offset': 0},
            timeout=5
        )
        data = response.json()

        bookmarks = []
        for bookmark in data.get('results', []):
            bookmarks.append({
                'title': bookmark.get('title', 'Untitled'),
                'url': bookmark.get('url', ''),
                'date_added': bookmark.get('date_added', ''),
                'tags': bookmark.get('tag_names', [])
            })

        return jsonify({
            'bookmarks': bookmarks,
            'count': len(bookmarks)
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/health')
def health():
    return 'OK'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
