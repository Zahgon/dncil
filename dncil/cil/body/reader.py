from __future__ import annotations
import io
import abc
import struct
from typing import TYPE_CHECKING, Any, Dict, List, Tuple, Union, Callable, Optional, cast
if TYPE_CHECKING:
    from dncil.cil.opcode import OpCode
from dncil.cil.body import CilMethodBody
from dncil.cil.error import MethodBodyFormatError
from dncil.clr.local import Local
from dncil.clr.token import Token, StringToken
from dncil.cil.opcode import OpCodes, OpCodeValue, OperandType
from dncil.clr.argument import Argument
from dncil.cil.instruction import Instruction
CIL_OPCODES = OpCodes()

class CilMethodBodyReaderBase(abc.ABC):
    """abstract class for reading managed method body"""

    @abc.abstractmethod
    def read(self, n: int) -> bytes:
        pass

    @abc.abstractmethod
    def tell(self) -> int:
        pass

    @abc.abstractmethod
    def seek(self, rva: int) -> int:
        pass

    def _unpack(self, data_format: str) -> Tuple[Union[int, float], bytes]:
        pass

    def is_arg_operand_instruction(self, insn: Instruction) -> bool:
        pass

    def read_uint8(self) -> Tuple[int, bytes]:
        pass

    def read_int8(self) -> Tuple[int, bytes]:
        pass

    def read_uint16(self) -> Tuple[int, bytes]:
        pass

    def read_int16(self) -> Tuple[int, bytes]:
        pass

    def read_uint32(self) -> Tuple[int, bytes]:
        pass

    def read_int32(self) -> Tuple[int, bytes]:
        pass

    def read_uint64(self) -> Tuple[int, bytes]:
        pass

    def read_int64(self) -> Tuple[int, bytes]:
        pass

    def read_float32(self) -> Tuple[float, bytes]:
        pass

    def read_double64(self) -> Tuple[float, bytes]:
        pass

    def read_inline_br_target(self, insn: Instruction) -> Tuple[int, bytes]:
        pass

    def read_inline_field(self, insn: Instruction) -> Tuple[Token, bytes]:
        pass

    def read_inline_i(self, insn: Instruction) -> Tuple[int, bytes]:
        pass

    def read_inline_i8(self, insn: Instruction) -> Tuple[int, bytes]:
        pass

    def read_inline_method(self, insn: Instruction) -> Tuple[Token, bytes]:
        pass

    def read_inline_none(self, insn: Instruction) -> Tuple[None, bytes]:
        pass

    def read_inline_phi(self, insn: Instruction) -> Tuple[None, bytes]:
        pass

    def read_inline_r(self, insn: Instruction) -> Tuple[float, bytes]:
        pass

    def read_inline_sig(self, insn: Instruction) -> Tuple[Token, bytes]:
        pass

    def read_inline_string(self, insn: Instruction) -> Tuple[Token, bytes]:
        pass

    def read_inline_switch(self, insn: Instruction) -> Tuple[list, bytes]:
        pass

    def read_inline_tok(self, insn: Instruction) -> Tuple[Token, bytes]:
        pass

    def read_inline_type(self, insn: Instruction) -> Tuple[Token, bytes]:
        pass

    def read_inline_var(self, insn: Instruction) -> Tuple[Union[Local, Argument], bytes]:
        pass

    def read_short_inline_br_target(self, insn: Instruction) -> Tuple[int, bytes]:
        pass

    def read_short_inline_i(self, insn: Instruction) -> Tuple[int, bytes]:
        pass

    def read_short_inline_r(self, insn: Instruction) -> Tuple[float, bytes]:
        pass

    def read_short_inline_var(self, insn: Instruction) -> Tuple[Union[Local, Argument], bytes]:
        pass

    def read_instruction(self, off: int=0) -> Instruction:
        pass

    def read_opcode(self) -> Tuple[OpCode, bytes]:
        pass

    def read_operand(self, insn: Instruction) -> Tuple[Union[Token, Local, Argument, list, float, int, None], bytes]:
        pass

class CilMethodBodyReaderBytes(CilMethodBodyReaderBase):
    """bytestream impl for abstract CilMethodBodyReaderBase"""

    def __init__(self, bs: bytes):
        pass

    def read(self, n: int) -> bytes:
        pass

    def tell(self) -> int:
        pass

    def seek(self, loc: int) -> int:
        pass

def read_method_body_from_bytes(bio: bytes) -> CilMethodBody:
    pass
