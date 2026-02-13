// =============================================
// BROTHER BARBER CREIL - MAIN JAVASCRIPT
// 3D Animations, Effects & Interactions
// =============================================

// ============================================
// THREE.JS 3D BACKGROUND ANIMATION
// ============================================

class BarberBackground3D {
    constructor(canvasId = 'bg-canvas') {
        this.canvas = document.getElementById(canvasId);
        if (!this.canvas) return;

        this.scene = null;
        this.camera = null;
        this.renderer = null;
        this.particles = null;
        this.scissors = [];
        this.combs = [];
        this.mouseX = 0;
        this.mouseY = 0;
        this.clock = null;

        this.init();
    }

    init() {
        // Scene
        this.scene = new THREE.Scene();
        this.scene.fog = new THREE.FogExp2(0x0d0d0d, 0.05);

        // Camera
        this.camera = new THREE.PerspectiveCamera(
            75,
            window.innerWidth / window.innerHeight,
            0.1,
            1000
        );
        this.camera.position.z = 5;

        // Renderer
        this.renderer = new THREE.WebGLRenderer({
            canvas: this.canvas,
            alpha: true,
            antialias: true
        });
        this.renderer.setSize(window.innerWidth, window.innerHeight);
        this.renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));

        // Clock for animations
        this.clock = new THREE.Clock();

        // Create elements
        this.createParticles();
        this.createFloatingObjects();
        this.createLights();

        // Events
        this.bindEvents();

        // Start animation
        this.animate();
    }

    createParticles() {
        // Red particles
        const particlesGeometry = new THREE.BufferGeometry();
        const particlesCount = 500;
        const posArray = new Float32Array(particlesCount * 3);
        const colorsArray = new Float32Array(particlesCount * 3);

        const colors = [
            { r: 0.77, g: 0.12, b: 0.23 }, // Red
            { r: 0.83, g: 0.64, b: 0.22 }, // Gold
            { r: 0.10, g: 0.21, b: 0.36 }, // Blue
            { r: 1.0, g: 1.0, b: 1.0 }     // White
        ];

        for (let i = 0; i < particlesCount * 3; i += 3) {
            // Position
            posArray[i] = (Math.random() - 0.5) * 20;
            posArray[i + 1] = (Math.random() - 0.5) * 20;
            posArray[i + 2] = (Math.random() - 0.5) * 20;

            // Color
            const color = colors[Math.floor(Math.random() * colors.length)];
            colorsArray[i] = color.r;
            colorsArray[i + 1] = color.g;
            colorsArray[i + 2] = color.b;
        }

        particlesGeometry.setAttribute('position', new THREE.BufferAttribute(posArray, 3));
        particlesGeometry.setAttribute('color', new THREE.BufferAttribute(colorsArray, 3));

        const particlesMaterial = new THREE.PointsMaterial({
            size: 0.05,
            vertexColors: true,
            transparent: true,
            opacity: 0.8,
            blending: THREE.AdditiveBlending
        });

        this.particles = new THREE.Points(particlesGeometry, particlesMaterial);
        this.scene.add(this.particles);

        // Secondary particles (smaller, more numerous)
        const smallParticlesGeometry = new THREE.BufferGeometry();
        const smallParticlesCount = 1000;
        const smallPosArray = new Float32Array(smallParticlesCount * 3);

        for (let i = 0; i < smallParticlesCount * 3; i++) {
            smallPosArray[i] = (Math.random() - 0.5) * 30;
        }

        smallParticlesGeometry.setAttribute('position', new THREE.BufferAttribute(smallPosArray, 3));

        const smallParticlesMaterial = new THREE.PointsMaterial({
            size: 0.02,
            color: 0xffffff,
            transparent: true,
            opacity: 0.3
        });

        this.smallParticles = new THREE.Points(smallParticlesGeometry, smallParticlesMaterial);
        this.scene.add(this.smallParticles);
    }

    createFloatingObjects() {
        // Create floating geometric shapes representing barbershop elements
        const geometries = [
            new THREE.TorusGeometry(0.3, 0.1, 16, 100), // Ring (like scissors handle)
            new THREE.CylinderGeometry(0.05, 0.05, 1, 32), // Comb teeth
            new THREE.OctahedronGeometry(0.2), // Diamond shape
            new THREE.TetrahedronGeometry(0.2), // Pyramid
        ];

        const materials = [
            new THREE.MeshPhongMaterial({ 
                color: 0xc41e3a, 
                transparent: true, 
                opacity: 0.7,
                shininess: 100
            }),
            new THREE.MeshPhongMaterial({ 
                color: 0xd4a437, 
                transparent: true, 
                opacity: 0.7,
                shininess: 100
            }),
            new THREE.MeshPhongMaterial({ 
                color: 0x1a365d, 
                transparent: true, 
                opacity: 0.7,
                shininess: 100
            }),
            new THREE.MeshPhongMaterial({ 
                color: 0xffffff, 
                transparent: true, 
                opacity: 0.5,
                shininess: 100
            })
        ];

        // Create floating objects
        for (let i = 0; i < 20; i++) {
            const geometry = geometries[Math.floor(Math.random() * geometries.length)];
            const material = materials[Math.floor(Math.random() * materials.length)];
            const mesh = new THREE.Mesh(geometry, material);

            mesh.position.x = (Math.random() - 0.5) * 15;
            mesh.position.y = (Math.random() - 0.5) * 15;
            mesh.position.z = (Math.random() - 0.5) * 10 - 5;

            mesh.rotation.x = Math.random() * Math.PI;
            mesh.rotation.y = Math.random() * Math.PI;

            mesh.userData = {
                rotationSpeed: {
                    x: (Math.random() - 0.5) * 0.02,
                    y: (Math.random() - 0.5) * 0.02,
                    z: (Math.random() - 0.5) * 0.02
                },
                floatSpeed: Math.random() * 0.5 + 0.5,
                floatOffset: Math.random() * Math.PI * 2
            };

            this.scissors.push(mesh);
            this.scene.add(mesh);
        }

        // Create barber pole stripes effect
        this.createBarberPoleEffect();
    }

    createBarberPoleEffect() {
        // Create a rotating helix to simulate barber pole
        const curve = new THREE.CatmullRomCurve3([
            new THREE.Vector3(-8, -5, -10),
            new THREE.Vector3(-7, 0, -10),
            new THREE.Vector3(-8, 5, -10)
        ]);

        const tubeGeometry = new THREE.TubeGeometry(curve, 64, 0.1, 8, false);
        
        // Red stripe
        const redMaterial = new THREE.MeshBasicMaterial({ 
            color: 0xc41e3a, 
            transparent: true, 
            opacity: 0.3 
        });
        const redTube = new THREE.Mesh(tubeGeometry, redMaterial);
        this.scene.add(redTube);

        // Blue stripe (offset)
        const blueTube = redTube.clone();
        blueTube.material = new THREE.MeshBasicMaterial({ 
            color: 0x1a365d, 
            transparent: true, 
            opacity: 0.3 
        });
        blueTube.position.x += 0.3;
        this.scene.add(blueTube);

        // Right side
        const rightRed = redTube.clone();
        rightRed.position.x = 16;
        this.scene.add(rightRed);

        const rightBlue = blueTube.clone();
        rightBlue.position.x = 16;
        this.scene.add(rightBlue);
    }

    createLights() {
        // Ambient light
        const ambientLight = new THREE.AmbientLight(0xffffff, 0.3);
        this.scene.add(ambientLight);

        // Red point light
        const redLight = new THREE.PointLight(0xc41e3a, 1, 20);
        redLight.position.set(-5, 5, 5);
        this.scene.add(redLight);

        // Blue point light
        const blueLight = new THREE.PointLight(0x1a365d, 1, 20);
        blueLight.position.set(5, -5, 5);
        this.scene.add(blueLight);

        // Gold point light
        const goldLight = new THREE.PointLight(0xd4a437, 0.5, 15);
        goldLight.position.set(0, 0, 10);
        this.scene.add(goldLight);

        // Moving spotlight
        this.spotlight = new THREE.SpotLight(0xffffff, 0.5);
        this.spotlight.position.set(0, 10, 10);
        this.spotlight.angle = Math.PI / 6;
        this.spotlight.penumbra = 0.5;
        this.scene.add(this.spotlight);
    }

    bindEvents() {
        // Mouse movement
        document.addEventListener('mousemove', (e) => {
            this.mouseX = (e.clientX / window.innerWidth) * 2 - 1;
            this.mouseY = -(e.clientY / window.innerHeight) * 2 + 1;
        });

        // Touch movement for mobile
        document.addEventListener('touchmove', (e) => {
            if (e.touches.length > 0) {
                this.mouseX = (e.touches[0].clientX / window.innerWidth) * 2 - 1;
                this.mouseY = -(e.touches[0].clientY / window.innerHeight) * 2 + 1;
            }
        });

        // Window resize
        window.addEventListener('resize', () => this.onResize());

        // Scroll effect
        window.addEventListener('scroll', () => this.onScroll());
    }

    onResize() {
        this.camera.aspect = window.innerWidth / window.innerHeight;
        this.camera.updateProjectionMatrix();
        this.renderer.setSize(window.innerWidth, window.innerHeight);
    }

    onScroll() {
        const scrollY = window.scrollY;
        const maxScroll = document.body.scrollHeight - window.innerHeight;
        const scrollProgress = scrollY / maxScroll;

        // Rotate particles based on scroll
        if (this.particles) {
            this.particles.rotation.y = scrollProgress * Math.PI * 2;
        }
    }

    animate() {
        requestAnimationFrame(() => this.animate());

        const elapsedTime = this.clock.getElapsedTime();

        // Rotate main particles
        if (this.particles) {
            this.particles.rotation.y += 0.0005;
            this.particles.rotation.x += 0.0002;
        }

        // Rotate small particles (opposite direction)
        if (this.smallParticles) {
            this.smallParticles.rotation.y -= 0.0003;
            this.smallParticles.rotation.z += 0.0001;
        }

        // Animate floating objects
        this.scissors.forEach((mesh, index) => {
            mesh.rotation.x += mesh.userData.rotationSpeed.x;
            mesh.rotation.y += mesh.userData.rotationSpeed.y;
            mesh.rotation.z += mesh.userData.rotationSpeed.z;

            // Float up and down
            mesh.position.y += Math.sin(elapsedTime * mesh.userData.floatSpeed + mesh.userData.floatOffset) * 0.002;
        });

        // Camera follows mouse slightly
        this.camera.position.x += (this.mouseX * 0.5 - this.camera.position.x) * 0.02;
        this.camera.position.y += (this.mouseY * 0.5 - this.camera.position.y) * 0.02;
        this.camera.lookAt(this.scene.position);

        // Move spotlight
        if (this.spotlight) {
            this.spotlight.position.x = Math.sin(elapsedTime * 0.5) * 5;
            this.spotlight.position.z = Math.cos(elapsedTime * 0.5) * 5 + 10;
        }

        this.renderer.render(this.scene, this.camera);
    }
}

