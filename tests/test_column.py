import pytest

from pymsi.column import Column


@pytest.mark.parametrize("bits", [0x1500, 0x1501, 0x1502])
def test_narrow_integer_column_is_two_bytes(bits):
    column = Column("ReturnCode", bits)

    assert (column.type, column.width(long_string_refs=False)) == ("i16", 2)
    assert column.nullable
