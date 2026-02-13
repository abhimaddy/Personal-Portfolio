document.addEventListener("DOMContentLoaded", function () {

    console.log("✅ Main JS Loaded");

    /* ------------------ Global ------------------ */
    let isScrolling = false;

    /* ------------------ Alerts ------------------ */
    function showAlert(message, type = "success") {
        const alertBox = document.getElementById("alertBox");
        const alertMessage = document.getElementById("alertMessage");

        if (!alertBox || !alertMessage) return;

        alertMessage.textContent = message;
        alertBox.className =
            `fixed top-20 right-4 px-6 py-4 rounded-lg shadow-lg z-50 
            transition-transform duration-300 
            ${type === "success" ? "bg-green-500" : "bg-red-500"} 
            text-white`;

        alertBox.classList.remove("translate-x-full");

        setTimeout(() => {
            alertBox.classList.add("translate-x-full");
        }, 4000);
    }

    /* ------------------ Smooth Scroll ------------------ */
    function scrollToSection(sectionId) {
        const section = document.getElementById(sectionId);
        if (!section || isScrolling) return;

        isScrolling = true;
        section.scrollIntoView({ behavior: "smooth", block: "start" });

        setTimeout(() => isScrolling = false, 1000);
    }

    /* ------------------ Mobile Menu ------------------ */
    function toggleMobileMenu() {
        const menu = document.getElementById("mobile-menu");
        if (menu) menu.classList.toggle("hidden");
    }

    const mobileMenuBtn = document.getElementById("mobile-menu-btn");
    if (mobileMenuBtn) {
        mobileMenuBtn.addEventListener("click", toggleMobileMenu);
    }

    /* ------------------ Navbar Scroll ------------------ */
    let navbarTimeout;
    window.addEventListener("scroll", function () {
        if (navbarTimeout) clearTimeout(navbarTimeout);

        navbarTimeout = setTimeout(() => {
            const navbar = document.getElementById("navbar");
            if (!navbar) return;

            if (window.scrollY > 100) {
                navbar.classList.add("navbar-blur", "py-2");
                navbar.classList.remove("py-4");
            } else {
                navbar.classList.remove("navbar-blur", "py-2");
                navbar.classList.add("py-4");
            }
        }, 5);
    });

    /* ------------------ Fade In ------------------ */
    function revealOnScroll() {
        document.querySelectorAll(".fade-in").forEach(el => {
            if (el.getBoundingClientRect().top < window.innerHeight - 150) {
                el.classList.add("visible");
            }
        });
    }

    /* ------------------ Skill Bars ------------------ */
    function animateSkillBars() {
        const skillsSection = document.getElementById("skills");
        if (!skillsSection) return;

        if (skillsSection.getBoundingClientRect().top < window.innerHeight - 200) {
            document.querySelectorAll(".skill-bar").forEach(bar => {
                bar.classList.add("animate");
            });
        }
    }

    /* ------------------ Scroll Events ------------------ */
    let scrollTimeout;
    window.addEventListener("scroll", function () {
        if (scrollTimeout) clearTimeout(scrollTimeout);

        scrollTimeout = setTimeout(() => {
            revealOnScroll();
            animateSkillBars();
        }, 10);
    });

    /* ------------------ Contact Form ------------------ */
    const contactForm = document.getElementById("contactForm");
    if (contactForm) {
        contactForm.addEventListener("submit", function () {
            // e.preventDefault();
            showAlert("Message sent successfully!");
            // this.reset();
        });
    }

    /* ------------------ Anchor Scroll ------------------ */
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener("click", function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute("href"));
            if (target) scrollToSection(target.id);
        });
    });

    /* ------------------ Card Hover ------------------ */
    document.querySelectorAll(".card-hover").forEach(card => {
        card.addEventListener("mouseenter", () => {
            card.style.transform = "translateY(-10px) scale(1.02)";
        });
        card.addEventListener("mouseleave", () => {
            card.style.transform = "translateY(0) scale(1)";
        });
    });

    /* ------------------ Typing Effect ------------------ */
    const typingElement = document.querySelector(".typing-animation");
    if (typingElement) {
        setTimeout(() => {
            typingElement.style.borderRight = "none";
        }, 4000);
    }

    /* ------------------ Init ------------------ */
    revealOnScroll();
    animateSkillBars();

    console.log("🚀 Portfolio ready");

});
