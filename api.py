"""
FastAPI application with payment tracking endpoints.
"""

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import HTMLResponse
from typing import List, Optional, Dict, Any
from datetime import datetime
import sqlite3

from db import db_manager
from metrics import (
    Payment, PaymentCreate, PaymentUpdate, PaymentMetrics, 
    PaymentStatus, Currency, calculate_payment_metrics
)


app = FastAPI(
    title="Payment Tracking API",
    description="A simple API to track company payments",
    version="1.0.0"
)


def row_to_payment(row: sqlite3.Row) -> Payment:
    """Convert database row to Payment object."""
    return Payment(
        id=row['id'],
        user_id=row['user_id'],
        amount=row['amount'],
        region=row['region'],
        currency=Currency(row['currency']),
        status=PaymentStatus(row['status']),
        created_at=datetime.fromisoformat(row['created_at']) if row['created_at'] else None,
        updated_at=datetime.fromisoformat(row['updated_at']) if row['updated_at'] else None
    )


@app.get("/", response_class=HTMLResponse)
async def root() -> HTMLResponse:
    """Root endpoint that serves the dashboard."""
    from ui import get_dashboard_html
    return HTMLResponse(content=get_dashboard_html())


@app.post("/pay", response_model=Payment)
async def create_payment(payment_data: PaymentCreate) -> Payment:
    """
    Create a new payment record.
    
    Args:
        payment_data: Payment creation data
        
    Returns:
        Created payment object
        
    Raises:
        HTTPException: If payment creation fails
    """
    try:
        # Validate amount
        if payment_data.amount <= 0:
            raise HTTPException(status_code=400, detail="Amount must be positive")
        
        # Insert payment into database
        query = """
            INSERT INTO payments (user_id, amount, region, currency, status)
            VALUES (?, ?, ?, ?, ?)
        """
        params = (
            payment_data.user_id,
            payment_data.amount,
            payment_data.region,
            payment_data.currency.value,
            payment_data.status.value
        )
        
        payment_id = db_manager.execute_insert(query, params)
        
        # Retrieve the created payment
        query = "SELECT * FROM payments WHERE id = ?"
        rows = db_manager.execute_query(query, (payment_id,))
        
        if not rows:
            raise HTTPException(status_code=500, detail="Failed to retrieve created payment")
        
        return row_to_payment(rows[0])
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to create payment: {str(e)}")


@app.get("/pay", response_model=List[Payment])
async def get_payments(
    user_id: Optional[str] = Query(None, description="Filter by user ID"),
    status: Optional[PaymentStatus] = Query(None, description="Filter by payment status"),
    region: Optional[str] = Query(None, description="Filter by region"),
    currency: Optional[Currency] = Query(None, description="Filter by currency"),
    limit: int = Query(100, ge=1, le=1000, description="Maximum number of payments to return"),
    offset: int = Query(0, ge=0, description="Number of payments to skip")
) -> List[Payment]:
    """
    Retrieve payments with optional filtering.
    
    Args:
        user_id: Filter by user ID
        status: Filter by payment status
        region: Filter by region
        currency: Filter by currency
        limit: Maximum number of payments to return
        offset: Number of payments to skip
        
    Returns:
        List of payment objects
    """
    try:
        # Build query with filters
        query = "SELECT * FROM payments WHERE 1=1"
        params = []
        
        if user_id:
            query += " AND user_id = ?"
            params.append(user_id)
        
        if status:
            query += " AND status = ?"
            params.append(status.value)
        
        if region:
            query += " AND region = ?"
            params.append(region)
        
        if currency:
            query += " AND currency = ?"
            params.append(currency.value)
        
        query += " ORDER BY created_at DESC LIMIT ? OFFSET ?"
        params.extend([limit, offset])
        
        rows = db_manager.execute_query(query, tuple(params))
        return [row_to_payment(row) for row in rows]
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to retrieve payments: {str(e)}")


@app.get("/pay/{payment_id}", response_model=Payment)
async def get_payment(payment_id: int) -> Payment:
    """
    Retrieve a specific payment by ID.
    
    Args:
        payment_id: Payment ID
        
    Returns:
        Payment object
        
    Raises:
        HTTPException: If payment not found
    """
    try:
        query = "SELECT * FROM payments WHERE id = ?"
        rows = db_manager.execute_query(query, (payment_id,))
        
        if not rows:
            raise HTTPException(status_code=404, detail="Payment not found")
        
        return row_to_payment(rows[0])
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to retrieve payment: {str(e)}")


