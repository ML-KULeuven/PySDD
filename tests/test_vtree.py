from pysdd.sdd import SddManager, Vtree
from pysdd.iterator import SddIterator
import sys
import os
import logging
from pathlib import Path
from array import array

import pytest


logger = logging.getLogger("pysdd")
directory = None
counter = 0


def test_dot():
    vtree = Vtree(var_count=4, var_order=[1, 2, 3, 4], vtree_type="right")
    if directory is not None:
        with (directory / "vtree1.gv").open("w") as ofile:
            s = vtree.dot()
            print(s, file=ofile)
        with (directory / "vtree2.gv").open("w") as ofile:
            s = vtree.dot2()
            print(s, file=ofile)


@pytest.mark.parametrize("var_order", [
    [1, 1], [0, 2], [1, 3], [1], [1, 2, 3], [],
    array('q', [1, 1]),
])
def test_invalid_var_order(var_order):
    with pytest.raises(ValueError, match="var_order"):
        Vtree(var_count=2, var_order=var_order)


@pytest.mark.parametrize("var_order", [[2, 1], array('q', [2, 1])])
def test_valid_var_order(var_order):
    vtree = Vtree(var_count=2, var_order=var_order)
    manager = SddManager.from_vtree(vtree)
    assert list(manager.var_order()) == [2, 1]
    a, b = manager.vars
    wmc = (a | b).wmc(log_mode=False)
    assert wmc.propagate() == 3.0


if __name__ == "__main__":
    logger.setLevel(logging.DEBUG)
    sh = logging.StreamHandler(sys.stdout)
    logger.addHandler(sh)
    directory = Path(os.environ.get('TESTDIR', Path(__file__).parent))
    print(f"Saving files to {directory}")
    test_dot()
