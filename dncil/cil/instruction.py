from __future__ import annotations
from typing import TYPE_CHECKING, Any, Union, Optional, cast
from dncil.cil.enums import OpCodeValue, OperandType
if TYPE_CHECKING:
    from dncil.clr.local import Local
    from dncil.clr.token import Token
    from dncil.cil.opcode import OpCode
    from dncil.clr.argument import Argument

class Instruction:
    """store managed instruction"""

    def __init__(self):
        pass

    def __str__(self) -> str:
        pass

    def __repr__(self) -> str:
        pass

    def __int__(self) -> int:
        pass

    @property
    def mnemonic(self):
        pass

    @property
    def size(self) -> int:
        pass

    def get_mnemonic(self) -> str:
        pass

    def get_size(self) -> int:
        pass

    def get_opcode_size(self) -> int:
        pass

    def get_operand_size(self) -> int:
        pass

    def get_bytes(self) -> bytes:
        pass

    def get_opcode_bytes(self) -> bytes:
        pass

    def get_operand_bytes(self) -> bytes:
        pass

    def is_leave(self) -> bool:
        pass

    def is_br(self) -> bool:
        pass

    def is_br_false(self) -> bool:
        pass

    def is_br_true(self) -> bool:
        pass

    def is_cond_br(self) -> bool:
        pass

    def is_ldstr(self) -> bool:
        pass

    def is_ldc(self) -> bool:
        pass

    def get_ldc(self) -> Union[int, float, None]:
        pass

    def is_ldarg(self) -> bool:
        pass

    def get_ldarg(self) -> Optional[Argument]:
        pass

    def is_starg(self) -> bool:
        pass

    def get_starg(self) -> Optional[Argument]:
        pass

    def is_ldloc(self) -> bool:
        pass

    def get_ldoc(self) -> Optional[Local]:
        pass

    def is_stloc(self) -> bool:
        pass

    def get_stloc(self) -> Optional[Local]:
        pass
