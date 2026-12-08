"""CodeQL py/redos (#6): the C/C++ declaration pattern of tools/open_corpus must not backtrack exponentially."""
from __future__ import annotations

import random
import time

from ecu_studio.tools import open_corpus


def test_hostile_input_from_the_alert_finishes_quickly():
    # 'int 0[' + ' ][' * 24 took 5.4 s with the old pattern (x4 per two repetitions); the new one stays linear.
    for text in ('int 0[' + ' ][' * 20000, 'int 0[' + ' ' * 5000, 'int a' + '[ ]' * 3000 + ' ' * 3000,
                 'int a[' + ' \t' * 4000 + 'x'):
        start = time.perf_counter()
        assert list(open_corpus._CPP_DECL.finditer(text)) == []
        assert time.perf_counter() - start < 1.0


def test_generated_declarations_give_type_name_and_dimensions():
    rng = random.Random(6)
    types = ['int', 'uint8_t', 'int16_t', 'float', 'scaled_channel<uint16_t, 10>', 'char']
    blanks = ['', ' ', '  ', '\t', '\n ']
    for _ in range(3000):
        dims = ''.join('[' + rng.choice(blanks) + rng.choice(['', '8', 'N_RPM', '16']) + rng.choice(blanks) + ']'
                       for _ in range(rng.randint(1, 3)))
        kind, name = rng.choice(types), rng.choice(['fuelTable', 'ign_rpm_bins', 'x'])
        text = (rng.choice(['', 'static ', 'static const ', 'const constexpr ']) + kind + ' ' + name
                + rng.choice(blanks) + dims + rng.choice(blanks) + '= {' + rng.choice(['1, 2', '', '{1}']) + '};')
        assert [m.groups() for m in open_corpus._CPP_DECL.finditer(text)] == [(kind, name, dims)], text
