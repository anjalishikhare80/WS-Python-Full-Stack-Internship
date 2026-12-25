
let products = [
    {
        id: 1,
        name: "Running Shoes",
        category: "Shoes",
        price: 1499,
        image: "images/product1.png"
    },
    {
        id: 2,
        name: "Stylish Handbag",
        category: "Bags",
        price: 999,
        image: "images/product2.png"
    },
    {
        id: 3,
        name: "Smart Watch",
        category: "Watches",
        price: 1999,
        image: "images/product3.png"
    },
    {
        id: 4,
        name: "Wireless Headphones",
        category: "Electronics",
        price: 1299,
        image: "images/product4.png"
    }
];

let cart = JSON.parse(localStorage.getItem("cart")) || [];

function displayProducts(productList) {
    let container = document.getElementById("productContainer");

    container.innerHTML = "";

    if (productList.length === 0) {
        container.textContent = "No products found.";
        return;
    }

    productList.forEach(function(product) {
        let card = document.createElement("div");
        card.className = "product-card";

        card.innerHTML = `
            <img src="${product.image}" alt="${product.name}">
            <h3>${product.name}</h3>
            <p>₹${product.price}</p>
            <button onclick="addToCart(${product.id})">Add to Cart</button>
        `;

        container.appendChild(card);
    });
}

function filterProducts(category) {
    let filtered;

    if (category === "All") {
        filtered = products;
    } else {
        filtered = products.filter(function(product) {
            return product.category === category;
        });
    }

    displayProducts(filtered);
    document.getElementById("searchInput").value = "";
}

function searchProducts() {
    let searchValue = document.getElementById("searchInput").value.toLowerCase();

    let filtered = products.filter(function(product) {
        return product.name.toLowerCase().includes(searchValue);
    });

    displayProducts(filtered);
}

function addToCart(id) {
    let product = products.find(function(item) {
        return item.id === id;
    });

    let existingItem = cart.find(function(item) {
        return item.id === id;
    });

    if (existingItem) {
        existingItem.quantity++;
    } else {
        cart.push({
            id: product.id,
            name: product.name,
            price: product.price,
            quantity: 1
        });
    }

    updateCart();
    alert(product.name + " added to cart!");
}

function updateCart() {
    localStorage.setItem("cart", JSON.stringify(cart));

    let count = cart.reduce(function(total, item) {
        return total + item.quantity;
    }, 0);

    document.getElementById("cartCount").textContent = count;

    displayCart();
}

function displayCart() {
    let cartItems = document.getElementById("cartItems");

    cartItems.innerHTML = "";

    if (cart.length === 0) {
        cartItems.textContent = "Your cart is empty.";
    }

    cart.forEach(function(item) {
        let div = document.createElement("div");
        div.className = "cart-item";

        div.innerHTML = `
            <h3>${item.name}</h3>
            <p>₹${item.price}</p>
            <div class="quantity-controls">
                <button onclick="changeQuantity(${item.id}, -1)">-</button>
                <span>${item.quantity}</span>
                <button onclick="changeQuantity(${item.id}, 1)">+</button>
            </div>
            <button class="remove-btn" onclick="removeFromCart(${item.id})">Remove</button>
        `;

        cartItems.appendChild(div);
    });

    let total = cart.reduce(function(sum, item) {
        return sum + item.price * item.quantity;
    }, 0);

    document.getElementById("cartTotal").textContent = total;
}

function changeQuantity(id, change) {
    let item = cart.find(function(product) {
        return product.id === id;
    });

    if (item) {
        item.quantity += change;

        if (item.quantity <= 0) {
            cart = cart.filter(function(product) {
                return product.id !== id;
            });
        }
    }

    updateCart();
}

function removeFromCart(id) {
    cart = cart.filter(function(item) {
        return item.id !== id;
    });

    updateCart();
}

function showCart() {
    document.getElementById("cartSection").scrollIntoView({
        behavior: "smooth"
    });
}

function checkout() {
    if (cart.length === 0) {
        alert("Your cart is empty. Please add products first.");
        return;
    }

    document.getElementById("checkoutSection").scrollIntoView({
        behavior: "smooth"
    });
}

document.getElementById("checkoutForm").addEventListener("submit", function(event) {
    event.preventDefault();

    if (cart.length === 0) {
        alert("Your cart is empty.");
        return;
    }

    let name = document.getElementById("customerName").value;
    let total = cart.reduce(function(sum, item) {
        return sum + item.price * item.quantity;
    }, 0);

    document.getElementById("orderMessage").textContent =
        "Thank you, " + name + "! Your order of ₹" + total + " has been placed successfully.";

    cart = [];
    updateCart();

    document.getElementById("checkoutForm").reset();
});

displayProducts(products);
updateCart();
