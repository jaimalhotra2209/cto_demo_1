"""
Simple HTML dashboard for viewing payments.
"""

from typing import Dict, Any


def get_dashboard_html() -> str:
    """
    Generate HTML dashboard for viewing payments.
    
    Returns:
        HTML content for the dashboard
    """
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Payment Tracking Dashboard</title>
        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }
            
            body {
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background-color: #f5f5f5;
                color: #333;
                line-height: 1.6;
            }
            
            .container {
                max-width: 1200px;
                margin: 0 auto;
                padding: 20px;
            }
            
            .header {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                padding: 30px;
                border-radius: 10px;
                margin-bottom: 30px;
                text-align: center;
            }
            
            .header h1 {
                font-size: 2.5em;
                margin-bottom: 10px;
            }
            
            .header p {
                font-size: 1.2em;
                opacity: 0.9;
            }
            
            .dashboard-grid {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
                gap: 20px;
                margin-bottom: 30px;
            }
            
            .card {
                background: white;
                padding: 25px;
                border-radius: 10px;
                box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
                transition: transform 0.3s ease;
            }
            
            .card:hover {
                transform: translateY(-5px);
            }
            
            .card h3 {
                color: #667eea;
                margin-bottom: 15px;
                font-size: 1.3em;
            }
            
            .metric-value {
                font-size: 2em;
                font-weight: bold;
                color: #333;
                margin-bottom: 10px;
            }
            
            .metric-label {
                color: #666;
                font-size: 0.9em;
            }
            
            .controls {
                background: white;
                padding: 25px;
                border-radius: 10px;
                box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
                margin-bottom: 30px;
            }
            
            .controls h3 {
                color: #667eea;
                margin-bottom: 20px;
            }
            
            .form-group {
                margin-bottom: 15px;
            }
            
            .form-group label {
                display: block;
                margin-bottom: 5px;
                font-weight: 500;
                color: #333;
            }
            
            .form-group input,
            .form-group select {
                width: 100%;
                padding: 10px;
                border: 2px solid #e1e1e1;
                border-radius: 5px;
                font-size: 16px;
                transition: border-color 0.3s ease;
            }
            
            .form-group input:focus,
            .form-group select:focus {
                outline: none;
                border-color: #667eea;
            }
            
            .btn {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                padding: 12px 24px;
                border: none;
                border-radius: 5px;
                cursor: pointer;
                font-size: 16px;
                font-weight: 500;
                transition: transform 0.3s ease;
                margin-right: 10px;
                margin-bottom: 10px;
            }
            
            .btn:hover {
                transform: translateY(-2px);
            }
            
            .btn-secondary {
                background: linear-gradient(135deg, #6c757d 0%, #495057 100%);
            }
            
            .payments-table {
                background: white;
                border-radius: 10px;
                box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
                overflow: hidden;
            }
            
            .table-header {
                background: #667eea;
                color: white;
                padding: 20px;
                font-size: 1.3em;
                font-weight: 500;
            }
            
            table {
                width: 100%;
                border-collapse: collapse;
            }
            
            th, td {
                padding: 15px;
                text-align: left;
                border-bottom: 1px solid #e1e1e1;
            }
            
            th {
                background-color: #f8f9fa;
                font-weight: 600;
                color: #333;
            }
            
            tr:hover {
                background-color: #f8f9fa;
            }
            
            .status {
                padding: 5px 10px;
                border-radius: 15px;
                font-size: 0.8em;
                font-weight: 500;
                text-transform: uppercase;
            }
            
            .status.pending {
                background-color: #fff3cd;
                color: #856404;
            }
            
            .status.completed {
                background-color: #d4edda;
                color: #155724;
            }
            
            .status.failed {
                background-color: #f8d7da;
                color: #721c24;
            }
            
            .status.cancelled {
                background-color: #e2e3e5;
                color: #383d41;
            }
            
            .status.refunded {
                background-color: #cce5ff;
                color: #004085;
            }
            
            .loading {
                text-align: center;
                padding: 40px;
                color: #666;
            }
            
            .error {
                background-color: #f8d7da;
                color: #721c24;
                padding: 15px;
                border-radius: 5px;
                margin: 20px 0;
            }
            
            .success {
                background-color: #d4edda;
                color: #155724;
                padding: 15px;
                border-radius: 5px;
                margin: 20px 0;
            }
            
            @media (max-width: 768px) {
                .container {
                    padding: 10px;
                }
                
                .header h1 {
                    font-size: 2em;
                }
                
                .dashboard-grid {
                    grid-template-columns: 1fr;
                }
                
                table {
                    font-size: 0.9em;
                }
                
                th, td {
                    padding: 10px 5px;
                }
            }
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>Payment Tracking Dashboard</h1>
                <p>Monitor and manage your company's payments</p>
            </div>
            
            <div class="dashboard-grid">
                <div class="card">
                    <h3>Total Payments</h3>
                    <div class="metric-value" id="total-payments">-</div>
                    <div class="metric-label">All time</div>
                </div>
                
                <div class="card">
                    <h3>Total Amount</h3>
                    <div class="metric-value" id="total-amount">-</div>
                    <div class="metric-label">All currencies</div>
                </div>
                
                <div class="card">
                    <h3>Completed</h3>
                    <div class="metric-value" id="completed-payments">-</div>
                    <div class="metric-label">Successful payments</div>
                </div>
                
                <div class="card">
                    <h3>Average Amount</h3>
                    <div class="metric-value" id="average-amount">-</div>
                    <div class="metric-label">Per payment</div>
                </div>
            </div>
            
            <div class="controls">
                <h3>Add New Payment</h3>
                <form id="payment-form">
                    <div class="form-group">
                        <label for="user-id">User ID:</label>
                        <input type="text" id="user-id" name="user_id" required>
                    </div>
                    
                    <div class="form-group">
                        <label for="amount">Amount:</label>
                        <input type="number" id="amount" name="amount" step="0.01" min="0" required>
                    </div>
                    
                    <div class="form-group">
                        <label for="region">Region:</label>
                        <input type="text" id="region" name="region" required>
                    </div>
                    
                    <div class="form-group">
                        <label for="currency">Currency:</label>
                        <select id="currency" name="currency" required>
                            <option value="USD">USD</option>
                            <option value="EUR">EUR</option>
                            <option value="GBP">GBP</option>
                            <option value="CAD">CAD</option>
                            <option value="AUD">AUD</option>
                        </select>
                    </div>
                    
                    <div class="form-group">
                        <label for="status">Status:</label>
                        <select id="status" name="status" required>
                            <option value="pending">Pending</option>
                            <option value="completed">Completed</option>
                            <option value="failed">Failed</option>
                            <option value="cancelled">Cancelled</option>
                            <option value="refunded">Refunded</option>
                        </select>
                    </div>
                    
                    <button type="submit" class="btn">Add Payment</button>
                </form>
            </div>
            
            <div class="payments-table">
                <div class="table-header">
                    Recent Payments
                    <button class="btn btn-secondary" onclick="loadPayments()" style="float: right; margin: 0;">Refresh</button>
                </div>
                <div id="payments-content">
                    <div class="loading">Loading payments...</div>
                </div>
            </div>
        </div>
        
        <script>
            // Load metrics on page load
            document.addEventListener('DOMContentLoaded', function() {
                loadMetrics();
                loadPayments();
            });
            
            // Load payment metrics
            async function loadMetrics() {
                try {
                    const response = await fetch('/pay/metrics/summary');
                    const metrics = await response.json();
                    
                    document.getElementById('total-payments').textContent = metrics.total_payments;
                    document.getElementById('total-amount').textContent = '$' + metrics.total_amount.toFixed(2);
                    document.getElementById('completed-payments').textContent = metrics.completed_payments;
                    document.getElementById('average-amount').textContent = '$' + metrics.average_amount.toFixed(2);
                } catch (error) {
                    console.error('Error loading metrics:', error);
                }
            }
            
            // Load payments table
            async function loadPayments() {
                try {
                    const response = await fetch('/pay?limit=50');
                    const payments = await response.json();
                    
                    const content = document.getElementById('payments-content');
                    
                    if (payments.length === 0) {
                        content.innerHTML = '<div class="loading">No payments found</div>';
                        return;
                    }
                    
                    let tableHTML = `
                        <table>
                            <thead>
                                <tr>
                                    <th>ID</th>
                                    <th>User ID</th>
                                    <th>Amount</th>
                                    <th>Currency</th>
                                    <th>Region</th>
                                    <th>Status</th>
                                    <th>Created</th>
                                </tr>
                            </thead>
                            <tbody>
                    `;
                    
                    payments.forEach(payment => {
                        const createdDate = new Date(payment.created_at).toLocaleDateString();
                        tableHTML += `
                            <tr>
                                <td>${payment.id}</td>
                                <td>${payment.user_id}</td>
                                <td>${payment.amount.toFixed(2)}</td>
                                <td>${payment.currency}</td>
                                <td>${payment.region}</td>
                                <td><span class="status ${payment.status}">${payment.status}</span></td>
                                <td>${createdDate}</td>
                            </tr>
                        `;
                    });
                    
                    tableHTML += '</tbody></table>';
                    content.innerHTML = tableHTML;
                    
                } catch (error) {
                    console.error('Error loading payments:', error);
                    document.getElementById('payments-content').innerHTML = 
                        '<div class="error">Error loading payments. Please try again.</div>';
                }
            }
            
            // Handle form submission
            document.getElementById('payment-form').addEventListener('submit', async function(e) {
                e.preventDefault();
                
                const formData = new FormData(e.target);
                const paymentData = {
                    user_id: formData.get('user_id'),
                    amount: parseFloat(formData.get('amount')),
                    region: formData.get('region'),
                    currency: formData.get('currency'),
                    status: formData.get('status')
                };
                
                try {
                    const response = await fetch('/pay', {
                        method: 'POST',
                        headers: {
                            'Content-Type': 'application/json',
                        },
                        body: JSON.stringify(paymentData)
                    });
                    
                    if (response.ok) {
                        const payment = await response.json();
                        e.target.reset();
                        
                        // Show success message
                        const successDiv = document.createElement('div');
                        successDiv.className = 'success';
                        successDiv.textContent = `Payment ${payment.id} created successfully!`;
                        document.querySelector('.controls').appendChild(successDiv);
                        
                        // Remove success message after 3 seconds
                        setTimeout(() => {
                            successDiv.remove();
                        }, 3000);
                        
                        // Refresh data
                        loadMetrics();
                        loadPayments();
                    } else {
                        const error = await response.json();
                        throw new Error(error.detail || 'Failed to create payment');
                    }
                } catch (error) {
                    console.error('Error creating payment:', error);
                    
                    // Show error message
                    const errorDiv = document.createElement('div');
                    errorDiv.className = 'error';
                    errorDiv.textContent = `Error: ${error.message}`;
                    document.querySelector('.controls').appendChild(errorDiv);
                    
                    // Remove error message after 5 seconds
                    setTimeout(() => {
                        errorDiv.remove();
                    }, 5000);
                }
            });
        </script>
    </body>
    </html>
    """
