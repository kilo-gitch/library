// Initialize Swiper
const swiper = new Swiper('.swiper-container', {
    // Optional parameters
    loop: true, 
    autoplay: {
        delay: 3000,  // Slide transition delay in milliseconds
        disableOnInteraction: false,  // Continue autoplay after interaction
    },
    slidesPerView: 1,  // Always show 1 slide
    spaceBetween: 10,  // Optional, space between slides

    pagination: {
        el: '.swiper-pagination',
        clickable: true,  // Enable clickable pagination
    },
    navigation: {
        nextEl: '.swiper-button-next',  // Next button
        prevEl: '.swiper-button-prev',  // Previous button
    },
    breakpoints: {
        // Ensuring that only 1 slide is visible at all screen sizes
        0: {
            slidesPerView: 1,  // 1 slide at a time for small screens
        },
        768: {
            slidesPerView: 1,  // 1 slide at a time for medium screens
        },
        1024: {
            slidesPerView: 1,  // 1 slide at a time for large screens
        }
    }
});

// Menu toggle for hamburger (responsive menu)
document.querySelector('.hamburger').addEventListener('click', function() {
    document.querySelector('.menu-bar').classList.toggle('active');
});

// Menu item click handling (sub-menu toggle)
document.querySelectorAll('.menu-bar > ul > li > a').forEach(function(menuItem) {
    menuItem.addEventListener('click', function(e) {
        e.preventDefault(); // Prevent default link behavior

        // Close all other sub-menus
        document.querySelectorAll('.menu-bar > ul > li').forEach(function(item) {
            if (item !== this.parentNode) {
                item.classList.remove('active');  // Remove 'active' class from other items
            }
        }, this);

        // Toggle active state for the clicked menu item (sub-menu toggle)
        this.parentNode.classList.toggle('active');
    });
});

function openSidebar() {
var sidebar = document.getElementById("sidebar");
sidebar.style.display = "block"; // Make it visible
setTimeout(() => { sidebar.style.left = "0"; }, 10); // Slide in after becoming visible
}

function closeSidebar() {
var sidebar = document.getElementById("sidebar");
sidebar.style.left = "-250px"; // Slide out first
setTimeout(() => { sidebar.style.display = "none"; }, 300); // Hide after transition
}









