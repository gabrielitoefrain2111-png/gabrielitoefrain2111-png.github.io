// Espera a que el DOM esté cargado antes de ejecutar
document.addEventListener('DOMContentLoaded', function() {
    // === FUNCIONALIDAD DEL MENÚ HAMBURGUESA (NUEVO) ===
    // Selecciona el botón hamburguesa y el menú
    const hamburger = document.getElementById('hamburger');
    const navMenu = document.getElementById('nav-menu');

    // Si existen (para compatibilidad), agrega el evento de clic
    if (hamburger && navMenu) {
        hamburger.addEventListener('click', function() {
            // Alterna la clase 'active' para mostrar/ocultar el menú
            navMenu.classList.toggle('active');
            // Agrega animación a las barras del hamburguesa (e.g., forma de 'X')
            hamburger.classList.toggle('active');
        });

        // Cierra el menú al hacer clic en un enlace (para móviles)
        document.querySelectorAll('.nav-link').forEach(link => {
            link.addEventListener('click', function() {
                navMenu.classList.remove('active');
                hamburger.classList.remove('active');
            });
        });
    }

    // === TU CÓDIGO ORIGINAL (MANTENIDO SIN CAMBIOS) ===
    // Confirmación antes de añadir al carrito
    const addToCartButtons = document.querySelectorAll('form[action*="add_to_cart"] button');
    addToCartButtons.forEach(button => {
        button.addEventListener('click', function(e) {
            if (!confirm('¿Añadir este producto al carrito?')) {
                e.preventDefault();
            }
        });
    });

    // Animación de fade-in para productos en catálogo
    const products = document.querySelectorAll('.product');
    products.forEach((product, index) => {
        product.style.opacity = '0';
        setTimeout(() => {
            product.style.transition = 'opacity 0.5s';
            product.style.opacity = '1';
        }, index * 100);
    });

    // Simulación de carga en checkout (opcional)
    const checkoutForm = document.querySelector('form[action*="checkout"]');
    if (checkoutForm) {
        checkoutForm.addEventListener('submit', function(e) {
            e.preventDefault();
            alert('Procesando pago simulado... ¡Pago exitoso!');
            this.submit();
        });
    }
});