// Page Navigation
        function showPage(pageId) {
            // Hide all pages
            document.querySelectorAll('.main-content > div').forEach(page => {
                page.classList.add('hide');
            });
            
            // Show the selected page
            document.getElementById(pageId).classList.remove('hide');
            
            // Scroll to top
            window.scrollTo(0, 0);
        }
        
        // Language Selection
        document.querySelectorAll('.language-selector button').forEach(button => {
            button.addEventListener('click', function() {
                document.querySelectorAll('.language-selector button').forEach(btn => {
                    btn.classList.remove('active');
                });
                this.classList.add('active');
                // Here you would update the page language
            });
        });
        