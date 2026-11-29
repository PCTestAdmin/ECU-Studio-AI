"""ECU identification from stored markers and the measured support matrix."""
import os
os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
import json
from ecu_studio.core.model import BinaryImage
from ecu_studio.core.identification import identify
from ecu_studio.core import support


def _image(*chunks):
    buf = bytearray(0x4000)
    pos = 0x100
    for c in chunks:
        buf[pos:pos + len(c)] = c
        pos += len(c) + 0x200
    return BinaryImage(bytes(buf))


def test_bosch_epk_names_the_family_with_its_offset():
    ident = identify(_image(b'33/1/EDC17_CP09/11/P_574//V8KB///'))
    assert ident.family == 'EDC17CP09'
    assert ident.family_evidence == 'Bosch-EPK @ 0x100'
    assert ident.epk.startswith('33/1/EDC17_CP09')


def test_bosch_notation_is_normalised():
    assert identify(_image(b'55/1/MED91/5/4420.01//D915A/')).family == 'MED9.1'
    assert identify(_image(b'40/1/ME7.5/3/4019.20//24B/')).family == 'ME7.5'


def test_placeholder_epk_and_two_family_names_stay_ambiguous():
    # BMW EDC16 dumps: placeholder EPK and both C31 and C35 in plain text.
    ident = identify(_image(b'99/1/EDC16C31/999/X000/X/0X0000_000/______', b'EDC16C35', b'EDC16C31'))
    assert ident.family is None and ident.ambiguous == ['EDC16C31', 'EDC16C35']
    assert 'mehrdeutig' in ident.summary()


def test_hardware_software_and_part_numbers():
    ident = identify(_image(b'1037370888' + b'0281011964', b'8V0907404A', b'5WK90027'))
    assert ident.hardware == ['0281011964', '5WK90027'] and ident.software == ['1037370888']
    assert ident.part_numbers == ['8V0907404A']
    assert all(m.offset >= 0x100 for m in ident.markers)


def test_no_markers_means_no_identity():
    ident = identify(BinaryImage(bytes(range(256)) * 64))
    assert ident.family is None and not ident.ambiguous and not ident.hardware
    assert 'keine Kennung' in ident.summary()


def test_continental_plain_text_names_and_parent_lookup():
    assert identify(_image(b'SIMOS 18.1')).family == 'SIMOS18.1'
    assert identify(_image(b'SID807EVO')).family == 'SID807EVO'
    assert identify(_image(b'MG1CS002')).family == 'MG1CS002'
    assert identify(_image(b'xxSIDE')).family is None                 # no digits, no family
    assert 'Simos 18.1' in support.lookup('SIMOS18.1').family          # own variant entry since 1.22
    assert support.lookup('MED17.1.62.9').family == 'Bosch MED17.1.62'


def test_identification_levels_and_reasons():
    epk = identify(_image(b'33/1/EDC17_CP09/11/P_574//V8KB///', b'EDC17'))
    assert epk.level == 'eindeutig' and 'Bosch-EPK' in epk.level_reason
    text = identify(_image(b'SIMOS 18.1'))
    assert text.family == 'SIMOS18.1' and text.level == 'wahrscheinlich'
    assert 'keine Kennung mit Softwarestand' in text.level_reason
    two = identify(_image(b'99/1/EDC16C31/999/X000/X/0X0000_000/______', b'EDC16C35', b'EDC16C31'))
    assert two.level == 'mehrdeutig'
    assert identify(BinaryImage(bytes(range(256)) * 64)).level == 'unbekannt'


def test_epk_contradicted_by_plain_text_is_ambiguous():
    ident = identify(_image(b'55/1/MED91/5/4420.01//D915A/', b'EDC17C46'))
    assert ident.family is None and ident.level == 'mehrdeutig'
    assert ident.ambiguous == ['MED9.1', 'EDC17C46'] and 'Klartext nennt EDC17C46' in ident.level_reason
    # A refinement of the same family is no contradiction.
    assert identify(_image(b'40/1/ME7.5/3/4019.20//24B/', b'ME7')).level == 'eindeutig'


def test_epk_naming_only_the_family_start_is_refined_by_the_plain_text():
    # MEVD17.2.3: the EPK names only "MEVD", the plain text names the variant once.
    ident = identify(_image(b'40/1/MEVD/12///123456A7_100_200_300///', b'MEVD17.2.3'))
    assert ident.family == 'MEVD17.2.3' and ident.level == 'eindeutig'
    assert 'EPK nennt MEVD' in ident.family_evidence
    # two different continuations: no choice is made
    two = identify(_image(b'40/1/MEVD/12///123456A7_100_200_300///', b'MEVD17.2.3', b'MEVD17.4.6'))
    assert two.family != 'MEVD17.2.3' and two.family != 'MEVD17.4.6'
    # a shorter plain text never changes a more specific EPK
    assert identify(_image(b'40/1/ME7.5/3/4019.20//24B/', b'ME7')).family == 'ME7.5'


def test_platform_epk_project_gives_an_alternative_not_a_family():
    ident = identify(_image(b'40/1/MED17/11/MEVD172X//1234567A/Abc12//'))
    assert ident.family == 'MED17'
    assert [f for f, _ in ident.alternatives] == ['MEVD17.2']
    assert 'kein Klartext' in ident.alternatives[0][1] and 'Alternative MEVD17.2' in ident.summary()
    confirmed = identify(_image(b'40/1/MED17/11/MEVD172X//1234567A/Abc12//', b'MEVD17.2'))
    assert confirmed.family == 'MEVD17.2' and not confirmed.alternatives


def test_no_markers_no_alternatives():
    ident = identify(BinaryImage(bytes(range(256)) * 64))
    assert ident.family is None and ident.alternatives == []
