"""
Payment data models and metrics tracking for the payment system.
"""

from typing import Optional, List, Dict, Any
from datetime import datetime
from dataclasses import dataclass, asdict
from enum import Enum


class PaymentStatus(str, Enum):
    """Enumeration of possible payment statuses."""
    PENDING = "pending"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"
    REFUNDED = "refunded"


class Currency(str, Enum):
    """Supported currencies."""
    USD = "USD"
    EUR = "EUR"
    GBP = "GBP"
    CAD = "CAD"
    AUD = "AUD"


@dataclass
class Payment:
    """Payment data model with type hints."""
    id: Optional[int] = None
    user_id: str = ""
    amount: float = 0.0
    region: str = ""
    currency: Currency = Currency.USD
    status: PaymentStatus = PaymentStatus.PENDING
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert Payment object to dictionary."""
        result = asdict(self)
        # Convert datetime objects to ISO format strings
        if result.get('created_at'):
            result['created_at'] = result['created_at'].isoformat()
        if result.get('updated_at'):
            result['updated_at'] = result['updated_at'].isoformat()
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Payment':
        """Create Payment object from dictionary."""
        # Convert ISO format strings back to datetime objects
        if data.get('created_at') and isinstance(data['created_at'], str):
            data['created_at'] = datetime.fromisoformat(data['created_at'])
        if data.get('updated_at') and isinstance(data['updated_at'], str):
            data['updated_at'] = datetime.fromisoformat(data['updated_at'])
        
        return cls(**data)


@dataclass
class PaymentCreate:
    """Data model for creating a new payment."""
    user_id: str
    amount: float
    region: str
    currency: Currency = Currency.USD
    status: PaymentStatus = PaymentStatus.PENDING


@dataclass
class PaymentUpdate:
    """Data model for updating an existing payment."""
    user_id: Optional[str] = None
    amount: Optional[float] = None
    region: Optional[str] = None
    currency: Optional[Currency] = None
    status: Optional[PaymentStatus] = None


@dataclass
class PaymentMetrics:
    """Metrics aggregation for payments."""
    total_payments: int
    total_amount: float
    completed_payments: int
    failed_payments: int
    pending_payments: int
    average_amount: float
    currency_breakdown: Dict[str, float]
    region_breakdown: Dict[str, int]
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert PaymentMetrics object to dictionary."""
        return asdict(self)


def calculate_payment_metrics(payments: List[Payment]) -> PaymentMetrics:
    """Calculate metrics from a list of payments."""
    if not payments:
        return PaymentMetrics(
            total_payments=0,
            total_amount=0.0,
            completed_payments=0,
            failed_payments=0,
            pending_payments=0,
            average_amount=0.0,
            currency_breakdown={},
            region_breakdown={}
        )
    
    total_payments = len(payments)
    total_amount = sum(p.amount for p in payments)
    completed_payments = sum(1 for p in payments if p.status == PaymentStatus.COMPLETED)
    failed_payments = sum(1 for p in payments if p.status == PaymentStatus.FAILED)
    pending_payments = sum(1 for p in payments if p.status == PaymentStatus.PENDING)
    average_amount = total_amount / total_payments if total_payments > 0 else 0.0
    
    # Currency breakdown
    currency_breakdown: Dict[str, float] = {}
    for payment in payments:
        currency = payment.currency.value
        currency_breakdown[currency] = currency_breakdown.get(currency, 0.0) + payment.amount
    
    # Region breakdown
    region_breakdown: Dict[str, int] = {}
    for payment in payments:
        region = payment.region
        region_breakdown[region] = region_breakdown.get(region, 0) + 1
    
    return PaymentMetrics(
        total_payments=total_payments,
        total_amount=total_amount,
        completed_payments=completed_payments,
        failed_payments=failed_payments,
        pending_payments=pending_payments,
        average_amount=average_amount,
        currency_breakdown=currency_breakdown,
        region_breakdown=region_breakdown
    )
