// Navigation and smooth scrolling
document.addEventListener('DOMContentLoaded', function() {
    // Navigation elements
    const navLinks = document.querySelectorAll('.nav__link');
    const sections = document.querySelectorAll('.section');
    
    // Modal elements
    const modal = document.querySelector('.hierarchy-detail');
    const modalTitle = document.querySelector('.modal__title');
    const modalDescription = document.querySelector('.modal__description');
    const modalCurrent = document.querySelector('.modal__current');
    const modalClose = document.querySelector('.modal__close');
    
    // Timeline elements
    const timelineSearch = document.getElementById('timeline-search');
    const timelineFilter = document.getElementById('timeline-filter');
    const timelineEvents = document.querySelectorAll('.timeline-event');
    
    // Hierarchy data for modal
    const hierarchyData = {
        'Supreme': {
            title: 'SHIVA (SHIV BABA)',
            description: 'The Supreme spiritual authority manifesting through the incorporation of the corporeal medium. Bap-Dada represents the dual aspect of the incorporeal Supreme Soul (Shiv Baba) and the corporeal medium (Dada Lekhraj/Brahma Baba).',
            current: 'Provides incorporeal guidance through divine revelations and murlis (spiritual teachings)'
            image: 'assets/avatars/bapdada.jpg'
        },
        '1': {
            title: 'Administrative Head',
            description: 'The highest administrative position in the organization, responsible for overall leadership, strategic direction, and spiritual guidance. This role has historically been held by senior Dadis (elderly sisters) who have dedicated their lives to spiritual service.',
            current: 'BK Mohini Panjabi (Mohini Didi) - Appointed in 2025 after serving as Regional Coordinator for the Americas'
        },
        '2': {
            title: 'Level 2 Leadership Positions',
            description: 'This level includes Additional Administrative Head, Joint Administrative Heads, and Executive Directors who support the Administrative Head in managing global operations, regional coordination, and strategic implementation.',
            current: 'Executive Directors: BK Brijmohan Ji, BK Karuna Ji, BK Mruthyunjaya Ji serve as ex-officio Secretary Generals'
        },
        '3': {
            title: 'Management Committee',
            description: 'The core leadership body comprising all Level 1-2 positions. This committee makes key organizational decisions, sets policies, and ensures coordinated leadership across all global operations.',
            current: 'Active committee with rotating meetings and collaborative decision-making'
        },
        '4': {
            title: 'Council of International Coordinators (CIC)',
            description: 'A strategic body of 21 members including 7 permanent members, 6 Regional Coordinators, and up to 8 additional members. The CIC coordinates international activities and ensures consistent spiritual and administrative standards globally.',
            current: 'Active with regular international conferences and coordination meetings'
        },
        '5': {
            title: 'Regional Coordinators',
            description: 'Six senior coordinators who oversee major world regions: Americas, Europe, Asia-Pacific, Africa, Middle East, and other regional divisions. They ensure cultural adaptation while maintaining spiritual consistency.',
            current: 'Americas, Europe, Asia-Pacific, Africa, and other regional divisions with dedicated coordinators'
        },
        '6': {
            title: 'National Coordinators/Teams',
            description: 'Country-level leadership responsible for adapting global directives to local contexts, managing national centers, coordinating with government and civil society, and overseeing national programs and events.',
            current: 'Active coordinators in 110+ countries worldwide'
        },
        '7': {
            title: 'Zonal/Regional Directors',
            description: 'In India, Zonal Directors manage large geographical zones within the country. Internationally, Regional Directors oversee clusters of countries or large geographical areas within countries.',
            current: 'Multiple zones in India and regional divisions internationally'
        },
        '8': {
            title: 'Sub-Directors',
            description: 'Administrative positions created as needed to manage specific programs, special projects, or smaller geographical units. These roles provide flexibility in organizational structure.',
            current: 'Appointed as required for specific programs and geographical needs'
        },
        '9': {
            title: 'Center Coordinators',
            description: 'The operational backbone of the organization, managing individual meditation centers, conducting classes, organizing local events, and providing direct spiritual guidance to students and members.',
            current: 'Over 10,000 center coordinators worldwide managing local operations'
        },
        '10': {
            title: 'Members/Students',
            description: 'All BK members and students who attend classes, practice Raja Yoga meditation, and participate in spiritual study. They belong to specific local centers and form the foundation of the organization.',
            current: 'Over 1,000,000 active practitioners globally across all centers'
        }
    };
    
    // Smooth scrolling for navigation
    navLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            const targetId = this.getAttribute('href').substring(1);
            const targetSection = document.getElementById(targetId);
            
            if (targetSection) {
                const headerHeight = document.querySelector('.header').offsetHeight;
                const targetPosition = targetSection.offsetTop - headerHeight - 20;
                
                window.scrollTo({
                    top: targetPosition,
                    behavior: 'smooth'
                });
                
                // Update active nav link
                updateActiveNavLink(this);
            }
        });
    });
    
    // Update active navigation link based on scroll position
    function updateActiveNavLink(activeLink = null) {
        if (activeLink) {
            navLinks.forEach(link => link.classList.remove('active'));
            activeLink.classList.add('active');
        } else {
            const scrollPosition = window.scrollY + 100;
            
            sections.forEach(section => {
                const sectionTop = section.offsetTop;
                const sectionHeight = section.offsetHeight;
                const sectionId = section.getAttribute('id');
                
                if (scrollPosition >= sectionTop && scrollPosition < sectionTop + sectionHeight) {
                    navLinks.forEach(link => {
                        link.classList.remove('active');
                        if (link.getAttribute('href') === `#${sectionId}`) {
                            link.classList.add('active');
                        }
                    });
                }
            });
        }
    }
    
    // Scroll event listener for active nav updating
    let scrollTimeout;
    window.addEventListener('scroll', function() {
        clearTimeout(scrollTimeout);
        scrollTimeout = setTimeout(updateActiveNavLink, 10);
    });
    
    // Hierarchy box click handlers
    const hierarchyBoxes = document.querySelectorAll('.hierarchy-box');
    hierarchyBoxes.forEach(box => {
        box.addEventListener('click', function() {
            const level = this.getAttribute('data-level');
            const data = hierarchyData[level];
            
            if (data) {
                modalTitle.textContent = data.title;
                modalDescription.textContent = data.description;
                modalCurrent.textContent = `Current Status: ${data.current}`;
                modal.classList.remove('hidden');
            }
        });
    });
    
    // Modal close handlers
    modalClose.addEventListener('click', function() {
        modal.classList.add('hidden');
    });
    
    modal.addEventListener('click', function(e) {
        if (e.target === modal) {
            modal.classList.add('hidden');
        }
    });
    
    // Escape key to close modal
    document.addEventListener('keydown', function(e) {
        if (e.key === 'Escape' && !modal.classList.contains('hidden')) {
            modal.classList.add('hidden');
        }
    });
    
    // Timeline search functionality
    timelineSearch.addEventListener('input', function() {
        const searchTerm = this.value.toLowerCase();
        filterTimelineEvents(searchTerm, timelineFilter.value);
    });
    
    // Timeline filter functionality
    timelineFilter.addEventListener('change', function() {
        const filterType = this.value;
        const searchTerm = timelineSearch.value.toLowerCase();
        filterTimelineEvents(searchTerm, filterType);
    });
    
    function filterTimelineEvents(searchTerm, filterType) {
        timelineEvents.forEach(event => {
            const eventType = event.getAttribute('data-type');
            const eventText = event.textContent.toLowerCase();
            
            const matchesSearch = searchTerm === '' || eventText.includes(searchTerm);
            const matchesFilter = filterType === 'all' || eventType === filterType;
            
            if (matchesSearch && matchesFilter) {
                event.classList.remove('hidden');
            } else {
                event.classList.add('hidden');
            }
        });
    }
    
    // Add hover effects for timeline events
    timelineEvents.forEach(event => {
        event.addEventListener('mouseenter', function() {
            this.style.transform = 'translateX(10px)';
            this.style.transition = 'transform 0.3s ease';
        });
        
        event.addEventListener('mouseleave', function() {
            this.style.transform = 'translateX(0)';
        });
    });
    
    // Add click effects for better interactivity
    const clickableElements = document.querySelectorAll('.hierarchy-box, .leader-card, .stat-item');
    clickableElements.forEach(element => {
        element.addEventListener('click', function() {
            this.style.transform = 'scale(0.98)';
            setTimeout(() => {
                this.style.transform = '';
            }, 150);
        });
    });
    
    // Initialize active nav link on page load
    updateActiveNavLink();
    
    // Add animation to stat cards on scroll
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };
    
    const observer = new IntersectionObserver(function(entries) {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.opacity = '1';
                entry.target.style.transform = 'translateY(0)';
            }
        });
    }, observerOptions);
    
    // Observe stat items and leader cards for animation
    const animatedElements = document.querySelectorAll('.stat-item, .leader-card, .timeline-event');
    animatedElements.forEach(element => {
        element.style.opacity = '0';
        element.style.transform = 'translateY(20px)';
        element.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
        observer.observe(element);
    });
    
    // Add progressive delay to timeline events for staggered animation
    timelineEvents.forEach((event, index) => {
        event.style.transitionDelay = `${index * 0.1}s`;
    });
    
    // Add search suggestions functionality
    const searchSuggestions = [
        '1936', '1937', 'foundation', 'brahma baba', 'mount abu', 'mama', 
        'dadi prakashmani', 'dadi janki', 'un', 'peace messenger', 'expansion',
        'london', 'international', 'leadership', 'ascension', 'mohini'
    ];
    
    let searchTimeout;
    timelineSearch.addEventListener('focus', function() {
        // Could implement autocomplete dropdown here if needed
    });
    
    // Print functionality
    function addPrintStyles() {
        const printButton = document.createElement('button');
        printButton.textContent = 'Print';
        printButton.className = 'btn btn--outline';
        printButton.style.position = 'fixed';
        printButton.style.bottom = '20px';
        printButton.style.right = '20px';
        printButton.style.zIndex = '1000';
        printButton.addEventListener('click', function() {
            window.print();
        });
        document.body.appendChild(printButton);
    }
    
    // Initialize print functionality
    addPrintStyles();
    
    // Add keyboard navigation for accessibility
    document.addEventListener('keydown', function(e) {
        if (e.ctrlKey || e.metaKey) {
            switch(e.key) {
                case '1':
                    e.preventDefault();
                    document.querySelector('a[href="#home"]').click();
                    break;
                case '2':
                    e.preventDefault();
                    document.querySelector('a[href="#hierarchy"]').click();
                    break;
                case '3':
                    e.preventDefault();
                    document.querySelector('a[href="#timeline"]').click();
                    break;
                case '4':
                    e.preventDefault();
                    document.querySelector('a[href="#leadership"]').click();
                    break;
                case '5':
                    e.preventDefault();
                    document.querySelector('a[href="#statistics"]').click();
                    break;
            }
        }
    });
    
    // Add loading animation completion
    setTimeout(() => {
        document.body.classList.add('loaded');
    }, 100);
    
    console.log('Brahma Kumaris Organization website initialized successfully');
});