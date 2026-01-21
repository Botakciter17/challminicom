document.addEventListener('DOMContentLoaded', () => {
    // Simple script for any dynamic interactions
    console.log('Website loaded successfully!');

    // You can add more interactive features here as needed
    const hamburger = document.querySelector('.hamburger');
    if (hamburger) {
        hamburger.addEventListener('click', () => {
            const navLinks = document.querySelector('.nav-links');
            navLinks.style.display = navLinks.style.display === 'flex' ? 'none' : 'flex';
        });
    }
});
