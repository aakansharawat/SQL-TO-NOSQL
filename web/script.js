// DOM Elements
const sqlInput = document.getElementById('sql-input');
const convertBtn = document.getElementById('convert-btn');
const clearBtn = document.getElementById('clear-btn');
const exampleBtn = document.getElementById('example-btn');
const resultsSection = document.getElementById('results');
const loadingSection = document.getElementById('loading');
const errorSection = document.getElementById('error');
const errorMessage = document.getElementById('error-message');

// Tab elements
const tabButtons = document.querySelectorAll('.tab-btn');
const tabPanes = document.querySelectorAll('.tab-pane');

// Output elements
const astOutput = document.getElementById('ast-output');
const uastOutput = document.getElementById('uast-output');
const targetOutput = document.getElementById('target-output');

// Example SQL queries
const exampleQueries = [
    'SELECT name, age FROM users WHERE age > 25 LIMIT 10',
    'SELECT * FROM products WHERE price < 100',
    'SELECT title, author FROM books WHERE rating >= 4.5 LIMIT 5',
    'SELECT email FROM customers WHERE status = "active"',
    'SELECT * FROM logs ORDER BY timestamp DESC LIMIT 100'
];

let currentExampleIndex = 0;

// Event Listeners
convertBtn.addEventListener('click', convertSQL);
clearBtn.addEventListener('click', clearInput);
exampleBtn.addEventListener('click', loadExample);

// Tab switching
tabButtons.forEach(button => {
    button.addEventListener('click', () => switchTab(button.dataset.tab));
});

// Copy buttons
document.querySelectorAll('.copy-btn').forEach(button => {
    button.addEventListener('click', () => copyToClipboard(button.dataset.target));
});

// Keyboard shortcuts
sqlInput.addEventListener('keydown', (e) => {
    if (e.ctrlKey && e.key === 'Enter') {
        e.preventDefault();
        convertSQL();
    }
});

// Main conversion function
async function convertSQL() {
    const sqlQuery = sqlInput.value.trim();
    
    if (!sqlQuery) {
        showError('Please enter a SQL query to convert.');
        return;
    }
    
    showLoading();
    hideError();
    hideResults();
    
    try {
        // Call the backend API with timeout
        const controller = new AbortController();
        const timeoutId = setTimeout(() => controller.abort(), 10000); // 10 second timeout
        
        const response = await fetch('/convert', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ sql: sqlQuery }),
            signal: controller.signal
        });
        
        clearTimeout(timeoutId);
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        const data = await response.json();
        
        if (data.error) {
            throw new Error(data.error);
        }
        
        // Display results
        displayResults(data);
        
    } catch (error) {
        console.error('Conversion error:', error);
        if (error.name === 'AbortError') {
            showError('Request timeout. The server is taking too long to respond.');
        } else {
            showError(`Conversion failed: ${error.message}`);
        }
    } finally {
        hideLoading();
    }
}

// Fallback for when backend is not available
async function convertSQLFallback() {
    const sqlQuery = sqlInput.value.trim();
    
    if (!sqlQuery) {
        showError('Please enter a SQL query to convert.');
        return;
    }
    
    showLoading();
    hideError();
    hideResults();
    
    // Simulate processing time
    await new Promise(resolve => setTimeout(resolve, 1500));
    
    try {
        // Create mock results for demonstration
        const mockResults = generateMockResults(sqlQuery);
        displayResults(mockResults);
    } catch (error) {
        showError(`Conversion failed: ${error.message}`);
    } finally {
        hideLoading();
    }
}

// Generate mock results for demonstration
function generateMockResults(sqlQuery) {
    // Simple AST mock
    const ast = {
        type: "SELECT",
        columns: extractColumns(sqlQuery),
        table: extractTable(sqlQuery),
        where: extractWhere(sqlQuery),
        limit: extractLimit(sqlQuery)
    };
    
    // Simple UAST mock
    const uast = {
        operation: "SELECT",
        collection: extractTable(sqlQuery),
        projection: extractColumns(sqlQuery),
        filter: convertWhereToMongo(extractWhere(sqlQuery)),
        limit: extractLimit(sqlQuery)
    };
    
    // Generate MongoDB query
    const mongoQuery = generateMongoQuery(uast);
    
    return {
        ast: JSON.stringify(ast, null, 2),
        uast: JSON.stringify(uast, null, 2),
        target: mongoQuery
    };
}

