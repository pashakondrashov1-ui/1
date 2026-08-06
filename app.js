const PRODUCTS = [
  { id: 1, name: 'Straight Classic', icon: '👖', color: 'Синий', sizes: '28–36', price: 3990 },
  { id: 2, name: 'Slim Fit Black', icon: '👖', color: 'Чёрный', sizes: '28–34', price: 4290 },
  { id: 3, name: 'Baggy Loose', icon: '👖', color: 'Светло-синий', sizes: '30–38', price: 4590 },
  { id: 4, name: 'Skinny Grey', icon: '👖', color: 'Серый', sizes: '26–32', price: 3790 },
  { id: 5, name: 'Vintage Wash', icon: '👖', color: 'Голубой', sizes: '28–36', price: 4990 },
  { id: 6, name: 'Raw Denim Selvedge', icon: '👖', color: 'Тёмно-синий', sizes: '29–36', price: 6490 },
];

const CART_KEY = 'denim_cart';

function getCart() {
  try {
    return JSON.parse(localStorage.getItem(CART_KEY)) || [];
  } catch {
    return [];
  }
}

function saveCart(cart) {
  localStorage.setItem(CART_KEY, JSON.stringify(cart));
}

function formatPrice(n) {
  return n.toLocaleString('ru-RU') + ' ₽';
}

function addToCart(productId) {
  const cart = getCart();
  const existing = cart.find(i => i.id === productId);
  if (existing) {
    existing.qty += 1;
  } else {
    cart.push({ id: productId, qty: 1 });
  }
  saveCart(cart);
  renderCart();
  openCart();
}

function changeQty(productId, delta) {
  const cart = getCart();
  const item = cart.find(i => i.id === productId);
  if (!item) return;
  item.qty += delta;
  const newCart = item.qty <= 0 ? cart.filter(i => i.id !== productId) : cart;
  saveCart(newCart);
  renderCart();
}

function removeFromCart(productId) {
  const cart = getCart().filter(i => i.id !== productId);
  saveCart(cart);
  renderCart();
}

function cartTotal() {
  const cart = getCart();
  return cart.reduce((sum, item) => {
    const product = PRODUCTS.find(p => p.id === item.id);
    return sum + (product ? product.price * item.qty : 0);
  }, 0);
}

function cartCount() {
  return getCart().reduce((sum, item) => sum + item.qty, 0);
}

function renderProducts() {
  const grid = document.getElementById('productGrid');
  grid.innerHTML = PRODUCTS.map(p => `
    <div class="product-card">
      <div class="product-img">${p.icon}</div>
      <div class="product-info">
        <h3>${p.name}</h3>
        <div class="product-meta">${p.color} · Размеры ${p.sizes}</div>
        <div class="product-price">${formatPrice(p.price)}</div>
        <button class="add-to-cart" data-id="${p.id}">В корзину</button>
      </div>
    </div>
  `).join('');

  grid.querySelectorAll('.add-to-cart').forEach(btn => {
    btn.addEventListener('click', () => addToCart(Number(btn.dataset.id)));
  });
}

function renderCart() {
  const cart = getCart();
  const itemsEl = document.getElementById('cartItems');
  const countEl = document.getElementById('cartCount');
  const totalEl = document.getElementById('cartTotal');
  const checkoutBtn = document.getElementById('checkoutBtn');

  countEl.textContent = cartCount();

  if (cart.length === 0) {
    itemsEl.innerHTML = '<div class="empty-cart">Корзина пуста</div>';
    checkoutBtn.disabled = true;
  } else {
    itemsEl.innerHTML = cart.map(item => {
      const p = PRODUCTS.find(pr => pr.id === item.id);
      if (!p) return '';
      return `
        <div class="cart-item">
          <div class="cart-item-icon">${p.icon}</div>
          <div class="cart-item-info">
            <h4>${p.name}</h4>
            <div class="cart-item-meta">${formatPrice(p.price)} × ${item.qty}</div>
            <div class="qty-control">
              <button data-id="${p.id}" data-delta="-1">−</button>
              <span>${item.qty}</span>
              <button data-id="${p.id}" data-delta="1">+</button>
              <button class="remove-item" data-remove="${p.id}">Удалить</button>
            </div>
          </div>
        </div>
      `;
    }).join('');

    itemsEl.querySelectorAll('.qty-control button[data-delta]').forEach(btn => {
      btn.addEventListener('click', () => changeQty(Number(btn.dataset.id), Number(btn.dataset.delta)));
    });
    itemsEl.querySelectorAll('.remove-item').forEach(btn => {
      btn.addEventListener('click', () => removeFromCart(Number(btn.dataset.remove)));
    });
    checkoutBtn.disabled = false;
  }

  totalEl.textContent = formatPrice(cartTotal());
}

function openCart() {
  document.getElementById('cartDrawer').classList.add('open');
  document.getElementById('overlay').classList.add('visible');
}
function closeCart() {
  document.getElementById('cartDrawer').classList.remove('open');
  document.getElementById('overlay').classList.remove('visible');
}

function openCheckout() {
  const cart = getCart();
  if (cart.length === 0) return;
  const summary = document.getElementById('orderSummary');
  summary.innerHTML = cart.map(item => {
    const p = PRODUCTS.find(pr => pr.id === item.id);
    return `<div>${p.name} × ${item.qty} — <strong>${formatPrice(p.price * item.qty)}</strong></div>`;
  }).join('') + `<div style="margin-top:8px;">Итого: <strong>${formatPrice(cartTotal())}</strong></div>`;

  closeCart();
  document.getElementById('checkoutModal').classList.add('open');
  document.getElementById('checkoutOverlay').classList.add('visible');
}

function closeCheckout() {
  document.getElementById('checkoutModal').classList.remove('open');
  document.getElementById('checkoutOverlay').classList.remove('visible');
}

function openSuccess() {
  document.getElementById('successModal').classList.add('open');
  document.getElementById('successOverlay').classList.add('visible');
}
function closeSuccess() {
  document.getElementById('successModal').classList.remove('open');
  document.getElementById('successOverlay').classList.remove('visible');
}

document.addEventListener('DOMContentLoaded', () => {
  renderProducts();
  renderCart();

  document.getElementById('cartBtn').addEventListener('click', openCart);
  document.getElementById('closeCart').addEventListener('click', closeCart);
  document.getElementById('overlay').addEventListener('click', closeCart);

  document.getElementById('checkoutBtn').addEventListener('click', openCheckout);
  document.getElementById('closeCheckout').addEventListener('click', closeCheckout);
  document.getElementById('checkoutOverlay').addEventListener('click', closeCheckout);

  document.getElementById('checkoutForm').addEventListener('submit', (e) => {
    e.preventDefault();
    saveCart([]);
    renderCart();
    closeCheckout();
    e.target.reset();
    openSuccess();
  });

  document.getElementById('closeSuccess').addEventListener('click', closeSuccess);
  document.getElementById('successOverlay').addEventListener('click', closeSuccess);
  document.getElementById('successOkBtn').addEventListener('click', closeSuccess);
});