// ============================================
// SCROLL REVEAL ANIMATIONS
// ============================================

class ScrollReveal {
    constructor() {
        this.elements = document.querySelectorAll('.reveal');
        this.init();
    }

    init() {
        this.observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('active');
                    
                    // Add stagger effect to children if any
                    const children = entry.target.querySelectorAll('.reveal-child');
                    children.forEach((child, index) => {
                        setTimeout(() => {
                            child.classList.add('active');
                        }, index * 100);
                    });
                }
            });
        }, {
            threshold: 0.1,
            rootMargin: '0px 0px -50px 0px'
        });

        this.elements.forEach(el => this.observer.observe(el));
    }
}

// ============================================
// PARALLAX EFFECTS
// ============================================

class ParallaxEffect {
    constructor() {
        this.elements = document.querySelectorAll('[data-parallax]');
        this.init();
    }

    init() {
        if (this.elements.length === 0) return;

        window.addEventListener('scroll', () => this.onScroll());
        this.onScroll(); // Initial position
    }

    onScroll() {
        const scrollY = window.scrollY;

        this.elements.forEach(el => {
            const speed = parseFloat(el.dataset.parallax) || 0.5;
            const offset = scrollY * speed;
            el.style.transform = `translateY(${offset}px)`;
        });
    }
}

