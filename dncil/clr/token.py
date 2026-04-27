from __future__ import annotations

class Token(object):
    """store managed token"""
    RID_MASK: int = 16777215
    RID_MAX: int = RID_MASK
    TABLE_SHIFT: int = 24

    def __init__(self, value: int):
        pass

    @property
    def rid(self) -> int:
        pass

    @property
    def table(self) -> int:
        pass

    def __str__(self) -> str:
        pass

    def __repr__(self) -> str:
        pass

    def __int__(self) -> int:
        pass

    def __eq__(self, other: object) -> bool:
        pass

    def __hash__(self) -> int:
        pass

class InvalidToken(Token):
    """store invalid managed token"""

    def __init__(self, value: int):
        pass

    def __str__(self) -> str:
        pass

class StringToken(Token):
    """store string managed token"""

    def __init__(self, value: int):
        pass

    def __str__(self) -> str:
        pass
