from typing import List, Literal
from pydantic import BaseModel, Field


class CreditCardSchema(BaseModel):
    card_id: str = Field(..., description="Unique identifier for the credit card")
    card_name: str = Field(..., description="Card Name of given bank")
    issuer: str = Field(..., description="Bank or financial institution issuing the card")
    category: List[str] = Field(..., description="Card categories such as Travel, Premium,shopping")
    annual_fee: int = Field(..., description="Annual fee in INR")
    lounge_access: Literal["none", "limited", "unlimited"] = Field(
        ..., description="Airport lounge access level"
    )
    income_min: int = Field(..., description="Minimum annual income required in INR")
    reward_type: Literal["cashback", "points", "air_miles"] = Field(
        ..., description="Primary reward type"
    )
    forex_markup: float = Field(..., description="Foreign currency markup percentage")
    credit_level: Literal["basic", "mid", "premium", "super_premium"] = Field(
        ..., description="Credit card tier"
    )



class CreditCardProfile(BaseModel):
    best_for: str = Field(..., description="Primary use case of the credit card")
    target_user_level: Literal["Beginner", "Mid", "Premium"] = Field(
        ..., description="Target customer segment"
    )
    credit_score_band: str = Field(
        ..., description="Recommended credit score range"
    )
    income_band: str = Field(
        ..., description="Income eligibility band"
    )
    is_bank_customer_only: bool = Field(
        ..., description="Whether card is restricted to existing bank customers"
    )
    annual_fees: int = Field(
        ..., description="Annual fee in INR"
    )
    