// ============================================
// MAGNETIC BUTTONS
// ============================================

class MagneticButtons {
    constructor() {
        this.buttons = document.querySelectorAll('.magnetic-btn, .cta-button');
        this.init();
    }

    init() {
        this.buttons.forEach(btn => {
            btn.addEventListener('mousemove', (e) => this.onMouseMove(e, btn));
            btn.addEventListener('mouseleave', (e) => this.onMouseLeave(e, btn));
        });
    }

    onMouseMove(e, btn) {
        const rect = btn.getBoundingClientRect();
        const x = e.clientX - rect.left - rect.width / 2;
        const y = e.clientY - rect.top - rect.height / 2;

        btn.style.transform = `translate(${x * 0.2}px, ${y * 0.2}px)`;
    }

    onMouseLeave(e, btn) {
        btn.style.transform = 'translate(0, 0)';
    }
}

// ============================================
// CURSOR EFFECTS
// ============================================

class CustomCursor {
    constructor() {
        this.cursor = null;
        this.cursorDot = null;
        this.init();
    }

    init() {
        // Only on desktop
        if (window.innerWidth < 1024) return;

        // Create cursor elements
        this.cursor = document.createElement('div');
        this.cursor.className = 'custom-cursor';
        this.cursor.innerHTML = '<div class="cursor-dot"></div><div class="cursor-ring"></div>';
        document.body.appendChild(this.cursor);

        // Add styles
        const style = document.createElement('style');
        style.textContent = `
            .custom-cursor {
                position: fixed;
                top: 0;
                left: 0;
                pointer-events: none;
                z-index: 99999;
                mix-blend-mode: difference;
            }
            .cursor-dot {
                position: absolute;
                width: 8px;
                height: 8px;
                background: #c41e3a;
                border-radius: 50%;
                transform: translate(-50%, -50%);
                transition: transform 0.1s ease;
            }
            .cursor-ring {
                position: absolute;
                width: 40px;
                height: 40px;
                border: 2px solid #c41e3a;
                border-radius: 50%;
                transform: translate(-50%, -50%);
                transition: all 0.15s ease;
                opacity: 0.5;
            }
            .custom-cursor.hover .cursor-ring {
                transform: translate(-50%, -50%) scale(1.5);
                opacity: 1;
                border-color: #d4a437;
            }
            .custom-cursor.hover .cursor-dot {
                transform: translate(-50%, -50%) scale(0.5);
                background: #d4a437;
            }
            .custom-cursor.click .cursor-ring {
                transform: translate(-50%, -50%) scale(0.8);
            }
        `;
        document.head.appendChild(style);

        // Events
        document.addEventListener('mousemove', (e) => this.onMouseMove(e));

        // Hover effects
        const interactiveElements = document.querySelectorAll('a, button, .service-card, .product-card, .barber-card');
        interactiveElements.forEach(el => {
            el.addEventListener('mouseenter', () => this.cursor.classList.add('hover'));
            el.addEventListener('mouseleave', () => this.cursor.classList.remove('hover'));
        });

        // Click effect
        document.addEventListener('mousedown', () => this.cursor.classList.add('click'));
        document.addEventListener('mouseup', () => this.cursor.classList.remove('click'));
    }

