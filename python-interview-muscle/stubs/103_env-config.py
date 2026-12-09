"""
103. Env config with coercion
Track: backend | Difficulty: easy

Java trap: @Value / Typesafe config — parse env with defaults.

get_env(name, default=None, type_=str) reads os.environ.
type_ in {str,int,float,bool}. bool accepts true/false/1/0 case-insensitive.
Missing → default; if default is None and missing → KeyError.
"""
from __future__ import annotations

def get_env(name, default=None, type_=str):
    raise NotImplementedError
