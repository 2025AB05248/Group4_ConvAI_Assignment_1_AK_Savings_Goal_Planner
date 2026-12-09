"""Pure, testable savings planning and conversational state logic."""
from __future__ import annotations
from dataclasses import dataclass, asdict
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
import re
from typing import Optional

# ============================================================
# SAVINGS PLAN - DATA MODEL AND CALCULATION LOGIC
# ============================================================
# Purpose:
#   1. Store the user's savings planning parameters.
#   2. Calculate the remaining savings amount.
#   3. Calculate the required monthly savings contribution.
#   4. Calculate the savings goal completion percentage.
#   5. Identify whether the savings goal has been achieved.
#   6. Identify missing inputs required for savings planning.
#
# The Plan class maintains the following parameters:
#   target  : Total savings amount the user wants to achieve.
#   current : Amount already saved by the user.
#   months  : Number of months available to achieve the goal.
#
# Decimal is used for monetary calculations to maintain
# numerical precision and avoid floating-point inaccuracies.
# ============================================================
@dataclass
class Plan:
    target: Optional[Decimal] = None
    current: Optional[Decimal] = None
    months: Optional[int] = None

    def summary(self) -> dict:
        if self.target is None or self.current is None:
            return {}
        remaining = max(Decimal('0'), self.target - self.current)
        progress = min(Decimal('100'), self.current / self.target * 100) if self.target > 0 else Decimal('100')
        monthly = Decimal('0') if remaining == 0 else (remaining / self.months if self.months is not None and self.months > 0 else None)
        return {'target': self.target, 'current': self.current, 'months': self.months,
                'remaining': remaining, 'monthly': monthly, 'progress': progress,
                'achieved': remaining == 0}

    def missing(self) -> list[str]:
        return [name for name in ('target', 'current', 'months') if getattr(self, name) is None]

# ============================================================
# CURRENCY FORMATTING UTILITY
# ============================================================
# Purpose:
#   1. Convert Decimal values into Indian Rupee format.
#   2. Round monetary values to two decimal places.
#   3. Apply ROUND_HALF_UP rounding for financial calculations.
#   4. Add the Indian Rupee (₹) currency symbol.
#   5. Improve readability by adding thousands separators.
#
# Example:
#   Input  : Decimal('12500.567')
#   Output : ₹12,500.57
# ============================================================
def money(value: Decimal) -> str:
    return f"₹{value.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP):,.2f}"

# Explicit labels and common natural-language expressions. This is a local,
# rule-based conversational interface; it does not call a remote LLM.
AMOUNT = r'(?:₹\s*|rs\.?\s*|inr\s*)?(-?\d[\d,]*(?:\.\d+)?)'
TARGET = [rf'(?:target|goal)(?:\s+(?:amount|is|of|to))?\s*(?:is|to|of|:|=)?\s*{AMOUNT}',
          rf'(?:want|need|plan)\s+to\s+save\s*{AMOUNT}',
          rf'(?:save|saving)\s+target\s*(?:is|to|of|:)?\s*{AMOUNT}']
CURRENT = [rf'(?:already\s+saved|have\s+now\s+saved|have\s+already\s+saved|have\s+saved|currently\s+saved|current\s+savings|saved\s+so\s+far)\s*(?:is|of|:|=)?\s*{AMOUNT}',
           rf'(?:my\s+)?savings\s+(?:are|is|balance\s+is)\s*{AMOUNT}']
MONTHS = [r'(?:in|within|over|for|timeline\s*(?:is|to|:)?|deadline\s*(?:is|to|:)?|time\s*(?:is|to|:)?|months\s*(?:is|to|:)?|achieve\s+(?:this|my\s+goal)\s+in)\s*(-?\d+(?:\.\d+)?)\s*months?\b',
          r'\b(-?\d+(?:\.\d+)?)\s*months?\b']

