document.addEventListener('DOMContentLoaded', function() {
    // Search form enhancement
    const searchForm = document.querySelector('.search-bar form');
    if (searchForm) {
        searchForm.addEventListener('submit', function(e) {
            const searchInput = this.querySelector('input[name="query"]');
            if (!searchInput.value.trim()) {
                e.preventDefault();
                searchInput.focus();
            }
        });
    }
    
    // Advanced search toggle
    const advancedSearchToggle = document.createElement('button');
    advancedSearchToggle.textContent = 'Advanced Search';
    advancedSearchToggle.type = 'button';
    advancedSearchToggle.className = 'btn btn-small';
    
    const searchFormContainer = document.querySelector('.search-form');
    if (searchFormContainer) {
        const radioOptions = searchFormContainer.querySelector('.form-group.radio-group');
        if (radioOptions) {
            radioOptions.style.display = 'none';
            searchFormContainer.querySelector('.form-group').after(advancedSearchToggle);
            
            advancedSearchToggle.addEventListener('click', function() {
                if (radioOptions.style.display === 'none') {
                    radioOptions.style.display = 'flex';
                    this.textContent = 'Hide Options';
                } else {
                    radioOptions.style.display = 'none';
                    this.textContent = 'Advanced Search';
                }
            });
        }
    }
    
    // Confirm delete actions
    const deleteButtons = document.querySelectorAll('.btn-danger');
    deleteButtons.forEach(button => {
        button.addEventListener('click', function(e) {
            if (!confirm('Are you sure you want to delete this item? This action cannot be undone.')) {
                e.preventDefault();
            }
        });
    });
});