const API_BASE_URL = 'http://localhost:8000';

// Tab switching
function showTab(tabName) {
    document.querySelectorAll('.content').forEach(content => {
        content.style.display = 'none';
    });
    document.querySelectorAll('.tab').forEach(tab => {
        tab.classList.remove('active');
    });
    document.getElementById(tabName).style.display = 'block';
    event.target.classList.add('active');
}

// Utility functions
function showMessage(message, type = 'success') {
    const messageDiv = document.createElement('div');
    messageDiv.className = type;
    messageDiv.textContent = message;
    document.querySelector('.container').insertBefore(messageDiv, document.querySelector('.tabs'));
    setTimeout(() => messageDiv.remove(), 5000);
}

function displayResults(containerId, contentId, data) {
    const container = document.getElementById(containerId);
    const content = document.getElementById(contentId);
    content.innerHTML = `<div class="json-display">${JSON.stringify(data, null, 2)}</div>`;
    container.style.display = 'block';
}

// API calls
async function apiCall(endpoint, options = {}) {
    try {
        const response = await fetch(`${API_BASE_URL}${endpoint}`, {
            headers: {
                'Content-Type': 'application/json',
                ...options.headers
            },
            ...options
        });

        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.detail || `HTTP ${response.status}: ${response.statusText}`);
        }

        return await response.json();
    } catch (error) {
        showMessage(`Error: ${error.message}`, 'error');
        throw error;
    }
}

// User functions
function initUserFunctions() {
    document.getElementById('createUserForm').addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const userData = {
            name: document.getElementById('userName').value,
            email: document.getElementById('userEmail').value,
            age: document.getElementById('userAge').value ? parseInt(document.getElementById('userAge').value) : null,
            is_active: document.getElementById('userActive').checked
        };

        try {
            const result = await apiCall('/users/', {
                method: 'POST',
                body: JSON.stringify(userData)
            });
            
            showMessage('User created successfully!');
            document.getElementById('createUserForm').reset();
            displayResults('usersResults', 'usersResultsContent', result);
        } catch (error) {
            console.error('Error creating user:', error);
        }
    });
}

async function getUsers() {
    const skip = document.getElementById('userSkip').value;
    const limit = document.getElementById('userLimit').value;
    const activeOnly = document.getElementById('activeOnly').checked;
    
    const params = new URLSearchParams({
        skip: skip,
        limit: limit,
        active_only: activeOnly
    });

    try {
        const result = await apiCall(`/users/?${params}`);
        displayResults('usersResults', 'usersResultsContent', result);
    } catch (error) {
        console.error('Error getting users:', error);
    }
}

// Item functions
function initItemFunctions() {
    document.getElementById('createItemForm').addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const itemData = {
            name: document.getElementById('itemName').value,
            description: document.getElementById('itemDescription').value || null,
            price: parseFloat(document.getElementById('itemPrice').value),
            category: document.getElementById('itemCategory').value,
            in_stock: document.getElementById('itemInStock').checked
        };

        try {
            const result = await apiCall('/items/', {
                method: 'POST',
                body: JSON.stringify(itemData)
            });
            
            showMessage('Item created successfully!');
            document.getElementById('createItemForm').reset();
            displayResults('itemsResults', 'itemsResultsContent', result);
        } catch (error) {
            console.error('Error creating item:', error);
        }
    });
}

async function getItems() {
    const skip = document.getElementById('itemSkip').value;
    const limit = document.getElementById('itemLimit').value;
    
    const params = new URLSearchParams({
        skip: skip,
        limit: limit
    });

    try {
        const result = await apiCall(`/items/?${params}`);
        displayResults('itemsResults', 'itemsResultsContent', result);
    } catch (error) {
        console.error('Error getting items:', error);
    }
}

// Statistics function
async function getStats() {
    try {
        const result = await apiCall('/stats');
        displayResults('statsResults', 'statsResultsContent', result);
    } catch (error) {
        console.error('Error getting stats:', error);
    }
}

// Health check function
async function checkHealth() {
    try {
        const result = await apiCall('/health');
        displayResults('healthResults', 'healthResultsContent', result);
    } catch (error) {
        console.error('Error checking health:', error);
    }
}

// Initialize the application
function initApp() {
    initUserFunctions();
    initItemFunctions();
    checkHealth();
}

// Start the app when DOM is loaded
document.addEventListener('DOMContentLoaded', initApp); 