# ============================================================
# REGULAR EXPRESSION PATTERN MATCHING
# ============================================================
# Purpose:
#   1. Identify savings-related values from user messages.
#   2. Match predefined regular expression patterns.
#   3. Extract numerical values from natural-language input.
#   4. Support case-insensitive matching.
#   5. Return None when no matching pattern is identified.
#
# Example:
#   User Input : "My target is ₹100000"
#   Pattern    : Target amount extraction pattern
#   Output     : "100000"
# ============================================================
def _match(patterns: list[str], text: str) -> Optional[str]:
    for pattern in patterns:
        found = re.search(pattern, text, re.IGNORECASE)
        if found:
            return found.group(1)
    return None

# ============================================================
# 2. MONETARY INPUT CONVERSION AND VALIDATION
# ============================================================
# Purpose:
#   1. Convert extracted numeric strings into Decimal values.
#   2. Remove thousands separators before conversion.
#   3. Reject invalid numeric formats.
#   4. Reject negative savings amounts.
#   5. Reject non-finite values such as NaN and Infinity.
#   6. Return a validated Decimal value for calculations.
#
# Example:
#   Input  : "1,00,000"
#   Output : Decimal('100000')
# ============================================================

def _parse_decimal(raw: str) -> Decimal:
    try:
        value = Decimal(raw.replace(',', ''))
    except InvalidOperation as exc:
        raise ValueError('Please provide a valid numeric amount.') from exc
    if not value.is_finite() or value < 0:
        raise ValueError('Savings amounts cannot be negative.')
    return value


def process_message(plan: Plan, message: str) -> tuple[Plan, str]:
    """Return a NEW state and reply. Reject invalid/ambiguous turns atomically."""
    text = message.strip().lower()
    if not text:
        return plan, 'Please enter your savings goal, current savings, or timeline.'
    raw = {'target': _match(TARGET, text), 'current': _match(CURRENT, text),
           'months': _match(MONTHS, text)}
    # Disallow unsupported ambiguous monetary statements instead of guessing.
    if not any(value is not None for value in raw.values()):
        return plan, ('I could not identify a savings parameter. Try “My target is ₹100000”, '
                      '“I have saved ₹20000”, or “In 8 months”.')
    changes = {}
    try:
        for field in ('target', 'current'):
            if raw[field] is not None:
                changes[field] = _parse_decimal(raw[field])
        if 'target' in changes and changes['target'] <= 0:
            raise ValueError('Target amount must be greater than zero.')
        if raw['months'] is not None:
            parsed = Decimal(raw['months'])
            if parsed != parsed.to_integral_value() or parsed < 1:
                raise ValueError('Your timeline must be at least 1 whole month.')
            changes['months'] = int(parsed)
    except (ValueError, InvalidOperation) as exc:
        return plan, f'{exc} Your existing savings plan has not been changed.'
    new = Plan(**{**asdict(plan), **changes})
    if new.target is not None and new.current is not None and new.current >= new.target:
        return new, (
            f"🎉 **Goal Achieved!**\n\n"
            f"🎯 **Target:** {money(new.target)}\n\n"
            f"💰 **Current Savings:** {money(new.current)}\n\n"
            f"💵 **Remaining Amount:** ₹0.00\n\n"
            f"📅 **Monthly Contribution:** ₹0.00\n\n"
            f"📊 **Progress:** 100%"
        )
    if new.missing():
        labels = {'target': 'target amount', 'current': 'current savings', 'months': 'number of months'}
        needed = ', '.join(labels[key] for key in new.missing())
        return new, f'Updated {", ".join(changes)}. Please provide: {needed}.'
    info = new.summary()
    return new, (
        f"📋 **Your Savings Plan**\n\n"
        f"🎯 **Target:** {money(new.target)}\n\n"
        f"💰 **Current Savings:** {money(new.current)}\n\n"
        f"💵 **Remaining Amount:** {money(info['remaining'])}\n\n"
        f"📅 **Timeline:** {new.months} months\n\n"
        f"💳 **Monthly Contribution:** {money(info['monthly'])}\n\n"
        f"📊 **Progress:** {info['progress']:.2f}%"
       )
