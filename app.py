# app.py
from flask import Flask, request, jsonify
from datetime import datetime

app = Flask(__name__)

ads = {}
next_id = 1

@app.route('/ads', methods=['POST'])
def create_ad():
    global next_id
    
    data = request.get_json()
    
    if not data.get('title'):
        return jsonify({'error': 'Заголовок обязателен'}), 400
    if not data.get('description'):
        return jsonify({'error': 'Описание обязательно'}), 400
    if not data.get('owner'):
        return jsonify({'error': 'Владелец обязателен'}), 400
    
    ad = {
        'id': next_id,
        'title': data['title'],
        'description': data['description'],
        'created_at': datetime.now().isoformat(),
        'owner': data['owner']
    }
    
    ads[next_id] = ad
    next_id += 1
    
    return jsonify(ad), 201

@app.route('/ads/<int:ad_id>', methods=['GET'])
def get_ad(ad_id):
    ad = ads.get(ad_id)
    
    if not ad:
        return jsonify({'error': 'Объявление не найдено'}), 404
    
    return jsonify(ad)

@app.route('/ads/<int:ad_id>', methods=['DELETE'])
def delete_ad(ad_id):
    if ad_id not in ads:
        return jsonify({'error': 'Объявление не найдено'}), 404
    
    deleted_ad = ads.pop(ad_id)
    return jsonify({'message': 'Объявление удалено', 'ad': deleted_ad})

@app.route('/ads/<int:ad_id>', methods=['PUT'])
def update_ad(ad_id):
    if ad_id not in ads:
        return jsonify({'error': 'Объявление не найдено'}), 404
    
    data = request.get_json()
    ad = ads[ad_id]
    
    if 'title' in data:
        ad['title'] = data['title']
    if 'description' in data:
        ad['description'] = data['description']
    if 'owner' in data:
        ad['owner'] = data['owner']
    
    return jsonify(ad)

if __name__ == '__main__':
    app.run(debug=True)