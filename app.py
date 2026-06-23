from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from datetime import datetime
import os

app = Flask(__name__)
CORS(app)

# ============================================
# MENU DATA (with image paths)
# ============================================
MENU = [
    {"id": 1, "name": "Puto Cheese", "cat": "kakanin", "emoji": "🍮",
     "image": "/static/images/puto-cheese.jpg",
     "desc": "Soft and fluffy steamed rice cake topped with melted cheese. A classic Filipino merienda.",
     "sizes": [
         {"label": "XSmall", "desc": "30 pcs", "price": 220},
         {"label": "Small", "desc": "45 pcs", "price": 315},
         {"label": "Medium", "desc": "60 pcs", "price": 410},
         {"label": "Large", "desc": "105 pcs", "price": 690}
     ]},
    {"id": 2, "name": "Puto Pizza", "cat": "kakanin", "emoji": "🍕",
     "image": "/static/images/puto-pizza.jpg",
     "desc": "A fun twist on puto — topped with pizza sauce, cheese, and savory toppings.",
     "sizes": [
         {"label": "XSmall", "desc": "30 pcs", "price": 280},
         {"label": "Small", "desc": "45 pcs", "price": 390},
         {"label": "Medium", "desc": "60 pcs", "price": 515},
         {"label": "Large", "desc": "105 pcs", "price": 835}
     ]},
    {"id": 3, "name": "Puto Flan", "cat": "kakanin", "emoji": "🍮",
     "image": "/static/images/puto-flan.jpg",
     "desc": "Creamy leche flan sitting on top of soft puto. A sweet combination you will love.",
     "sizes": [
         {"label": "XSmall", "desc": "30 pcs", "price": 305},
         {"label": "Small", "desc": "45 pcs", "price": 425},
         {"label": "Medium", "desc": "60 pcs", "price": 565},
         {"label": "Large", "desc": "105 pcs", "price": 835}
     ]},
    {"id": 4, "name": "Kutsinta", "cat": "kakanin", "emoji": "🟤",
     "image": "/static/images/kutsinta.jpg",
     "desc": "Chewy and sticky brown rice cake served with freshly grated coconut.",
     "sizes": [
         {"label": "XSmall", "desc": "36 pcs", "price": 200},
         {"label": "Small", "desc": "55 pcs", "price": 295},
         {"label": "Medium", "desc": "75 pcs", "price": 390},
         {"label": "Large", "desc": "108 pcs", "price": 550}
     ]},
    {"id": 5, "name": "Sapin-Sapin", "cat": "kakanin", "emoji": "🌈",
     "image": "/static/images/sapin-sapin.jpg",
     "desc": "Layered sticky rice cake with coconut milk, vibrant colors and sweet flavors.",
     "sizes": [
         {"label": "XSmall", "desc": "32 pcs", "price": 250},
         {"label": "Small", "desc": "50 pcs", "price": 370},
         {"label": "Medium", "desc": "70 pcs", "price": 505},
         {"label": "Large", "desc": "105 pcs", "price": 745}
     ]},
    {"id": 6, "name": "Pichi-Pichi", "cat": "kakanin", "emoji": "🟢",
     "image": "/static/images/pichi-pichi.jpg",
     "desc": "Soft cassava-based steamed cake coated in fresh grated coconut.",
     "sizes": [
         {"label": "XSmall", "desc": "32 pcs", "price": 250},
         {"label": "Small", "desc": "50 pcs", "price": 370},
         {"label": "Medium", "desc": "70 pcs", "price": 505},
         {"label": "Large", "desc": "105 pcs", "price": 745}
     ]},
    {"id": 7, "name": "Cheese Buchi", "cat": "kakanin", "emoji": "🧀",
     "image": "/static/images/cheese-buchi.jpg",
     "desc": "Deep-fried glutinous rice balls filled with cheese and coated in sesame seeds.",
     "sizes": [
         {"label": "XSmall", "desc": "32 pcs", "price": 280},
         {"label": "Small", "desc": "50 pcs", "price": 420},
         {"label": "Medium", "desc": "70 pcs", "price": 570},
         {"label": "Large", "desc": "105 pcs", "price": 840}
     ]},
    {"id": 8, "name": "Ube Buchi", "cat": "kakanin", "emoji": "🟣",
     "image": "/static/images/ube-buchi.jpg",
     "desc": "Glutinous rice balls filled with sweet ube jam, fried golden and sesame-crusted.",
     "sizes": [
         {"label": "XSmall", "desc": "32 pcs", "price": 310},
         {"label": "Small", "desc": "50 pcs", "price": 465},
         {"label": "Medium", "desc": "70 pcs", "price": 635},
         {"label": "Large", "desc": "105 pcs", "price": 935}
     ]},
    {"id": 9, "name": "Milky Palitaw", "cat": "kakanin", "emoji": "⚪",
     "image": "/static/images/milky-palitaw.jpg",
     "desc": "Soft flat rice cakes served with coconut milk sauce, sugar, and sesame seeds.",
     "sizes": [
         {"label": "XSmall", "desc": "30 pcs", "price": 260},
         {"label": "Small", "desc": "45 pcs", "price": 365},
         {"label": "Medium", "desc": "60 pcs", "price": 470},
         {"label": "Large", "desc": "100 pcs", "price": 730}
     ]},
    {"id": 10, "name": "Classic Sinukmani", "cat": "kakanin", "emoji": "🍚",
     "image": "/static/images/classic-sinukmani.jpg",
     "desc": "Sweet sticky rice cooked in coconut milk with latik topping.",
     "sizes": [
         {"label": "XSmall", "desc": "", "price": 210},
         {"label": "Small", "desc": "", "price": 265},
         {"label": "Medium", "desc": "", "price": 360},
         {"label": "Large", "desc": "", "price": 520}
     ]},
    {"id": 11, "name": "Ube Sinukmani", "cat": "kakanin", "emoji": "💜",
     "image": "/static/images/ube-sinukmani.jpg",
     "desc": "Classic sinukmani elevated with sweet purple ube for a colorful treat.",
     "sizes": [
         {"label": "XSmall", "desc": "", "price": 235},
         {"label": "Small", "desc": "", "price": 295},
         {"label": "Medium", "desc": "", "price": 390},
         {"label": "Large", "desc": "", "price": 560}
     ]},
    {"id": 12, "name": "Maja Blanca", "cat": "kakanin", "emoji": "🤍",
     "image": "/static/images/maja-blanca.jpg",
     "desc": "Silky coconut pudding with corn kernels, topped with toasted coconut latik.",
     "sizes": [
         {"label": "Small", "desc": "", "price": 335},
         {"label": "Medium", "desc": "", "price": 550},
         {"label": "Large", "desc": "", "price": 800}
     ]},
    {"id": 13, "name": "Ube Maja Blanca", "cat": "kakanin", "emoji": "💜",
     "image": "/static/images/ube-maja-blanca.jpg",
     "desc": "Creamy ube-flavored maja blanca with a beautiful purple color.",
     "sizes": [
         {"label": "Small", "desc": "", "price": 360},
         {"label": "Medium", "desc": "", "price": 580},
         {"label": "Large", "desc": "", "price": 840}
     ]},
    {"id": 20, "name": "Lasagna", "cat": "pasta", "emoji": "🍝",
     "image": "/static/images/lasagna.jpg",
     "desc": "Classic layered lasagna with hearty meat sauce and creamy béchamel. Served in a 5L pan.",
     "sizes": [
         {"label": "5L Pan", "desc": "Good for 15–20 pax", "price": 1370}
     ]},
    {"id": 21, "name": "Spaghetti", "cat": "pasta", "emoji": "🍝",
     "image": "/static/images/spaghetti.jpg",
     "desc": "Filipino-style sweet spaghetti with savory meat sauce and lots of cheese.",
     "sizes": [
         {"label": "Small", "desc": "", "price": 465},
         {"label": "Medium", "desc": "", "price": 620},
         {"label": "Large", "desc": "", "price": 775},
         {"label": "XL", "desc": "", "price": 1155}
     ]},
    {"id": 22, "name": "Baked Mac", "cat": "pasta", "emoji": "🧀",
     "image": "/static/images/baked-mac.jpg",
     "desc": "Creamy baked macaroni topped with golden melted cheese.",
     "sizes": [
         {"label": "Small", "desc": "", "price": 515},
         {"label": "Medium", "desc": "", "price": 685},
         {"label": "Large", "desc": "", "price": 855},
         {"label": "XL", "desc": "", "price": 1215}
     ]},
    {"id": 23, "name": "Ham Carbonara", "cat": "pasta", "emoji": "🍳",
     "image": "/static/images/ham-carbonara.jpg",
     "desc": "Creamy white sauce pasta loaded with ham bits.",
     "sizes": [
         {"label": "Small", "desc": "", "price": 470},
         {"label": "Medium", "desc": "", "price": 635},
         {"label": "Large", "desc": "", "price": 820},
         {"label": "XL", "desc": "", "price": 1215}
     ]},
    {"id": 24, "name": "Tuna Carbonara", "cat": "pasta", "emoji": "🐟",
     "image": "/static/images/tuna-carbonara.jpg",
     "desc": "Creamy carbonara made with flaky tuna in white sauce.",
     "sizes": [
         {"label": "Small", "desc": "", "price": 495},
         {"label": "Medium", "desc": "", "price": 640},
         {"label": "Large", "desc": "", "price": 835},
         {"label": "XL", "desc": "", "price": 1225}
     ]},
    {"id": 25, "name": "Pansit Guisado", "cat": "pasta", "emoji": "🍜",
     "image": "/static/images/pansit-guisado.jpg",
     "desc": "Stir-fried egg noodles with vegetables, meat, and savory seasoning.",
     "sizes": [
         {"label": "Small", "desc": "", "price": 515},
         {"label": "Medium", "desc": "", "price": 730},
         {"label": "Large", "desc": "", "price": 1020},
         {"label": "XL", "desc": "", "price": 1340}
     ]},
    {"id": 26, "name": "Pansit Bihon Guisado", "cat": "pasta", "emoji": "🍜",
     "image": "/static/images/pansit-bihon.jpg",
     "desc": "Classic Filipino bihon with sotanghon noodles, veggies, and tender pork.",
     "sizes": [
         {"label": "Small", "desc": "", "price": 455},
         {"label": "Medium", "desc": "", "price": 655},
         {"label": "Large", "desc": "", "price": 885},
         {"label": "XL", "desc": "", "price": 1230}
     ]},
    {"id": 27, "name": "Bihon Guisado", "cat": "pasta", "emoji": "🍜",
     "image": "/static/images/bihon-guisado.jpg",
     "desc": "Light and flavorful stir-fried rice noodles with shrimp and vegetables.",
     "sizes": [
         {"label": "Small", "desc": "", "price": 455},
         {"label": "Medium", "desc": "", "price": 655},
         {"label": "Large", "desc": "", "price": 885},
         {"label": "XL", "desc": "", "price": 1230}
     ]},
    {"id": 28, "name": "Palabok", "cat": "pasta", "emoji": "🦐",
     "image": "/static/images/palabok.jpg",
     "desc": "Rice noodles with savory shrimp sauce topped with tinapa, chicharron, and eggs.",
     "sizes": [
         {"label": "Small", "desc": "", "price": 470},
         {"label": "Medium", "desc": "", "price": 690},
         {"label": "Large", "desc": "", "price": 935},
         {"label": "XL", "desc": "", "price": 1245}
     ]},
    {"id": 30, "name": "Ham & Cheese Empanada", "cat": "fried", "emoji": "🥟",
     "image": "/static/images/empanada.jpg",
     "desc": "Golden crispy empanada filled with savory ham and melted cheese.",
     "sizes": [
         {"label": "XSmall", "desc": "20 pcs", "price": 375},
         {"label": "Small", "desc": "30 pcs", "price": 545},
         {"label": "Medium", "desc": "40 pcs", "price": 715},
         {"label": "Large", "desc": "50 pcs", "price": 890}
     ]},
    {"id": 31, "name": "Chicken Pie", "cat": "fried", "emoji": "🥧",
     "image": "/static/images/chicken-pie.jpg",
     "desc": "Flaky pastry filled with creamy chicken filling. Crowd favorite!",
     "sizes": [
         {"label": "XSmall", "desc": "20 pcs", "price": 290},
         {"label": "Small", "desc": "30 pcs", "price": 420},
         {"label": "Medium", "desc": "40 pcs", "price": 550},
         {"label": "Large", "desc": "50 pcs", "price": 685}
     ]},
    {"id": 32, "name": "Fried Chicken", "cat": "fried", "emoji": "🍗",
     "image": "/static/images/fried-chicken.jpg",
     "desc": "Crispy golden fried chicken. Priced per piece — order as many as you need!",
     "sizes": [
         {"label": "Per Piece", "desc": "1 pc", "price": 40}
     ]},
    {"id": 33, "name": "Lumpiang Shanghai", "cat": "fried", "emoji": "🥢",
     "image": "/static/images/lumpiang-shanghai.jpg",
     "desc": "Crispy mini spring rolls filled with seasoned pork and vegetables.",
     "sizes": [
         {"label": "Small", "desc": "30 pcs", "price": 280},
         {"label": "Medium", "desc": "50 pcs", "price": 435},
         {"label": "Large", "desc": "75 pcs", "price": 635},
         {"label": "XL", "desc": "100 pcs", "price": 835}
     ]},
    {"id": 40, "name": "6-in-1 Combo", "cat": "combo", "emoji": "🎁",
     "image": "/static/images/combo-6in1.jpg",
     "desc": "Special combo available during Valentines, Nov 1, Christmas & New Year. Includes: Puto Cheese, Puto Pizza, Puto Flan, Kutsinta, Sapin-Sapin, Cheese Buchi.",
     "sizes": [
         {"label": "Special", "desc": "Limited Availability", "price": 455}
     ]},
    {"id": 41, "name": "4-in-1 Combo A", "cat": "combo", "emoji": "🧁",
     "image": "/static/images/combo-4in1-a.jpg",
     "desc": "Puto Cheese + Kutsinta + Sapin-Sapin + Cheese Buchi.",
     "sizes": [
         {"label": "Medium", "desc": "65 pcs", "price": 445},
         {"label": "Large", "desc": "130 pcs", "price": 850}
     ]},
    {"id": 42, "name": "4-in-1 Combo B", "cat": "combo", "emoji": "🧁",
     "image": "/static/images/combo-4in1-b.jpg",
     "desc": "Puto Cheese + Kutsinta + Sapin-Sapin + Milky Palitaw.",
     "sizes": [
         {"label": "Medium", "desc": "65 pcs", "price": 445},
         {"label": "Large", "desc": "130 pcs", "price": 850}
     ]},
    {"id": 43, "name": "4-in-1 Combo C", "cat": "combo", "emoji": "🧁",
     "image": "/static/images/combo-4in1-c.jpg",
     "desc": "Puto Cheese + Sapin-Sapin + Cheese Buchi + Milky Palitaw.",
     "sizes": [
         {"label": "Medium", "desc": "65 pcs", "price": 485},
         {"label": "Large", "desc": "130 pcs", "price": 925}
     ]},
    {"id": 44, "name": "4-in-1 Combo D", "cat": "combo", "emoji": "🧁",
     "image": "/static/images/combo-4in1-d.jpg",
     "desc": "Puto Cheese + Kutsinta + Cheese Buchi + Milky Palitaw.",
     "sizes": [
         {"label": "Medium", "desc": "65 pcs", "price": 460},
         {"label": "Large", "desc": "130 pcs", "price": 880}
     ]},
]