    onMouseMove(e) {
        if (!this.cursor) return;
        this.cursor.style.left = e.clientX + 'px';
        this.cursor.style.top = e.clientY + 'px';
    }
}

// ============================================
// TEXT ANIMATIONS
// ============================================

class TextAnimations {
    constructor() {
        this.init();
    }

    init() {
        // Typing effect for hero title
        this.animateHeroTitle();

        // Counter animation for stats
        this.animateCounters();
    }

    animateHeroTitle() {
        const heroTitle = document.querySelector('.hero-title');
        if (!heroTitle) return;

        // Already animated via CSS
    }

    animateCounters() {
        const counters = document.querySelectorAll('.stat-value[data-count]');
        
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    this.countUp(entry.target);
                    observer.unobserve(entry.target);
                }
            });
        }, { threshold: 0.5 });

        counters.forEach(counter => observer.observe(counter));
    }

    countUp(element) {
        const target = parseInt(element.dataset.count);
        const duration = 2000;
        const increment = target / (duration / 16);
        let current = 0;

        const timer = setInterval(() => {
            current += increment;
            if (current >= target) {
                element.textContent = target;
                clearInterval(timer);
            } else {
                element.textContent = Math.floor(current);
            }
        }, 16);
    }
}

// ============================================
// SMOOTH SCROLL
// ============================================

