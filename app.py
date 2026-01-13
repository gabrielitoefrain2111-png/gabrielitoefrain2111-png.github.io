from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
import json
import os
from models import db, User, Product, Order

app = Flask(__name__)
app.secret_key = 'clave_secreta'  # Cambia esto en producción
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'
db.init_app(app)

# Cargar datos iniciales desde JSON
with open('data/products.json') as f:
    products_data = json.load(f)
with open('data/users.json') as f:
    users_data = json.load(f)

# Inicializar la base de datos y datos iniciales
def initialize_database():
    with app.app_context():
        db.create_all()
        # Insertar productos iniciales si no existen
        if not Product.query.first():
            for p in products_data:
                db.session.add(Product(name=p['name'], description=p['description'], price=p['price'], stock=p['stock'], image=p['image']))
        # Insertar usuarios predefinidos si no existen
        if not User.query.first():
            for u in users_data:
                db.session.add(User(email=u['email'], password=u['password'], is_admin=u['is_admin']))
        db.session.commit()

# Rutas (igual que antes)
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/gallery')
def gallery():
    return render_template('gallery.html')

@app.route('/catalog')
def catalog():
    products = Product.query.all()
    return render_template('catalog.html', products=products)

@app.route('/cart')
def cart():
    if 'user' not in session:
        return redirect(url_for('login'))
    cart_items = session.get('cart', [])
    total = sum(item['price'] * item['quantity'] for item in cart_items)
    return render_template('cart.html', cart_items=cart_items, total=total)

@app.route('/add_to_cart/<int:product_id>', methods=['POST'])
def add_to_cart(product_id):
    product = Product.query.get(product_id)
    if product and product.stock > 0:
        cart = session.get('cart', [])
        for item in cart:
            if item['id'] == product_id:
                item['quantity'] += 1
                break
        else:
            cart.append({'id': product.id, 'name': product.name, 'price': product.price, 'quantity': 1})
        session['cart'] = cart
        flash('Producto añadido al carrito')
    return redirect(url_for('catalog'))

@app.route('/checkout', methods=['POST'])
def checkout():
    # Simulación de pago
    flash('Pago simulado exitoso. Pedido realizado.')
    # Crear pedido en DB
    user = User.query.filter_by(email=session['user']).first()
    cart = session.get('cart', [])
    for item in cart:
        order = Order(user_id=user.id, product_id=item['id'], quantity=item['quantity'], status='pendiente')
        db.session.add(order)
    db.session.commit()
    session['cart'] = []
    return redirect(url_for('cart'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        user = User.query.filter_by(email=email, password=password).first()
        if user:
            session['user'] = email
            session['is_admin'] = user.is_admin
            return redirect(url_for('index'))
        flash('Credenciales inválidas')
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))

@app.route('/register')
def register():
    return render_template('register.html')  # Solo informativo, no funcional

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/admin')
def admin():
    if 'is_admin' not in session or not session['is_admin']:
        return redirect(url_for('login'))
    return render_template('admin.html')

@app.route('/admin/orders')
def admin_orders():
    if 'is_admin' not in session or not session['is_admin']:
        return redirect(url_for('login'))
    orders = Order.query.all()
    return render_template('admin_orders.html', orders=orders)

@app.route('/admin/update_order/<int:order_id>', methods=['POST'])
def update_order(order_id):
    order = Order.query.get(order_id)
    order.status = request.form['status']
    db.session.commit()
    return redirect(url_for('admin_orders'))

@app.route('/admin/products')
def admin_products():
    if 'is_admin' not in session or not session['is_admin']:
        return redirect(url_for('login'))
    products = Product.query.all()
    return render_template('admin_products.html', products=products)

@app.route('/admin/add_product', methods=['POST'])
def add_product():
    name = request.form['name']
    description = request.form['description']
    price = float(request.form['price'])
    stock = int(request.form['stock'])
    image = request.form['image']
    db.session.add(Product(name=name, description=description, price=price, stock=stock, image=image))
    db.session.commit()
    return redirect(url_for('admin_products'))

if __name__ == '__main__':
    initialize_database()  # Inicializar DB aquí
    app.run(debug=True)