# Store orders in memory
orders = []
order_counter = 1

# ============================================
# ROUTES
# ============================================

@app.route('/')
def index():
    """Serve the main HTML page from templates folder"""
    return render_template('index.html')

@app.route('/api/menu', methods=['GET'])
def get_menu():
    """Return the full menu"""
    return jsonify(MENU)

@app.route('/api/menu/<int:item_id>', methods=['GET'])
def get_menu_item(item_id):
    """Return a single menu item by ID"""
    item = next((i for i in MENU if i['id'] == item_id), None)
    if item:
        return jsonify(item)
    return jsonify({'error': 'Item not found'}), 404

@app.route('/api/order', methods=['POST'])
def place_order():
    """Receive and store an order"""
    global order_counter
    
    data = request.get_json()
    
    # Validate required fields
    required = ['customer_name', 'contact', 'address', 'items', 'total']
    for field in required:
        if field not in data:
            return jsonify({'error': f'Missing required field: {field}'}), 400
    
    # Create order record
    order = {
        'order_id': order_counter,
        'timestamp': datetime.now().isoformat(),
        'customer_name': data['customer_name'],
        'contact': data['contact'],
        'address': data['address'],
        'notes': data.get('notes', ''),
        'items': data['items'],
        'total': data['total'],
        'status': 'pending'
    }
    
    orders.append(order)
    order_counter += 1
    
    # Print order to console
    print(f"\n{'='*50}")
    print(f"📝 NEW ORDER #{order['order_id']}")
    print(f"{'='*50}")
    print(f"👤 Customer: {order['customer_name']}")
    print(f"📞 Contact:  {order['contact']}")
    print(f"📍 Address:  {order['address']}")
    print(f"📝 Notes:    {order['notes']}")
    print(f"\n🛒 Items:")
    for item in order['items']:
        print(f"  - {item['name']} ({item['size']}) x{item['quantity']} = ₱{item['subtotal']}")
    print(f"\n💰 Total:    ₱{order['total']}")
    print(f"📊 Status:   {order['status']}")
    print(f"{'='*50}\n")
    
    return jsonify({
        'success': True,
        'order_id': order['order_id'],
        'message': 'Order placed successfully'
    }), 201

