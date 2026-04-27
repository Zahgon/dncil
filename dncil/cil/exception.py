from __future__ import annotations
from typing import TYPE_CHECKING, Optional
from dncil.cil.enums import ExceptionHandlerType
if TYPE_CHECKING:
    from dncil.clr.token import Token

class ExceptionHandler:
    """store managed method exception handler"""
    TINY_SIZE = 12
    FAT_SIZE = 24

    def __init__(self, exception_type: int):
        pass

    def is_catch(self) -> bool:
        pass

    def is_filter(self) -> bool:
        pass

    def is_finally(self) -> bool:
        pass

    def is_fault(self) -> bool:
        pass
