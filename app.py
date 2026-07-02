from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# ⬇️ ဒီနေရာမှာ လမ်းကြောင်း (Path) ပြောင်းထားတဲ့ PRODUCTS List ကို ထည့်ရပါမယ် ⬇️
PRODUCTS = [
    {"id": 1, "name": "Black T-Shirt", "price": 10000, "image": "/static/images/tshirt.jpg"},
    {"id": 2, "name": "White Sneakers", "price": 50000, "image": "/static/images/shoe.jpg"}, # သင့်ဖိုင်နာမည် shoe.jpg အတိုင်း ပြင်ထားပါတယ်
    {"id": 3, "name": "Classic Watch", "price": 30000, "image": "/static/images/watch.jpg"},
    {"id": 4, "name": "Headphones", "price": 40000, "image": "/static/images/headphones.jpg"},
    {"id": 5, "name": "Backpack", "price": 35000, "image": "/static/images/backpack.jpg"},
    {"id": 6, "name": "Sunglasses", "price": 15000, "image": "/static/images/sunglasses.jpg"},
]

# Shopping cart ပြုလုပ်ရန် (မပြောင်းလဲဘဲ ဒီအတိုင်းထားပါ)
cart = {1: 1, 2: 1, 3: 1}

@app.route('/')
def index():
    cart_count = sum(cart.values())
    return render_template('index.html', products=PRODUCTS, cart_count=cart_count)

@app.route('/cart')
def view_cart():
    cart_items = []
    subtotal = 0
    for prod_id, quantity in cart.items():
        product = next((p for p in PRODUCTS if p['id'] == prod_id), None)
        if product:
            total_item_price = product['price'] * quantity
            subtotal += total_item_price
            cart_items.append({
                'id': product['id'],
                'name': product['name'],
                'price': product['price'],
                'quantity': quantity,
                'total_price': total_item_price
            })
            
    shipping =0 # 5000 if subtotal > 0 else 0
    grand_total = subtotal + shipping
    cart_count = sum(cart.values())
    
    return render_template('cart.html', 
                           cart_items=cart_items, 
                           subtotal=subtotal, 
                           shipping=shipping, 
                           grand_total=grand_total,
                           cart_count=cart_count)

@app.route('/add/<int:product_id>')
def add_to_cart(product_id):
    if product_id in cart:
        cart[product_id] += 1
    else:
        cart[product_id] = 1
    return redirect(url_for('index'))

@app.route('/remove/<int:product_id>')
def remove_from_cart(product_id):
    if product_id in cart:
        del cart[product_id]
    return redirect(url_for('view_cart'))

@app.route('/contact')
def contact():
    # Cart count ကို navbar မှာ ပြချင်လို့ ထည့်ပေးထားတာပါ
    cart_count = sum(cart.values())
    return render_template('contact.html', cart_count=cart_count)

@app.route('/about')
def about():
    # Cart count ကို navbar မှာ ပြချင်လို့ ထည့်ပေးထားတာပါ
    cart_count = sum(cart.values())
    return render_template('about.html', cart_count=cart_count)

if __name__ == '__main__':
    app.run(debug=True)