class SmoothScroll {
    constructor() {
        this.init();
    }

    init() {
        document.querySelectorAll('a[href^="#"]').forEach(anchor => {
            anchor.addEventListener('click', (e) => {
                e.preventDefault();
                const target = document.querySelector(anchor.getAttribute('href'));
                if (target) {
                    target.scrollIntoView({
                        behavior: 'smooth',
                        block: 'start'
                    });
                }
            });
        });
    }
}

// ============================================
// NAVBAR EFFECTS
// ============================================

class NavbarEffects {
    constructor() {
        this.navbar = document.querySelector('.navbar');
        this.lastScroll = 0;
        this.init();
    }

    init() {
        if (!this.navbar) return;

        window.addEventListener('scroll', () => this.onScroll());
    }

    onScroll() {
        const currentScroll = window.scrollY;

        // Add scrolled class
        if (currentScroll > 100) {
            this.navbar.classList.add('scrolled');
        } else {
            this.navbar.classList.remove('scrolled');
        }

        // Hide/show on scroll direction (optional)
        if (currentScroll > this.lastScroll && currentScroll > 200) {
            // Scrolling down
            // this.navbar.style.transform = 'translateY(-100%)';
        } else {
            // Scrolling up
            // this.navbar.style.transform = 'translateY(0)';
        }

        this.lastScroll = currentScroll;
    }
}

// ============================================
// LOADER
// ============================================

class Loader {
    constructor() {
        this.loader = document.getElementById('loader');
        this.init();
    }

    init() {
        if (!this.loader) return;

        // Hide loader after page load
        window.addEventListener('load', () => {
            setTimeout(() => {
                this.hide();
            }, 1500);
        });

        // Fallback: hide after 3 seconds
        setTimeout(() => {
            this.hide();
        }, 3000);
    }

    hide() {
        if (this.loader) {
            this.loader.classList.add('hidden');
        }
    }

    show() {
        if (this.loader) {
            this.loader.classList.remove('hidden');
        }
    }
}

// ============================================
// TOAST NOTIFICATIONS
// ============================================

class Toast {
    static show(message, type = 'info', duration = 3000) {
        const toast = document.createElement('div');
        toast.className = `toast toast-${type}`;
        toast.innerHTML = `
            <span class="toast-icon">${type === 'success' ? '✓' : type === 'error' ? '✕' : 'ℹ'}</span>
            <span class="toast-message">${message}</span>
        `;

        // Add styles if not exists
        if (!document.getElementById('toast-styles')) {
            const style = document.createElement('style');
            style.id = 'toast-styles';
            style.textContent = `
                .toast {
                    position: fixed;
                    bottom: 30px;
                    right: 30px;
                    padding: 1rem 2rem;
                    background: #1a1a1a;
                    border-left: 4px solid #c41e3a;
                    color: white;
                    font-family: 'Oswald', sans-serif;
                    letter-spacing: 1px;
                    display: flex;
                    align-items: center;
                    gap: 0.5rem;
                    z-index: 99999;
                    animation: toastIn 0.3s ease;
                    box-shadow: 0 10px 40px rgba(0,0,0,0.5);
                }
                .toast-success { border-color: #00c853; }
                .toast-error { border-color: #ff5252; }
                .toast-icon { font-size: 1.2rem; }
                .toast-success .toast-icon { color: #00c853; }
                .toast-error .toast-icon { color: #ff5252; }
                @keyframes toastIn {
                    from { transform: translateX(100%); opacity: 0; }
                    to { transform: translateX(0); opacity: 1; }
                }
                @keyframes toastOut {
                    from { transform: translateX(0); opacity: 1; }
                    to { transform: translateX(100%); opacity: 0; }
                }
            `;
            document.head.appendChild(style);
        }

        document.body.appendChild(toast);

        // Remove after duration
        setTimeout(() => {
            toast.style.animation = 'toastOut 0.3s ease forwards';
            setTimeout(() => toast.remove(), 300);
        }, duration);
    }
}