@app.route('/api/orders', methods=['GET'])
def get_orders():
    """Get all orders (admin endpoint)"""
    return jsonify(orders)

@app.route('/api/orders/<int:order_id>', methods=['GET'])
def get_order(order_id):
    """Get a specific order by ID"""
    order = next((o for o in orders if o['order_id'] == order_id), None)
    if order:
        return jsonify(order)
    return jsonify({'error': 'Order not found'}), 404

@app.route('/api/orders/<int:order_id>/status', methods=['PUT'])
def update_order_status(order_id):
    """Update order status"""
    order = next((o for o in orders if o['order_id'] == order_id), None)
    if not order:
        return jsonify({'error': 'Order not found'}), 404
    
    data = request.get_json()
    new_status = data.get('status')
    
    valid_statuses = ['pending', 'confirmed', 'preparing', 'ready', 'delivered', 'cancelled']
    if new_status not in valid_statuses:
        return jsonify({'error': f'Invalid status. Must be one of: {valid_statuses}'}), 400
    
    order['status'] = new_status
    return jsonify({
        'success': True,
        'order_id': order_id,
        'status': new_status
    })

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get order statistics"""
    total_orders = len(orders)
    total_revenue = sum(o['total'] for o in orders if o['status'] != 'cancelled')
    
    status_counts = {}
    for order in orders:
        status = order['status']
        status_counts[status] = status_counts.get(status, 0) + 1
    
    return jsonify({
        'total_orders': total_orders,
        'total_revenue': total_revenue,
        'status_counts': status_counts
    })

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'orders_count': len(orders)
    })

# ============================================
# RUN THE APP
# ============================================

if __name__ == '__main__':
    print("\n" + "="*50)
    print("🍽️  LUTONGBAHAY FOOD ORDERING SYSTEM")
    print("="*50)
    print(f"📦 Menu items loaded: {len(MENU)}")
    print(f"📁 Templates folder: templates/")
    print(f"📁 Static folder: static/images/")
    print(f"🚀 Server starting at http://127.0.0.1:5000")
    print("="*50)
    print("\n📋 Available endpoints:")
    print("  GET  /              - Main page")
    print("  GET  /api/menu      - Get all menu items")
    print("  GET  /api/menu/<id> - Get specific menu item")
    print("  POST /api/order     - Place an order")
    print("  GET  /api/orders    - Get all orders (admin)")
    print("  GET  /api/orders/<id> - Get specific order")
    print("  PUT  /api/orders/<id>/status - Update order status")
    print("  GET  /api/stats     - Get order statistics")
    print("  GET  /api/health    - Health check")
    print("\n" + "="*50 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)