@app.put("/pay/{payment_id}", response_model=Payment)
async def update_payment(payment_id: int, payment_update: PaymentUpdate) -> Payment:
    """
    Update an existing payment.
    
    Args:
        payment_id: Payment ID
        payment_update: Payment update data
        
    Returns:
        Updated payment object
        
    Raises:
        HTTPException: If payment not found or update fails
    """
    try:
        # Check if payment exists
        query = "SELECT * FROM payments WHERE id = ?"
        rows = db_manager.execute_query(query, (payment_id,))
        
        if not rows:
            raise HTTPException(status_code=404, detail="Payment not found")
        
        # Build update query
        update_fields = []
        params = []
        
        if payment_update.user_id is not None:
            update_fields.append("user_id = ?")
            params.append(payment_update.user_id)
        
        if payment_update.amount is not None:
            if payment_update.amount <= 0:
                raise HTTPException(status_code=400, detail="Amount must be positive")
            update_fields.append("amount = ?")
            params.append(payment_update.amount)
        
        if payment_update.region is not None:
            update_fields.append("region = ?")
            params.append(payment_update.region)
        
        if payment_update.currency is not None:
            update_fields.append("currency = ?")
            params.append(payment_update.currency.value)
        
        if payment_update.status is not None:
            update_fields.append("status = ?")
            params.append(payment_update.status.value)
        
        if not update_fields:
            raise HTTPException(status_code=400, detail="No fields to update")
        
        update_fields.append("updated_at = CURRENT_TIMESTAMP")
        params.append(payment_id)
        
        query = f"UPDATE payments SET {', '.join(update_fields)} WHERE id = ?"
        affected_rows = db_manager.execute_update(query, tuple(params))
        
        if affected_rows == 0:
            raise HTTPException(status_code=404, detail="Payment not found")
        
        # Retrieve updated payment
        query = "SELECT * FROM payments WHERE id = ?"
        rows = db_manager.execute_query(query, (payment_id,))
        
        return row_to_payment(rows[0])
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to update payment: {str(e)}")


@app.delete("/pay/{payment_id}")
async def delete_payment(payment_id: int) -> Dict[str, str]:
    """
    Delete a payment.
    
    Args:
        payment_id: Payment ID
        
    Returns:
        Success message
        
    Raises:
        HTTPException: If payment not found or deletion fails
    """
    try:
        query = "DELETE FROM payments WHERE id = ?"
        affected_rows = db_manager.execute_update(query, (payment_id,))
        
        if affected_rows == 0:
            raise HTTPException(status_code=404, detail="Payment not found")
        
        return {"message": "Payment deleted successfully"}
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to delete payment: {str(e)}")


@app.get("/pay/metrics/summary", response_model=PaymentMetrics)
async def get_payment_metrics() -> PaymentMetrics:
    """
    Get payment metrics summary.
    
    Returns:
        Payment metrics object
    """
    try:
        query = "SELECT * FROM payments"
        rows = db_manager.execute_query(query)
        
        payments = [row_to_payment(row) for row in rows]
        return calculate_payment_metrics(payments)
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to calculate metrics: {str(e)}")


@app.get("/pay/metrics/by-region", response_model=Dict[str, int])
async def get_payments_by_region() -> Dict[str, int]:
    """
    Get payment count by region.
    
    Returns:
        Dictionary mapping regions to payment counts
    """
    try:
        query = "SELECT region, COUNT(*) as count FROM payments GROUP BY region"
        rows = db_manager.execute_query(query)
        
        return {row['region']: row['count'] for row in rows}
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get regional metrics: {str(e)}")


@app.get("/pay/metrics/by-currency", response_model=Dict[str, float])
async def get_payments_by_currency() -> Dict[str, float]:
    """
    Get total amount by currency.
    
    Returns:
        Dictionary mapping currencies to total amounts
    """
    try:
        query = "SELECT currency, SUM(amount) as total FROM payments GROUP BY currency"
        rows = db_manager.execute_query(query)
        
        return {row['currency']: row['total'] for row in rows}
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get currency metrics: {str(e)}")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
