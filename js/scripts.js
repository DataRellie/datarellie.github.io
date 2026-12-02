/*!
* Start Bootstrap - Scrolling Nav v5.0.6 (https://startbootstrap.com/template/scrolling-nav)
* Copyright 2013-2023 Start Bootstrap
* Licensed under MIT (https://github.com/StartBootstrap/startbootstrap-scrolling-nav/blob/master/LICENSE)
*/
//
// Scripts
// 

window.addEventListener('DOMContentLoaded', event => {

    // Activate Bootstrap scrollspy on the main nav element
    const mainNav = document.body.querySelector('#mainNav');
    if (mainNav) {
        new bootstrap.ScrollSpy(document.body, {
            target: '#mainNav',
            rootMargin: '0px 0px -40%',
        });
    };

    // Collapse responsive navbar when toggler is visible
    const navbarToggler = document.body.querySelector('.navbar-toggler');
    const responsiveNavItems = [].slice.call(
        document.querySelectorAll('#navbarResponsive .nav-link')
    );
    responsiveNavItems.map(function (responsiveNavItem) {
        responsiveNavItem.addEventListener('click', () => {
            if (window.getComputedStyle(navbarToggler).display !== 'none') {
                navbarToggler.click();
            }
        });
    });

    // Solid navbar once the page scrolls past the top of the hero
    const updateNav = () => {
        mainNav.classList.toggle('is-scrolled', window.scrollY > 24);
    };
    updateNav();
    window.addEventListener('scroll', updateNav, { passive: true });

    // Solid navbar while the mobile menu is open
    const navCollapse = document.getElementById('navbarResponsive');
    navCollapse.addEventListener('show.bs.collapse', () => mainNav.classList.add('is-open'));
    navCollapse.addEventListener('hidden.bs.collapse', () => mainNav.classList.remove('is-open'));

    // Close the language menu on a click outside it or on Escape
    const langs = document.querySelector('.langs');
    if (langs) {
        // Remember the visitor's choice: the home page then stops following
        // the browser language (see the redirect script in _i18n/build.py)
        langs.querySelectorAll('.langs__link').forEach((link) => {
            link.addEventListener('click', () => {
                try { localStorage.setItem('lang', link.getAttribute('lang')); } catch (e) {}
            });
        });
        document.addEventListener('click', (e) => {
            if (langs.open && !langs.contains(e.target)) langs.open = false;
        });
        document.addEventListener('keydown', (e) => {
            if (e.key === 'Escape' && langs.open) {
                langs.open = false;
                langs.querySelector('summary').focus();
            }
        });
    }

    document.getElementById("year").textContent = new Date().getFullYear();
});
