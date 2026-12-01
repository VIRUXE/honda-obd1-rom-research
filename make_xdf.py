"""A TunerPro definition (XDF) from a maps file.

usage: make_xdf.py <maps.toml> <extra.toml>... <out.xdf>
       make_xdf.py <maps.toml> <extra.toml>... --read <rom.bin>

The first form writes the XDF. The second prints what the XDF's equations give for a ROM image,
to compare with what TunerPro shows.

From the maps file: tables of one-byte cells at fixed addresses, with axes stored as bytes or
log-bytes and with the column multipliers in the row after the last, and the sum-to-zero
checksum. A maps file that uses anything else is refused. The extra file adds what the maps files do not
describe: more maps (in the form the maps files use), switches, single values, curves of (breakpoint,
value) entries, small grids and blocks of bytes shown as stored. Needs Python 3.11 or later.
"""
import math
import sys
import tomllib
import typing
import zlib
from xml.sax.saxutils import escape, quoteattr

# How TunerPro writes the choices this script uses, read from definitions it saved.
OUTPUT_FLOAT, OUTPUT_INTEGER, OUTPUT_HEX, OUTPUT_STRING = 1, 2, 3, 4
LABELS_FROM_BIN = 1
CHECKSUM_NEGATED_SUM = 1
LOW_BYTE_FIRST = "0x02"

# The low-cam rpm code: doubles every 64 steps from 500 rpm, linear in between.
def rpm_code_equation(b="X", scale=500):
    """The low-cam rpm code as TunerPro must have it: the engine speed doubles every 64 steps and is
    evenly spaced in between. Written as one straight piece per octave, chosen by comparisons, and
    not with FLOOR and %: TunerPro 6.0 cannot turn the FLOOR form round to store a typed speed (it
    saved FFh for 1100 rpm), while with this form it stores the nearest step (1100 rpm -> 46h,
    777 rpm -> 23h, 2500 rpm -> 90h; checked in the hidden TunerPro, 2026-11-29). A code of 256 (a
    stored zero after the first breakpoint) falls in the last piece and gives 8 x scale."""
    pieces = []
    for k in range(4):
        low = f"({b}>={64 * k})" if k else ""
        high = f"({b}<{64 * (k + 1)})" if k < 3 else ""
        cond = "*".join(c for c in (low, high) if c)
        pieces.append(f"{scale * 2 ** k}*(1+({b}-{64 * k})/64)*{cond}")
    return "+".join(pieces)


RPM_CODE = rpm_code_equation()
# Degrees Celsius for a temperature sensor byte: the curve tuning programs for these ECUs use,
# which is this polynomial of the byte / 100 (it fits their 256-entry list to 0.04 degree).
TEMP_COEFFICIENTS = [2.5474417, -23.508627, 91.6174199, -200.752967, 262.461268, -229.269735, 140.961092]


def fail(message) -> typing.NoReturn:
    sys.exit(f"make_xdf: {message}")


def number(value):
    return f"{value:.10g}"


used_ids = set()


def unique_id(text):
    """An id for an item: the same for the same title from run to run, and never used twice in a file."""
    value = zlib.crc32(text.encode()) & 0x7FFF or 1
    while value in used_ids:
        value = value % 0x7FFF + 1
    used_ids.add(value)
    return f"0x{value:X}"


def temp_equation():
    equation = number(TEMP_COEFFICIENTS[0])
    for c in TEMP_COEFFICIENTS[1:]:
        equation = f"({equation})*(X/100){c:+.10g}"
    return equation


def temp_value(raw):
    value = 0.0
    for c in TEMP_COEFFICIENTS:
        value = value * (raw / 100) + c
    return value