// Helper functions to extract SQL components
function extractColumns(sqlQuery) {
    const selectMatch = sqlQuery.match(/SELECT\s+(.+?)\s+FROM/i);
    if (!selectMatch) return ['*'];
    
    const columns = selectMatch[1].split(',').map(col => col.trim());
    return columns.includes('*') ? ['*'] : columns;
}

function extractTable(sqlQuery) {
    const fromMatch = sqlQuery.match(/FROM\s+(\w+)/i);
    return fromMatch ? fromMatch[1] : 'unknown';
}

function extractWhere(sqlQuery) {
    const whereMatch = sqlQuery.match(/WHERE\s+(.+?)(?:\s+LIMIT|\s+ORDER\s+BY|$)/i);
    if (!whereMatch) return null;
    
    return whereMatch[1].trim();
}

function extractLimit(sqlQuery) {
    const limitMatch = sqlQuery.match(/LIMIT\s+(\d+)/i);
    return limitMatch ? parseInt(limitMatch[1]) : null;
}

function convertWhereToMongo(whereClause) {
    if (!whereClause) return {};
    
    // Simple conversion for demonstration
    const operators = {
        '>': '$gt',
        '<': '$lt',
        '>=': '$gte',
        '<=': '$lte',
        '=': '$eq',
        '!=': '$ne',
        'LIKE': '$regex'
    };
    
    // This is a simplified parser - in real implementation, use the actual AST
    let mongoFilter = {};
    
    for (const [sqlOp, mongoOp] of Object.entries(operators)) {
        const pattern = new RegExp(`(\\w+)\\s*${sqlOp}\\s*(.+)`, 'i');
        const match = whereClause.match(pattern);
        if (match) {
            mongoFilter[match[1]] = { [mongoOp]: match[2].replace(/['"]/g, '') };
            break;
        }
    }
    
    return mongoFilter;
}

function generateMongoQuery(uast) {
    let query = `db.${uast.collection}.find(`;
    
    // Add filter
    if (uast.filter && Object.keys(uast.filter).length > 0) {
        query += JSON.stringify(uast.filter);
    } else {
        query += '{}';
    }
    
    // Add projection
    if (uast.projection && !uast.projection.includes('*')) {
        const projection = {};
        uast.projection.forEach(col => {
            projection[col] = 1;
        });
        query += `, ${JSON.stringify(projection)}`;
    }
    
    query += ')';
    
    // Add limit
    if (uast.limit) {
        query += `.limit(${uast.limit})`;
    }
    
    return query;
}

// Display results
function displayResults(data) {
    astOutput.textContent = data.ast || '';
    uastOutput.textContent = data.uast || '';
    targetOutput.textContent = data.target || '';
    
    resultsSection.style.display = 'block';
    
    // Switch to target tab by default
    switchTab('target');
}

// Tab switching
function switchTab(tabName) {
    // Update button states
    tabButtons.forEach(button => {
        button.classList.remove('active');
        if (button.dataset.tab === tabName) {
            button.classList.add('active');
        }
    });
    
    // Update pane visibility
    tabPanes.forEach(pane => {
        pane.classList.remove('active');
    });
    
    const activePane = document.getElementById(`${tabName}-tab`);
    if (activePane) {
        activePane.classList.add('active');
    }
}

// Copy to clipboard
async function copyToClipboard(targetId) {
    const targetElement = document.getElementById(targetId);
    const text = targetElement.textContent;
    
    try {
        await navigator.clipboard.writeText(text);
        
        // Show success feedback
        const copyBtn = document.querySelector(`[data-target="${targetId}"]`);
        const originalText = copyBtn.innerHTML;
        copyBtn.innerHTML = '<i class="fas fa-check"></i> Copied!';
        copyBtn.classList.add('copy-success');
        
        setTimeout(() => {
            copyBtn.innerHTML = originalText;
            copyBtn.classList.remove('copy-success');
        }, 2000);
        
    } catch (err) {
        // Fallback for older browsers
        const textArea = document.createElement('textarea');
        textArea.value = text;
        document.body.appendChild(textArea);
        textArea.select();
        document.execCommand('copy');
        document.body.removeChild(textArea);
        
        alert('Copied to clipboard!');
    }
}

// Clear input
function clearInput() {
    sqlInput.value = '';
    sqlInput.focus();
    hideResults();
    hideError();
}

// Clear results
function clearResults() {
    resultsSection.style.display = 'none';
    astOutput.textContent = '';
    uastOutput.textContent = '';
    targetOutput.textContent = '';
}

// Download all results
function downloadAll() {
    const ast = astOutput.textContent;
    const uast = uastOutput.textContent;
    const target = targetOutput.textContent;
    
    if (!ast && !uast && !target) {
        showError('No results to download');
        return;
    }
    
    // Create a combined file with all results
    const content = `SQL to NoSQL Transpiler Results\n` +
        `========================\n\n` +
        `Generated at: ${new Date().toLocaleString()}\n\n` +
        `Target Database: ${targetDbSelect.value}\n\n` +
        `========================\n\n` +
        `1. SQL Query:\n${sqlInput.value}\n\n` +
        `2. Abstract Syntax Tree (AST):\n${ast}\n\n` +
        `3. Unified AST (UAST):\n${uast}\n\n` +
        `4. ${targetConfigs[targetDbSelect.value].name} Query:\n${target}\n`;
    
    // Create download link
    const blob = new Blob([content], { type: 'text/plain' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `sql-to-${targetDbSelect.value}-results.txt`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
}

// Dismiss error
function dismissError() {
    hideError();
}

// Load example
function loadExample() {
    sqlInput.value = exampleQueries[currentExampleIndex];
    currentExampleIndex = (currentExampleIndex + 1) % exampleQueries.length;
    sqlInput.focus();
    
    // Highlight the text
    sqlInput.select();
    sqlInput.setSelectionRange(0, sqlInput.value.length);
}

// Set specific example
function setExample(sqlQuery) {
    sqlInput.value = sqlQuery;
    sqlInput.focus();
    
    // Highlight the text
    sqlInput.select();
    sqlInput.setSelectionRange(0, sqlInput.value.length);
}

// UI State Management
function showLoading() {
    loadingSection.style.display = 'block';
    convertBtn.disabled = true;
    convertBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Processing...';
}

function hideLoading() {
    loadingSection.style.display = 'none';
    convertBtn.disabled = false;
    convertBtn.innerHTML = '<i class="fas fa-exchange-alt"></i> Convert to <span id="target-name">MongoDB</span>';
}

function showError(message) {
    errorMessage.textContent = message;
    errorSection.style.display = 'flex';
}

function hideError() {
    errorSection.style.display = 'none';
}

function hideResults() {
    resultsSection.style.display = 'none';
}

// Modal functions
function showInfo() {
    document.getElementById('info-modal').style.display = 'block';
    document.body.style.overflow = 'hidden';
}

function closeInfo() {
    document.getElementById('info-modal').style.display = 'none';
    document.body.style.overflow = 'auto';
}

// Close modal on outside click
document.getElementById('info-modal').addEventListener('click', (e) => {
    if (e.target.id === 'info-modal') {
        closeInfo();
    }
});

// Close modal on Escape key
document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
        closeInfo();
    }
});

// Auto-resize textarea
sqlInput.addEventListener('input', () => {
    sqlInput.style.height = 'auto';
    sqlInput.style.height = sqlInput.scrollHeight + 'px';
});

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    sqlInput.focus();
    
    // Add some initial animation
    setTimeout(() => {
        document.querySelector('.header').style.opacity = '1';
        document.querySelector('.main-content').style.opacity = '1';
    }, 100);
});

// Try to use the real backend if available
convertBtn.addEventListener('click', async () => {
    try {
        await convertSQL();
    } catch (error) {
        // If fetch fails, use fallback
        await convertSQLFallback();
    }
});
