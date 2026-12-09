from decimal import Decimal
import pytest
from core import Plan, process_message

BASE = Plan(Decimal('100000'), Decimal('20000'), 8)

@pytest.mark.parametrize('message,expected', [
    ('My savings target is ₹1,00,000. I have already saved ₹20,000, and I want to achieve this in 8 months.',
     (Decimal('100000'), Decimal('20000'), 8, Decimal('10000'), Decimal('20'))),
    ('Change my savings target to ₹1,20,000.',
     (Decimal('120000'), Decimal('20000'), 8, Decimal('12500'), Decimal('16.66666666666666666666666667'))),
    ('I have now saved ₹40,000.',
     (Decimal('100000'), Decimal('40000'), 8, Decimal('7500'), Decimal('40'))),
    ('I want to achieve my goal in 10 months instead.',
     (Decimal('100000'), Decimal('20000'), 10, Decimal('8000'), Decimal('20'))),
])
def test_main_scenarios(message, expected):
    state, _ = process_message(BASE, message)
    target, current, months, monthly, progress = expected
    assert (state.target, state.current, state.months) == (target, current, months)
    assert state.summary()['monthly'] == monthly
    assert abs(state.summary()['progress'] - progress) < Decimal('0.0001')


def test_missing_information():
    state, reply = process_message(Plan(), 'I want to save ₹1,50,000.')
    assert state.target == 150000
    assert state.current is None and state.months is None
    assert 'current savings' in reply and 'number of months' in reply


def test_invalid_timeline_preserves_state():
    state, reply = process_message(BASE, 'I want to achieve my savings goal in 0 months.')
    assert state == BASE
    assert 'at least 1' in reply


def test_achieved_without_timeline():
    state, reply = process_message(Plan(), 'My target is ₹2,00,000 and I have already saved ₹2,00,000.')
    assert state.summary()['remaining'] == 0
    assert state.summary()['progress'] == 100
    assert state.summary()['monthly'] == 0
    assert 'Goal achieved' in reply


def test_exceeded_target():
    state, reply = process_message(Plan(Decimal('100'), Decimal('150'), 2), 'In 4 months')
    assert state.summary()['monthly'] == 0
    assert state.summary()['progress'] == 100


@pytest.mark.parametrize('message', ['Target is -100', 'in -2 months', 'in 1.5 months'])
def test_invalid_inputs_are_atomic(message):
    state, reply = process_message(BASE, message)
    assert state == BASE
    assert 'not been changed' in reply


def test_multi_turn_context():
    state = Plan()
    for msg in ('I want to save ₹100000', 'I have saved ₹20000', 'in 8 months', 'Change my savings target to ₹120000'):
        state, _ = process_message(state, msg)
    assert state.summary()['monthly'] == 12500
    assert state.current == 20000 and state.months == 8


def test_ambiguous_message_does_not_modify():
    state, _ = process_message(BASE, 'Make it 50000')
    assert state == BASE
