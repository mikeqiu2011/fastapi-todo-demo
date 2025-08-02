const { createApp, ref, reactive, onMounted } = Vue;

const API_BASE_URL = 'http://localhost:8000';

createApp({
    setup() {
        // Reactive state
        const activeTab = ref('users');
        const loading = ref(false);
        const message = ref('');
        const messageType = ref('success');
        
        // Form data
        const userForm = reactive({
            name: '',
            email: '',
            age: null,
            is_active: true
        });
        
        const itemForm = reactive({
            name: '',
            description: '',
            price: null,
            category: '',
            in_stock: true
        });
        
        // Filter data
        const userFilters = reactive({
            skip: 0,
            limit: 10,
            activeOnly: false
        });
        
        const itemFilters = reactive({
            skip: 0,
            limit: 10
        });
        
        // Results data
        const usersResults = ref([]);
        const itemsResults = ref([]);
        const statsData = ref(null);
        const healthData = ref(null);
        
        // Tab configuration
        const tabs = [
            { id: 'users', label: '👥 Users' },
            { id: 'items', label: '📦 Items' },
            { id: 'stats', label: '📊 Statistics' },
            { id: 'health', label: '❤️ Health' }
        ];
        
        // Utility functions
        const showMessage = (msg, type = 'success') => {
            message.value = msg;
            messageType.value = type;
            setTimeout(() => {
                message.value = '';
            }, 5000);
        };
        
        const apiCall = async (endpoint, options = {}) => {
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
        };
        
        // User functions
        const createUser = async () => {
            loading.value = true;
            try {
                const userData = {
                    name: userForm.name,
                    email: userForm.email,
                    age: userForm.age || null,
                    is_active: userForm.is_active
                };
                
                const result = await apiCall('/users/', {
                    method: 'POST',
                    body: JSON.stringify(userData)
                });
                
                showMessage('User created successfully!');
                
                // Reset form
                Object.assign(userForm, {
                    name: '',
                    email: '',
                    age: null,
                    is_active: true
                });
                
                // Add to results
                usersResults.value = [result, ...usersResults.value];
            } catch (error) {
                console.error('Error creating user:', error);
            } finally {
                loading.value = false;
            }
        };
        
        const getUsers = async () => {
            loading.value = true;
            try {
                const params = new URLSearchParams({
                    skip: userFilters.skip.toString(),
                    limit: userFilters.limit.toString(),
                    active_only: userFilters.activeOnly.toString()
                });
                
                const result = await apiCall(`/users/?${params}`);
                usersResults.value = result;
            } catch (error) {
                console.error('Error getting users:', error);
            } finally {
                loading.value = false;
            }
        };
        
        // Item functions
        const createItem = async () => {
            loading.value = true;
            try {
                const itemData = {
                    name: itemForm.name,
                    description: itemForm.description || null,
                    price: itemForm.price,
                    category: itemForm.category,
                    in_stock: itemForm.in_stock
                };
                
                const result = await apiCall('/items/', {
                    method: 'POST',
                    body: JSON.stringify(itemData)
                });
                
                showMessage('Item created successfully!');
                
                // Reset form
                Object.assign(itemForm, {
                    name: '',
                    description: '',
                    price: null,
                    category: '',
                    in_stock: true
                });
                
                // Add to results
                itemsResults.value = [result, ...itemsResults.value];
            } catch (error) {
                console.error('Error creating item:', error);
            } finally {
                loading.value = false;
            }
        };
        
        const getItems = async () => {
            loading.value = true;
            try {
                const params = new URLSearchParams({
                    skip: itemFilters.skip.toString(),
                    limit: itemFilters.limit.toString()
                });
                
                const result = await apiCall(`/items/?${params}`);
                itemsResults.value = result;
            } catch (error) {
                console.error('Error getting items:', error);
            } finally {
                loading.value = false;
            }
        };
        
        // Statistics function
        const getStats = async () => {
            loading.value = true;
            try {
                const result = await apiCall('/stats');
                statsData.value = result;
            } catch (error) {
                console.error('Error getting stats:', error);
            } finally {
                loading.value = false;
            }
        };
        
        // Health check function
        const checkHealth = async () => {
            loading.value = true;
            try {
                const result = await apiCall('/health');
                healthData.value = result;
            } catch (error) {
                console.error('Error checking health:', error);
            } finally {
                loading.value = false;
            }
        };
        
        // Initialize app
        onMounted(() => {
            checkHealth();
        });
        
        // Return reactive data and methods
        return {
            // State
            activeTab,
            loading,
            message,
            messageType,
            tabs,
            
            // Forms
            userForm,
            itemForm,
            
            // Filters
            userFilters,
            itemFilters,
            
            // Results
            usersResults,
            itemsResults,
            statsData,
            healthData,
            
            // Methods
            createUser,
            getUsers,
            createItem,
            getItems,
            getStats,
            checkHealth
        };
    }
}).mount('#app'); 