// ============================================
// IMAGE LAZY LOADING
// ============================================

class LazyLoad {
    constructor() {
        this.images = document.querySelectorAll('img[data-src]');
        this.init();
    }

    init() {
        if ('IntersectionObserver' in window) {
            const observer = new IntersectionObserver((entries) => {
                entries.forEach(entry => {
                    if (entry.isIntersecting) {
                        this.loadImage(entry.target);
                        observer.unobserve(entry.target);
                    }
                });
            }, { rootMargin: '50px' });

            this.images.forEach(img => observer.observe(img));
        } else {
            // Fallback for older browsers
            this.images.forEach(img => this.loadImage(img));
        }
    }

    loadImage(img) {
        img.src = img.dataset.src;
        img.classList.add('loaded');
    }
}

// ============================================
// FORM VALIDATION
// ============================================

class FormValidation {
    static validateEmail(email) {
        const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        return re.test(email);
    }

    static validatePhone(phone) {
        const re = /^[\d\s\-\+\(\)]{10,}$/;
        return re.test(phone);
    }

    static validateRequired(value) {
        return value.trim() !== '';
    }

    static validateCreditCard(number) {
        const cleaned = number.replace(/\s/g, '');
        return /^\d{16}$/.test(cleaned);
    }

    static validateCVV(cvv) {
        return /^\d{3,4}$/.test(cvv);
    }

    static validateExpiry(expiry) {
        if (!/^\d{2}\/\d{2}$/.test(expiry)) return false;
        
        const [month, year] = expiry.split('/').map(Number);
        const now = new Date();
        const currentYear = now.getFullYear() % 100;
        const currentMonth = now.getMonth() + 1;

        if (month < 1 || month > 12) return false;
        if (year < currentYear) return false;
        if (year === currentYear && month < currentMonth) return false;

        return true;
    }
}

// ============================================
// INITIALIZE EVERYTHING
// ============================================

document.addEventListener('DOMContentLoaded', () => {
    console.log('🚀 Brother Barber Creil - Initializing...');

    // Initialize 3D Background
    const bg3D = new BarberBackground3D('bg-canvas');

    // Initialize scroll reveal
    const scrollReveal = new ScrollReveal();

    // Initialize parallax
    const parallax = new ParallaxEffect();

    // Initialize magnetic buttons
    const magneticButtons = new MagneticButtons();

    // Initialize custom cursor (desktop only)
    const customCursor = new CustomCursor();

    // Initialize text animations
    const textAnimations = new TextAnimations();

    // Initialize smooth scroll
    const smoothScroll = new SmoothScroll();

    // Initialize navbar effects
    const navbarEffects = new NavbarEffects();

    // Initialize loader
    const loader = new Loader();

    // Initialize lazy loading
    const lazyLoad = new LazyLoad();

    console.log('✅ Brother Barber Creil - Ready!');
});

// Export for use in other scripts
window.BrotherBarber = {
    BarberBackground3D,
    ScrollReveal,
    ParallaxEffect,
    MagneticButtons,
    CustomCursor,
    TextAnimations,
    SmoothScroll,
    NavbarEffects,
    Loader,
    Toast,
    LazyLoad,
    FormValidation
};
