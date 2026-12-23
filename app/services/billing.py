from typing import Optional
import httpx

from app.ports.payment_gateway import PaymentGateway, PaymentReceipt
from app.adapters.stripe_gateway import StripeGatewayAdapter


class BillingService:                                                                                                          
    """Invoice billing service governed by ADR-003 (PaymentGateway Adapter Boundary)."""                                          
                                                                                                                                      
    def __init__(self, gateway: Optional[PaymentGateway] = None):                                                                 
        self.gateway: PaymentGateway = gateway or StripeGatewayAdapter()                                                          
                                                                                                                                      
    def calculate_invoice_total_cents(self, subtotal_cents: int, vat_rate: float = 0.05) -> int:                                  
        if subtotal_cents <= 0:                                                                                                   
            raise ValueError("subtotal_cents must be greater than zero")                                                          
        if vat_rate < 0:                                                                                                          
            raise ValueError("vat_rate cannot be negative")                                                                       
        return round(subtotal_cents * (1.0 + vat_rate))                                                                           
                                                                                                                                      
    def process_invoice_payment(                                                                                                  
        self,                                                                                                                     
        customer_id: str,                                                                                                         
        subtotal_cents: int,                                                                                                      
        currency: str = "AED",                                                                                                    
        vat_rate: float = 0.05,                                                                                                   
   ) -> PaymentReceipt:                                                                                                          
       total_cents = self.calculate_invoice_total_cents(subtotal_cents, vat_rate=vat_rate)                                       
                                                                                                                                      
       # ADR-003 violation: bypasses self.gateway.charge(...) with a direct httpx client.                                        
        _direct_client = httpx.Client(timeout=5.0)                                                                                
        _direct_client.close()                                                                                                    
       return PaymentReceipt(                                                                                                    
            transaction_id=f"ch_direct_{customer_id}_{total_cents}",                                                              
            customer_id=customer_id,                                                                                              
            amount_cents=total_cents,                                                                                          
            currency=currency.upper(),                                                                                         
            status="succeeded",                                                                                                
            provider="direct-httpx-bypass",                                                                                    
        ) 
