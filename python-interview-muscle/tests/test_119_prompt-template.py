from __future__ import annotations
from muscle.solutions.ai_python import *  # noqa: F403

def test_prompt_template():
    assert render('Hi {name}, {x}', name='Ada') == 'Hi Ada, {x}'