def rpm_code_value(raw):
    return 500 * 2 ** (raw // 64) * (1 + (raw % 64) / 64)


# What a stored value of the extra file stands for: bits, TunerPro equation, the same here, decimals.
VALUES = {
    "ratio64": (8, "X/64", lambda x: x / 64, 2),
    "ratio32768": (16, "X/32768", lambda x: x / 32768, 2),
    "ratio1024": (16, "X/1024", lambda x: x / 1024, 2),
    "ms": (16, "X*0.0032", lambda x: x * 0.0032, 2),
    # A crank period word as engine speed. Kept as a plain division: with a guard against the
    # zero word that ends some lists, 1875000/(X+(X==0)), TunerPro 6.0 saved FFFFh for a typed
    # 8000 rpm (2026-11-29), so a zero end mark shows as -2147483648 on an axis instead.
    "rpm-period": (16, "1875000/X", lambda x: 1875000 / x if x else 0, 0),
    "degrees": (8, "X/4", lambda x: x / 4, 2),
    "ratio128": (8, "X/128", lambda x: x / 128, 3),
    "ratio256": (8, "X/256", lambda x: x / 256, 3),
    "ratio16": (8, "X/16", lambda x: x / 16, 2),
    # The throttle sample: the converter's top eight bits, 5 V full scale.
    "tps-volts": (8, "X*5/256", lambda x: x * 5 / 256, 2),
    # An idle valve opening word: percent of the valve command's range (3FFFh).
    "valve": (16, "X/163.83", lambda x: x / 163.83, 1),
    # A difference of two MAP codes.
    "kpa-delta": (8, "X*0.36105", lambda x: x * 0.36105, 1),
    # A step of a fuel correction word in which 8000h is 1.0, in percent.
    "percent32768": (16, "X/327.68", lambda x: x / 327.68, 2),
    # An ignition byte on the scale of the ignition maps.
    "ign-map": (8, "X*0.25-6", lambda x: x * 0.25 - 6, 2),
    "rpm-code": (8, RPM_CODE, rpm_code_value, 0),
    "map-code": (8, "X*0.36105+11.43", lambda x: x * 0.36105 + 11.43, 0),
    "kmh": (8, "X", lambda x: x, 0),
    # A quarter-degree word, as the idle ignition corrections store it.
    "degrees16": (16, "X/4", lambda x: x / 4, 2),
    # Road speed over engine speed: km/h x crank period / 256, with rpm = 1875000 / period.
    "kmh-per-krpm": (16, "X*256000/1875000", lambda x: x * 256000 / 1875000, 2),
    # A gain of 1 + byte / 512 (the barometric correction's gain by MAP).
    "gain512": (8, "1+X/512", lambda x: 1 + x / 512, 3),
    "gain128": (8, "1+X/128", lambda x: 1 + x / 128, 3),
    # A step of the after-start enrichment factor, 160h with 2000h as 1.0 and a fraction byte below
    # it (15Fh): the word's low byte comes off 15Fh and its high byte off 160h (0x1540 to 0x154C).
    "after-start-step": (16, "X/2097152", lambda x: x / 2097152, 6),
    "ratio65536": (16, "X/65536", lambda x: x / 65536, 5),
    "ratio256w": (16, "X/256", lambda x: x / 256, 3),
    # A countdown byte of the 10.24 ms timer task (19Fh to 1A8h, 2DFh to 2E9h, 37Fh).
    "ticks10": (8, "X*10.24", lambda x: x * 10.24, 0),
    # The rpm dwell table: crank degrees of coil charge with the battery factor at 1.00 (40h). Measured
    # in the emulator on both types: dwell angle = table x battery factor x 45/4096 degrees.
    "dwell-deg": (8, "X*45/64", lambda x: x * 45 / 64, 1),
    # A crank period word or a change of one: rpm = 1875000 / word, so one count is 32 us of the
    # time of one revolution (the P30 type's period word 0ACh was 2343 at 800 rpm in the emulator).
    "period-us": (16, "X*32", lambda x: x * 32, 0),
    "period-us8": (8, "X*32", lambda x: x * 32, 0),
    # Idle valve opening per crank period error: valve counts (3FFFh = 100 %) per period count,
    # as a word / 65536 or a byte, in percent of the valve range per millisecond of period.
    "valve-per-ms": (16, "X*100/65536/16383/0.032", lambda x: x * 100 / 65536 / 16383 / 0.032, 5),
    "valve-per-ms8": (8, "X*100/16383/0.032", lambda x: x * 100 / 16383 / 0.032, 3),
    # A crank position count: 24 per two revolutions, 30 degrees each.
    "crank-30": (8, "X*30", lambda x: x * 30, 0),
    # The MAP-change fuel gains: gain x MAP change (MAP code steps over three firings) / 2 injector
    # counts of 3.2 us, so 1.6 us per MAP code step, per 0.36105 kPa.
    "map-gain-us": (8, "X*1.6/0.36105", lambda x: x * 1.6 / 0.36105, 1),
    # The tip-in fuel decay's middle band: 4Bh x factor / 256 injector counts of 3.2 us per firing.
    "tipin-mid-ms": (16, "X*75/256*0.0032", lambda x: x * 75 / 256 * 0.0032, 4),
    # The barometric fuel correction's gain byte: B / 512 of the fuel, in percent.
    "pct512": (8, "X/5.12", lambda x: x / 5.12, 1),
    # The idle valve current-sense words: a 16-bit fraction of the 5 V converter range.
    "sense-v": (16, "X*5/65536", lambda x: x * 5 / 65536, 2),
    # The idle valve PWM on-time: counts of 0.8 us (TCON1 = 4Fh).
    "pwm-us": (16, "X*0.8", lambda x: x * 0.8, 0),
    # A 10-bit throttle count (5 / 1024 V a count), clipped to a byte.
    "adc10-v": (8, "X*5/1024", lambda x: x * 5 / 1024, 3),
    # The high byte of the crank period word: rpm = 1875000 / (256 x byte).
    "period-hi-rpm": (8, "7324.22/X", lambda x: 7324.22 / x if x else 0, 0),
    # The P28 gear estimate's ratio limits: km/h per 1000 rpm = 30141.4 / word.
    "ratio-limit-kmh": (16, "30141.4/X", lambda x: 30141.4 / x if x else 0, 1),
    # The P28 lock-up duty words: 3FFh is 100 %.
    "duty1023": (16, "X*100/1023", lambda x: x * 100 / 1023, 1),
    "temp": (8, temp_equation(), temp_value, 0),
    "raw8": (8, "X", lambda x: x, 0),
    "raw16": (16, "X", lambda x: x, 0),
}
# The unit shown with a value kind when the item gives none.
UNITS = {"ms": "ms", "rpm-period": "RPM", "rpm-code": "RPM", "map-code": "kPa", "degrees": "°", "kmh": "km/h", "temp": "°C",
         "tps-volts": "V", "valve": "%", "kpa-delta": "kPa", "percent32768": "%", "ign-map": "° BTDC", "degrees16": "°",
         "kmh-per-krpm": "km/h per 1000 rpm", "ticks10": "ms",
         "period-us": "µs per rev", "period-us8": "µs per rev", "valve-per-ms": "% per ms", "valve-per-ms8": "% per ms", "crank-30": "° crank",
         "map-gain-us": "µs per kPa", "tipin-mid-ms": "ms per firing", "pct512": "%", "sense-v": "V", "pwm-us": "µs", "adc10-v": "V",
         "period-hi-rpm": "RPM", "ratio-limit-kmh": "km/h per 1000 rpm", "duty1023": "%"}
# What the first byte of a curve entry stands for: unit, TunerPro equation, the same here, decimals of the label.
BREAKPOINTS = {
    "temp": ("°C", temp_equation(), temp_value, 0),
    "rpm-code": ("RPM", RPM_CODE, rpm_code_value, 0),
    "rpm-linear": ("RPM", "X*35.2126", lambda x: x * 35.2126, 0),
    "map-code": ("kPa", "X*0.36105+11.43", lambda x: x * 0.36105 + 11.43, 0),
    "kmh": ("km/h", "X", lambda x: x, 0),
    # The barometric sensor's reading is on the scale of the MAP code: the value the ROM uses
    # when it has no reading is F9h, 101.3 kPa.
    "baro": ("kPa", "X*0.36105+11.43", lambda x: x * 0.36105 + 11.43, 0),
    # The battery reading: 10.4 counts to a volt, from the breakpoints of the tables that use
    # it (54h, 69h, 7Eh, 93h, A7h: 8, 10, 12, 14 and 16 V).
    "volts": ("V", "X/10.4", lambda x: x / 10.4, 1),
    "tps-volts": ("V", "X*5/256", lambda x: x * 5 / 256, 2),
    # A throttle change per firing in 10-bit counts (5 / 1024 V), clipped to a byte (0BDh).
    "tps-rate": ("V per firing", "X*5/1024", lambda x: x * 5 / 1024, 3),
    "raw": ("stored", "X", lambda x: x, 0),
}


# The order of the categories in TunerPro's tree: what is tuned most first. A category that is
# not listed comes after these, in the order of its first item.
CATEGORY_ORDER = ["Fuel", "Ignition", "Limits", "VTEC", "Fuel Corrections", "Ignition Corrections", "Idle", "Closed Loop", "Outputs",
                  "Automatic Gearbox", "Switches", "Firmware and Options", "Other Tables", "Breakpoints", "Unmapped Curves", "Unmapped Data",
                  "Unused Bytes"]


def stored(index):
    """A breakpoint as the ECU reads it: a zero after the first breakpoint ends the list and counts as 256."""
    return f"(X+256*(X==0)*({index}>0))"


def axis_equation(axis, index, rounded):
    """The equation for one axis, with `index` the TunerPro function that numbers its breakpoints."""
    encoding = axis.get("encoding", "words")
    scale, bias = axis.get("scale", 1), axis.get("bias", 0)
    b = stored(index)
    if encoding == "bytes":
        equation = f"{b}*{number(scale)}"
    elif encoding == "log-bytes":
        # Doubles every 64 steps, linear in between.
        equation = rpm_code_equation(b, scale)
    else:
        fail(f"axis encoding `{encoding}` is not covered")
    if bias:
        equation += f"+{number(bias)}"
    return label_equation(equation) if rounded else equation


def label_equation(equation):
    """An axis label to the nearest whole number, for scales that do not go below zero (rpm, kPa,
    km/h). TunerPro 6.0 cuts an axis label's decimals off (601.56 rpm shows as 601) while table
    cells round; adding a half rounds the label. Not FLOOR(x+0.5): an equation with FLOOR is one
    TunerPro cannot turn round when a value is typed, and a plain offset is."""
    return f"{equation}+0.5"


def rounded_equation(equation):
    """To the nearest whole number, for temperatures only (they go below zero, where the display and
    ROUND(x;0) of TunerPro 6.0 round towards zero: -12.6 gives -12). Not used on other scales: FLOOR
    keeps TunerPro from turning an equation round when a value is typed."""
    return f"FLOOR({equation}+0.5)"


def axis_value(axis, raw, i):
    """What `axis_equation` gives, worked out here."""
    b = 256 if raw == 0 and i > 0 else raw
    if axis.get("encoding") == "log-bytes":
        b = 2 ** (b // 64) * (1 + (b % 64) / 64)
    return b * axis.get("scale", 1) + axis.get("bias", 0)


def check(pack):
    if pack.get("checksum", {}).get("kind", "sum8") != "sum8":
        fail("only the sum-to-zero checksum is covered")
    for p in pack["param"]:
        name = p["name"]
        if p.get("kind") != "table":
            fail(f"{name}: only tables are covered")
        if "symbol" in p or not isinstance(p.get("address"), int):
            fail(f"{name}: only a table at a fixed address is covered")
        if p.get("cell", "u8") != "u8":
            fail(f"{name}: only one-byte cells are covered")
        for key in ("row_axis", "col_axis"):
            if not isinstance(p[key].get("address"), int) and "values" not in p[key]:
                fail(f"{name}: only an axis stored at a fixed address, or one given as `values`, is covered")
        m = p.get("multiplier")
        if m is not None and (m.get("kind", "linear") != "linear" or "address" in m or "symbol" in m):
            fail(f"{name}: only cell x byte multipliers in the row after the last are covered")


def multipliers_at(p):
    return p["address"] + p["rows"] * p["cols"]


def math_xml(equation, indent, where="", byte_at=None):
    """An equation of X, the stored value, and, with `byte_at`, of Y, the byte at that address."""
    other = f'{indent}  <VAR id="Y" type="address" address="0x{byte_at:X}" sizeinbits="8" />\n' if byte_at is not None else ""
    return f'{indent}<MATH {where}equation={quoteattr(equation)}>\n{indent}  <VAR id="X" />\n{other}{indent}</MATH>\n'


def embedded(address, bits, stride_bits=0, counts=""):
    """Where data is in the bin. Values wider than a byte are stored low byte first, as the processor reads them."""
    order = f'mmedtypeflags="{LOW_BYTE_FIRST}" ' if bits > 8 else ""
    return f'<EMBEDDEDDATA {order}mmedaddress="0x{address:X}" mmedelementsizebits="{bits}" {counts}mmedmajorstridebits="{stride_bits}" mmedminorstridebits="0" />'


def label_axis(axis_id, axis, count):
    """An axis of a map: labels read from the ROM, shown rounded, or the fixed `values` of an axis that is not stored."""
    if "values" in axis:
        return plain_axis(axis_id, count, unit=axis["label"], names=[str(v) for v in axis["values"]])
    return embedded_axis(axis_id, axis["address"], count, 0, axis_equation(axis, "INDEX()", rounded=True), axis["label"])


def embedded_axis(axis_id, address, count, stride_bits, equation, unit, decimals=0, bits=8):
    """Labels read from the ROM: `bits` wide each (words low byte first), `stride_bits` apart (0: next to each other).

    With no decimals the labels are whole numbers (the equation is expected to round); with
    decimals they are shown to that many places.
    """
    counts = f'mmed{"col" if axis_id == "x" else "row"}count="{count}" '
    return (
        f'    <XDFAXIS id="{axis_id}" uniqueid="0x0">\n'
        f'      {embedded(address, bits, stride_bits, counts)}\n'
        f'      <units>{escape(unit)}</units>\n'
        f'      <indexcount>{count}</indexcount>\n'
        f'      <decimalpl>{decimals or 1}</decimalpl>\n'
        f'      <outputtype>{OUTPUT_FLOAT if decimals else OUTPUT_INTEGER}</outputtype>\n'
        f'      <embedinfo type="{LABELS_FROM_BIN}" />\n'
        f'      <datatype>0</datatype>\n'
        f'      <unittype>0</unittype>\n'
        f'      <DALINK index="0" />\n'
        + math_xml(equation, "      ")
        + '    </XDFAXIS>\n'
    )


def plain_axis(axis_id, count, unit="", names=None):
    """An axis whose labels are not in the ROM: the given names, or numbers."""
    if names and axis_id == "y":
        # TunerPro sizes the row-name column a little narrower than its longest name, which it
        # then shows clipped on the left; a leading space gives the name its room back.
        names = [" " + n for n in names]
    labels ="".join(f'      <LABEL index="{i}" value={quoteattr(names[i] if names else str(i + 1))} />\n' for i in range(count))
    return (
        f'    <XDFAXIS id="{axis_id}" uniqueid="0x0">\n'
        f'      <EMBEDDEDDATA mmedelementsizebits="8" mmedmajorstridebits="0" mmedminorstridebits="0" />\n'
        f'      <units>{escape(unit)}</units>\n'
        f'      <indexcount>{count}</indexcount>\n'
        f'      <outputtype>{OUTPUT_STRING}</outputtype>\n'
        f'      <datatype>0</datatype>\n'
        f'      <unittype>0</unittype>\n'
        f'      <DALINK index="0" />\n'
        + labels
        + math_xml("X", "      ")
        + '    </XDFAXIS>\n'
    )


def table(title, description, category, x_axis, y_axis, address, rows, cols, unit, decimals, low, high, equations, bits=8, stride_bits=0,
          output=OUTPUT_FLOAT):
    """`equations` is the table equation followed by (column, equation, address of the byte it calls Y)."""
    body = math_xml(equations[0], "      ")
    for col, equation, byte_at in equations[1:]:
        body += math_xml(equation, "      ", f'col="{col + 1}" ', byte_at)
    counts = f'mmedrowcount="{rows}" mmedcolcount="{cols}" '
    return (
        f'  <XDFTABLE uniqueid="{unique_id(title)}" flags="0x0">\n'
        f'    <title>{escape(title)}</title>\n'
        f'    <description>{escape(description)}</description>\n'
        f'    <CATEGORYMEM index="0" category="{category + 1}" />\n'
        + x_axis + y_axis +
        f'    <XDFAXIS id="z">\n'
        f'      {embedded(address, bits, stride_bits, counts)}\n'
        f'      <units>{escape(unit)}</units>\n'
        f'      <decimalpl>{decimals}</decimalpl>\n'
        f'      <min>{low:.6f}</min>\n'
        f'      <max>{high:.6f}</max>\n'
        f'      <outputtype>{output}</outputtype>\n'
        + body +
        '    </XDFAXIS>\n'
        '  </XDFTABLE>\n'
    )


def scalar(title, description, category, address, bits, unit, decimals, equation):
    return (
        f'  <XDFCONSTANT uniqueid="{unique_id(title)}">\n'
        f'    <title>{escape(title)}</title>\n'
        f'    <description>{escape(description)}</description>\n'
        f'    <CATEGORYMEM index="0" category="{category + 1}" />\n'
        f'    {embedded(address, bits)}\n'
        f'    <units>{escape(unit)}</units>\n'
        f'    <decimalpl>{decimals}</decimalpl>\n'
        f'    <outputtype>{OUTPUT_FLOAT}</outputtype>\n'
        f'    <datatype>0</datatype>\n'
        f'    <unittype>0</unittype>\n'
        f'    <DALINK index="0" />\n'
        + math_xml(equation, "    ") +
        '  </XDFCONSTANT>\n'
    )


def flag(title, description, category, address, mask=0xFF):
    """A switch: a byte that is 00 or FF, or one bit of a byte (`mask`), shown as a tick box."""
    return (
        f'  <XDFFLAG uniqueid="{unique_id(title)}">\n'
        f'    <title>{escape(title)}</title>\n'
        f'    <description>{escape(description)}</description>\n'
        f'    <CATEGORYMEM index="0" category="{category + 1}" />\n'
        f'    <EMBEDDEDDATA mmedaddress="0x{address:X}" mmedelementsizebits="8" />\n'
        f'    <mask>0x{mask:02X}</mask>\n'
        '  </XDFFLAG>\n'
    )


def extras(extra):
    """(kind, item) of the extra files in the order: switches, single values, grids, curves, blocks.

    A `[[units]]` entry of an extra file changes the item of that `name`: `value` and `x` (kinds of
    the same width), `unit`, `cols` (new column names) and `col_values` (a value kind per column, for
    a grid whose columns hold different things), and `note`, added to its description."""
    units = {u["name"]: u for u in extra.get("units", [])}
    for kind in ("flag", "scalar", "grid", "curve", "block"):
        for item in extra.get(kind, []):
            if item["name"] in units:
                item = with_units(kind, item, units[item["name"]])
            if kind not in ("flag", "block") and item["value"] not in VALUES:
                fail(f'{item["name"]}: unknown value `{item["value"]}`')
            if kind == "curve" and "x_value" in item and (item["x_value"] not in VALUES or VALUES[item["x_value"]][0] != 16):
                fail(f'{item["name"]}: x_value `{item["x_value"]}` is not a 16-bit value kind')
            if kind == "curve" and "x_value" not in item and item["x"] not in BREAKPOINTS:
                fail(f'{item["name"]}: unknown x `{item["x"]}`')
            yield kind, item


def check_units(extra):
    """Every `[[units]]` entry names an item (checked once all extra files are loaded, not by survey_tables.py)."""
    names = {item["name"] for kind in ("flag", "scalar", "grid", "curve", "block") for item in extra.get(kind, [])}
    for change in extra.get("units", []):
        if change["name"] not in names:
            fail(f'[[units]] `{change["name"]}`: no item has that name')


def with_units(kind, item, change):
    """The item with the changes of its `[[units]]` entry; a kind must keep the width of the one it replaces."""
    item = dict(item)
    if kind in ("flag", "block"):
        fail(f'[[units]] `{item["name"]}`: a {kind} has no unit')
    for key in ("value", "x"):
        if key in change:
            table = VALUES if key == "value" else BREAKPOINTS
            if change[key] not in table:
                fail(f'[[units]] `{item["name"]}`: unknown {key} `{change[key]}`')
            if key == "value" and VALUES[change[key]][0] != VALUES[item["value"]][0]:
                fail(f'[[units]] `{item["name"]}`: `{change[key]}` is not as wide as `{item["value"]}`')
            item[key] = change[key]
    if "cols" in change:
        if kind != "grid" or len(change["cols"]) != len(item["cols"]):
            fail(f'[[units]] `{item["name"]}`: `cols` must name each column of a grid')
        item["cols"] = change["cols"]
    if "col_values" in change:
        kinds = change["col_values"]
        if kind != "grid" or len(kinds) != len(item["cols"]) or any(VALUES.get(k, (0,))[0] != VALUES[item["value"]][0] for k in kinds):
            fail(f'[[units]] `{item["name"]}`: `col_values` needs a kind of the same width for each column')
        item["col_values"] = kinds
        item["value"] = kinds[0]
    if "unit" in change:
        item["unit"] = change["unit"]
    if "note" in change:
        item["doc"] = (item.get("doc", "") + " " + change["note"]).strip()
    return item


def span(kind, item):
    """The bytes an item of an extra file takes: (first, one past the last)."""
    address = item["address"]
    if kind == "flag":
        return address, address + 1
    if kind == "block":
        return address, address + item["length"]
    size = VALUES[item["value"]][0] // 8
    if kind == "scalar":
        return address, address + size
    if kind == "grid":
        return address, address + len(item["rows"]) * len(item["cols"]) * size
    x_size = VALUES[item["x_value"]][0] // 8 if "x_value" in item else 1
    return address, address + item["count"] * (x_size + size)


def covered(pack, extra):
    """Every address that an item of the maps file or of the extra files shows."""
    seen = set()
    for p in pack["param"]:
        seen.update(range(p["address"], multipliers_at(p) + (p["cols"] if "multiplier" in p else 0)))
        for axis, count in ((p["col_axis"], p["cols"]), (p["row_axis"], p["rows"])):
            if "address" in axis:
                seen.update(range(axis["address"], axis["address"] + count))
    for kind, item in extras(extra):
        seen.update(range(*span(kind, item)))
    return seen


def with_note(description, item, notes):
    """The description with what the emulator showed for the item, or for the table it is a part of."""
    note = notes.get(item["address"]) or notes.get(item.get("emulator"))
    return f"{description} In the emulator, {note[0].lower()}{note[1:]}" if note else description


def extra_xml(kind, item, category, notes):
    title, description, unit, address = item["name"], with_note(item.get("doc", ""), item, notes), item.get("unit", ""), item["address"]
    if kind == "flag":
        return flag(title, description, category, address, item.get("mask", 0xFF))
    if kind == "block":
        # Bytes as stored, `width` to a row, each row named by the address of its first byte.
        width = item["width"]
        rows = item["length"] // width
        # Rows are index ranges and columns what to add, so a cell's index is row start + column.
        return table(title, description, category, plain_axis("x", width, names=[f"+{c}" for c in range(width)]),
                     plain_axis("y", rows, names=[f"{r * width}-{r * width + width - 1}" if width > 1 else str(r) for r in range(rows)]),
                     address, rows, width, "", 0, 0, 255, ["X"], output=OUTPUT_HEX)
    bits, equation, _, decimals = VALUES[item["value"]]
    unit = unit or UNITS.get(item["value"], "")
    top = (1 << bits) - 1
    if kind == "scalar":
        return scalar(title, description, category, address, bits, unit, decimals, equation)
    if kind == "grid":
        rows, cols = item["rows"], item["cols"]
        equations = [equation]
        if "col_values" in item:
            equations += [(c, VALUES[k][1], None) for c, k in enumerate(item["col_values"]) if c and VALUES[k][1] != equation]
            decimals = max(VALUES[k][3] for k in item["col_values"])
        output = OUTPUT_HEX if item.get("output") == "hex" else OUTPUT_FLOAT
        return table(title, description, category, plain_axis("x", len(cols), names=cols), plain_axis("y", len(rows), names=rows),
                     address, len(rows), len(cols), unit, decimals, 0, top, equations, bits, output=output)
    # A curve: entries of a breakpoint followed by the value. The breakpoint is a byte of a
    # BREAKPOINTS kind, or, with `x_value`, a word of a 16-bit VALUES kind.
    if "x_value" in item:
        x_bits, x_equation, _, x_decimals = VALUES[item["x_value"]]
        x_unit = item.get("x_unit") or UNITS.get(item["x_value"], "")
        x_equation = x_equation if x_decimals else label_equation(x_equation)
    else:
        x_bits = 8
        x_unit, x_equation, _, x_decimals = BREAKPOINTS[item["x"]]
        x_equation = ((rounded_equation(x_equation) if item["x"] == "temp" else label_equation(x_equation)) if not x_decimals else x_equation)
    step = x_bits + bits
    return table(title, description, category,
                 embedded_axis("x", address, item["count"], step, x_equation, x_unit, x_decimals, x_bits),
                 plain_axis("y", 1, names=[unit or "Value"]),
                 address + x_bits // 8, 1, item["count"], unit, decimals, 0, top, [equation], bits, step)


def breakpoint_tables(pack):
    """One table per stored axis, so that the breakpoints can be changed: (title, axis, count).

    An axis is titled by its label and cam; a second axis that would get the same title is
    titled by the first map that uses it.
    """
    seen = {}
    for p in pack["param"]:
        cam = " (High Cam)" if p.get("vtec") else " (Low Cam)"
        for key, count in (("col_axis", p["cols"]), ("row_axis", p["rows"])):
            axis = p[key]
            if "address" in axis:
                seen.setdefault(axis["address"], [axis, count, set(), p["name"]])[2].add(cam)
    titles = set()
    for axis, count, cams, first in seen.values():
        title = f'{axis["label"]} Breakpoints{cams.pop() if len(cams) == 1 else ""}'
        if title in titles:
            title = f'{first} {axis["label"]} Breakpoints'
        titles.add(title)
        yield title, axis, count


def xdf(pack, extra):
    check(pack)
    check_units(extra)
    size = pack["rom_size"]
    notes = extra.get("emulator", {})
    found = list(dict.fromkeys([p["category"] for p in pack["param"]] + [item["category"] for _, item in extras(extra)])) + ["Breakpoints"]
    categories = [c for c in CATEGORY_ORDER if c in found] + [c for c in found if c not in CATEGORY_ORDER]
    checksum = pack.get("checksum", {})
    correction = checksum.get("location", size - 1)
    if correction != size - 1:
        fail("only a checksum corrected in the last byte is covered")

    out = (
        '<XDFFORMAT version="1.50">\n'
        '  <XDFHEADER>\n'
        '    <flags>0x1</flags>\n'
        '    <fileversion>2</fileversion>\n'
        f'    <deftitle>{escape(pack["name"])}</deftitle>\n'
        f'    <description>{escape(pack.get("doc", ""))}</description>\n'
        '    <author>honda-obd1-rom-research</author>\n'
        '    <baseoffset>0</baseoffset>\n'
        '    <DEFAULTS datasizeinbits="8" sigdigits="2" outputtype="1" signed="0" lsbfirst="0" float="0" />\n'
        f'    <REGION type="0xFFFFFFFF" startaddress="0x0" size="0x{size:X}" regionflags="0x0" name="Binary File" desc="This region describes the bin file edited by this XDF" />\n'
        + "".join(f'    <CATEGORY index="0x{i:X}" name={quoteattr(c)} />\n' for i, c in enumerate(categories)) +
        '  </XDFHEADER>\n'
        f'  <XDFCHECKSUM uniqueid="{unique_id("checksum")}">\n'
        '    <title>Whole ROM sums to zero</title>\n'
        '    <REGION>\n'
        '      <datastart>0x0</datastart>\n'
        f'      <dataend>0x{correction - 1:X}</dataend>\n'
        '      <datasizebits>0x8</datasizebits>\n'
        '      <storesizebits>0x8</storesizebits>\n'
        f'      <storeaddress>0x{correction:X}</storeaddress>\n'
        f'      <calculationmethod>0x{CHECKSUM_NEGATED_SUM:X}</calculationmethod>\n'
        '    </REGION>\n'
        '  </XDFCHECKSUM>\n'
    )

    for p in pack["param"]:
        rows, cols = p["rows"], p["cols"]
        scale, bias = p.get("scale", 1), p.get("bias", 0)
        value = f"X*{number(scale)}" + (f"{bias:+.10g}" if bias else "")
        description = with_note(p.get("doc", ""), p, notes)
        if "multiplier" in p:
            at = multipliers_at(p)
            equations = [value] + [(c, f"X*Y*{number(scale)}", at + c) for c in range(cols)]
            description += f' Each number is the cell times the multiplier of its column, times {number(scale)}; the multipliers are in "{p["name"]} Column Multipliers".'
            high = 255 * 255 * scale + bias
        else:
            equations = [value]
            high = 255 * scale + bias
        out += table(p["name"], description, categories.index(p["category"]),
                     label_axis("x", p["col_axis"], cols), label_axis("y", p["row_axis"], rows),
                     p["address"], rows, cols, p.get("unit", ""), 2, bias, high, equations)
        if "multiplier" in p:
            out += table(f'{p["name"]} Column Multipliers',
                         f'One multiplier for each column of "{p["name"]}": the engine computer multiplies every cell of the column by it. Changing one changes the whole column.',
                         categories.index(p["category"]),
                         label_axis("x", p["col_axis"], cols), plain_axis("y", 1, names=["Multiplier"]),
                         multipliers_at(p), 1, cols, "x", 0, 0, 255, ["X"])

    for kind, item in extras(extra):
        out += extra_xml(kind, item, categories.index(item["category"]), notes)

    for title, axis, count in breakpoint_tables(pack):
        log = axis.get("encoding") == "log-bytes"
        description = f'The {count} steps of the {axis["label"]} axis, in rising order.'
        if log:
            description += " The stored code doubles the engine speed every 64 steps (0 is 500 rpm, 64 is 1000, 128 is 2000, 192 is 4000) and is evenly spaced in between, so a typed speed is stored as the nearest step."
        out += table(title, description, len(categories) - 1,
                     plain_axis("x", count), plain_axis("y", 1, names=["Breakpoint"]),
                     axis["address"], 1, count, axis["label"], 0 if log else 1, 0, axis_value(axis, 255, 1),
                     [axis_equation(axis, "COL()", rounded=False)])

    return out + '</XDFFORMAT>\n'


def read(pack, extra, rom):
    check(pack)
    for p in pack["param"]:
        rows, cols = p["rows"], p["cols"]
        print(f'-- {p["name"]}')
        for key, count in (("col_axis", cols), ("row_axis", rows)):
            axis = p[key]
            if "address" in axis:
                print(f'   {axis["label"]}: ' + " ".join(str(math.floor(axis_value(axis, rom[axis["address"] + i], i) + 0.5)) for i in range(count)))
        multipliers = [rom[multipliers_at(p) + c] for c in range(cols)] if "multiplier" in p else [1] * cols
        if "multiplier" in p:
            print("   multipliers: " + " ".join(map(str, multipliers)))
        for r in range(rows):
            print("   " + " ".join(f'{rom[p["address"] + r * cols + c] * multipliers[c] * p.get("scale", 1) + p.get("bias", 0):8.2f}' for c in range(cols)))

    def at(address, bits):
        return rom[address] | rom[address + 1] << 8 if bits > 8 else rom[address]

    for kind, item in extras(extra):
        address = item["address"]
        print(f'-- {item["name"]}')
        if kind == "flag":
            mask = item.get("mask", 0xFF)
            print(f"   {'on' if rom[address] & mask else 'off'} ({rom[address]:02X})")
            continue
        if kind == "block":
            for r in range(item["length"] // item["width"]):
                print(f'   {address + r * item["width"]:04X}: ' + " ".join(f"{b:02x}" for b in rom[address + r * item["width"]:address + (r + 1) * item["width"]]))
            continue
        bits, _, value, decimals = VALUES[item["value"]]
        if kind == "scalar":
            print(f"   {value(at(address, bits)):.{decimals}f}")
        elif kind == "grid":
            width = len(item["cols"])
            kinds = [VALUES[k] for k in item.get("col_values", [item["value"]] * width)]
            for r, row in enumerate(item["rows"]):
                print(f"   {row}: " + " ".join(f"{kinds[c][2](at(address + (r * width + c) * bits // 8, bits)):.{kinds[c][3]}f}" for c in range(width)))
        else:
            if "x_value" in item:
                _, _, x_value, x_decimals = VALUES[item["x_value"]]
                unit, x_size = item.get("x_unit") or UNITS.get(item["x_value"], ""), 2
            else:
                unit, _, x_value, x_decimals = BREAKPOINTS[item["x"]]
                x_size = 1
            step = x_size + bits // 8
            print(f"   {unit}: " + " ".join(f"{math.floor(x_value(at(address + i * step, 8 * x_size)) * 10 ** x_decimals + 0.5) / 10 ** x_decimals:.{x_decimals}f}"
                                            for i in range(item["count"])))
            print("   " + " ".join(f"{value(at(address + i * step + x_size, bits)):.{decimals}f}" for i in range(item["count"])))


def load(pack_path, extra_paths):
    """The maps file, with the maps of the extra files added to it, and everything else of the extra files as one."""
    with open(pack_path, "rb") as f:
        pack = tomllib.load(f)
    extra = {}
    for path in extra_paths:
        with open(path, "rb") as f:
            for kind, items in tomllib.load(f).items():
                if kind == "title":      # a patch's file names the definition of the patched image
                    pack["name"] = items
                elif kind == "emulator":   # address (hex, as text) = what the emulator showed (emu_notes.py)
                    extra.setdefault(kind, {}).update({int(address, 16): note for address, note in items.items()})
                elif kind not in ("inputs", "shape"):  # those are for survey_tables.py
                    extra.setdefault(kind, []).extend(items)
    pack["param"] = pack["param"] + extra.pop("param", [])
    return pack, extra


if __name__ == "__main__":
    reading = len(sys.argv) >= 5 and sys.argv[-2] == "--read"
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    pack, extra = load(sys.argv[1], sys.argv[2:-2] if reading else sys.argv[2:-1])
    if reading:
        with open(sys.argv[-1], "rb") as f:
            read(pack, extra, f.read())
    else:
        with open(sys.argv[-1], "w", encoding="utf-8", newline="\r\n") as f:
            f.write(xdf(pack, extra))
