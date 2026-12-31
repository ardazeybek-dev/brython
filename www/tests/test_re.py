import re

m = re.search('world', 'hello world')
assert m is not None
assert m.string == 'hello world'
assert m.groups() == ()

m = re.match('world', 'hello world')
assert m is None

m = re.match('hello', 'hello world')
assert m is not None
assert m.string == 'hello world'
assert m.groups() == ()

# Samples code in Python 3 doc MatchObject.groups (indices only)

m = re.match(r"(\d+)\.(\d+)", "24.1632")
assert m.groups() == ('24', '1632')

m = re.match(r"(\d+)\.?(\d+)?", "24")
assert m.groups() == ('24', None)
assert m.groups('0') == ('24', '0')

m = re.match(r"(\d+)\.?(\d+)? (--)", "24 --")
assert m.groups() == ('24', None, '--')
assert m.groups('0') == ('24', '0', '--')

# Samples code in Python 3 doc MatchObject.group (indices only)

m = re.match(r"(\w+) (\w+)", "Isaac Newton, physicist")
assert m.group(0) == 'Isaac Newton'
assert m.group(1) == 'Isaac'
assert m.group(2) == 'Newton'
assert m.group(1, 2) == ('Isaac', 'Newton')

m = re.match(r"(..)+", "a1b2c3")
assert m.group(0) == 'a1b2c3'
assert m.group(1) == 'c3'

_parser = re.compile(r"""        # A numeric string consists of:
    \s*
    (?P<sign>[-+])?              # an optional sign, followed by either...
    (
        (?=\d|\.\d)              # ...a number (with at least one digit)
        (?P<int>\d*)             # having a (possibly empty) integer part
        (\.(?P<frac>\d*))?       # followed by an optional fractional part
        (E(?P<exp>[-+]?\d+))?    # followed by an optional exponent, or...
    |
        Inf(inity)?              # ...an infinity, or...
    |
        (?P<signal>s)?           # ...an (optionally signaling)
        NaN                      # NaN
        (?P<diag>\d*)            # with (possibly empty) diagnostic info.
    )
    \s*
    \Z
""", re.VERBOSE | re.IGNORECASE).match

_m = _parser("3.0")
assert _m.group('int') == '3'

_m = _parser("NaN")
assert _m.group('diag') is not None

_m = _parser("Inf")
assert _m.group('diag') is None and _m.group('sign') is None

_m = _parser("-Inf")
assert _m.group('diag') is None and _m.group('sign') == '-'

# issue 1257
regex = re.compile('(a|b)')
assert regex.match("a").group(0) =="a"
assert regex.match("a")[0] == "a"

# issue 1278
_whitespace = '\t\n\x0b\x0c\r '
s = re.escape(_whitespace)
assert len(s) == 12

# issue 1365
pattern = re.compile(
    r"[\w·̀-ͯ·҃-֑҇-ׇֽֿׁׂׅׄؐ-ًؚ-ٰٟۖ-ۜ۟-۪ۤۧۨ-ܑۭܰ-݊ަ-ް߫-߽߳ࠖ-࠙ࠛ-ࠣࠥ-ࠧࠩ-࡙࠭-࡛࣓-ࣣ࣡-ःऺ-़ा-ॏ॑-ॗॢॣঁ-ঃ়া-ৄেৈো-্ৗৢৣ৾ਁ-ਃ਼ਾ-ੂੇੈੋ-੍ੑੰੱੵઁ-ઃ઼ા-ૅે-ૉો-્ૢૣૺ-૿ଁ-ଃ଼ା-ୄେୈୋ-୍ୖୗୢୣஂா-ூெ-ைொ-்ௗఀ-ఄా-ౄె-ైొ-్ౕౖౢౣಁ-ಃ಼ಾ-ೄೆ-ೈೊ-್ೕೖೢೣഀ-ഃ഻഼ാ-ൄെ-ൈൊ-്ൗൢൣංඃ්ා-ුූෘ-ෟෲෳัิ-ฺ็-๎ັິ-ຼ່-ໍ༹༘༙༵༷༾༿ཱ-྄྆྇ྍ-ྗྙ-ྼ࿆ါ-ှၖ-ၙၞ-ၠၢ-ၤၧ-ၭၱ-ၴႂ-ႍႏႚ-ႝ፝-፟ᜒ-᜔ᜲ-᜴ᝒᝓᝲᝳ឴-៓៝᠋-᠍ᢅᢆᢩᤠ-ᤫᤰ-᤻ᨗ-ᨛᩕ-ᩞ᩠-᩿᩼᪰-᪽ᬀ-ᬄ᬴-᭄᭫-᭳ᮀ-ᮂᮡ-ᮭ᯦-᯳ᰤ-᰷᳐-᳔᳒-᳨᳭᳴᳷-᳹᷀-᷹᷻-᷿‿⁀⁔⃐-⃥⃜⃡-⃰℘℮⳯-⵿⳱ⷠ-〪ⷿ-゙゚〯꙯ꙴ-꙽ꚞꚟ꛰꛱ꠂ꠆ꠋꠣ-ꠧꢀꢁꢴ-ꣅ꣠-꣱ꣿꤦ-꤭ꥇ-꥓ꦀ-ꦃ꦳-꧀ꧥꨩ-ꨶꩃꩌꩍꩻ-ꩽꪰꪲ-ꪴꪷꪸꪾ꪿꫁ꫫ-ꫯꫵ꫶ꯣ-ꯪ꯬꯭ﬞ︀-️︠-︯︳︴﹍-﹏＿𐇽𐋠𐍶-𐍺𐨁-𐨃𐨅𐨆𐨌-𐨏𐨸-𐨿𐨺𐫦𐫥𐴤-𐽆𐴧-𐽐𑀀-𑀂𑀸-𑁆𑁿-𑂂𑂰-𑂺𑄀-𑄂𑄧-𑄴𑅅𑅆𑅳𑆀-𑆂𑆳-𑇀𑇉-𑇌𑈬-𑈷𑈾𑋟-𑋪𑌀-𑌃𑌻𑌼𑌾-𑍄𑍇𑍈𑍋-𑍍𑍗𑍢𑍣𑍦-𑍬𑍰-𑍴𑐵-𑑆𑑞𑒰-𑓃𑖯-𑖵𑖸-𑗀𑗜𑗝𑘰-𑙀𑚫-𑚷𑜝-𑜫𑠬-𑠺𑧑-𑧗𑧚-𑧠𑧤𑨁-𑨊𑨳-𑨹𑨻-𑨾𑩇𑩑-𑩛𑪊-𑪙𑰯-𑰶𑰸-𑰿𑲒-𑲧𑲩-𑲶𑴱-𑴶𑴺𑴼𑴽𑴿-𑵅𑵇𑶊-𑶎𑶐𑶑𑶓-𑶗𑻳-𑻶𖫰-𖫴𖬰-𖬶𖽏𖽑-𖾇𖾏-𖾒𛲝𛲞𝅥-𝅩𝅭-𝅲𝅻-𝆂𝆅-𝆋𝆪-𝆭𝉂-𝉄𝨀-𝨶𝨻-𝩬𝩵𝪄𝪛-𝪟𝪡-𝪯𞀀-𞀆𞀈-𞀘𞀛-𞀡𞀣𞀤𞀦-𞀪𞄰-𞄶𞋬-𞣐𞋯-𞣖𞥄-𞥊󠄀-󠇯]+"  # noqa: B950
)

# issue 1952
assert re.search('^abc (.*)$', 'abc DEF')

# issue 2342
inStr = 'text_1'
outStr = re.sub(r'\W+', '', inStr)
assert outStr == 'text_1'

# issue 2448
re.RegexFlag

# issue 2472
assert re.sub(r'/\*[\s\S]*?\*/', '', 'a/*b c*/') == 'a'

# issue 2490
p = r'/X(.|\n)*?X/'
s = 'a/XbzhX/.../XcX/d'

mo = re.search(p, s)
assert mo.string[mo.start():mo.end()] == '/XbzhX/'

t = []
for mo in re.finditer(p, s):
  t.append(mo.string[mo.start():mo.end()])

assert t == ['/XbzhX/', '/XcX/']

assert re.sub(p, '', s) == 'a...d'

p = r'/X(.|\n)*X/'
mo = re.search(p, s)
assert mo.string[mo.start():mo.end()] == '/XbzhX/.../XcX/'

assert re.sub(r'/\*(.|\n)*?\*/', '', 'a/*b*/.../*c*/d') == 'a...d'

# group references in the replacement string
assert re.sub('b', r'[\g<0>]', 'abc') == 'a[b]c'
assert re.sub('(b)(c)?', r'\g<1>0-\g<2>', 'abcab') == 'ab0-cab0-'
assert re.sub('(?P<x>b)', r'\g<x>\g<x>', 'abc') == 'abbc'
assert re.sub('(?P<x>b)', r'\1\n\g<x>', 'abc') == 'ab\nbc'
assert re.sub(b'(b)', rb'<\g<1>>', b'abc') == b'a<b>c'
assert re.subn('b', r'[\g<0>]', 'abcb') == ('a[b]c[b]', 2)
assert re.compile('b').subn(r'[\g<0>]', 'abcb', 1) == ('a[b]cb', 1)
assert re.subn('b', lambda m: m[0].upper(), 'abc') == ('aBc', 1)
assert re.search('(a)(b)?', 'ac').expand(r'\2-\g<1>') == '-a'
assert re.search(b'(a)', b'ab').expand(rb'\1\g<0>') == b'aa'
assert len(re.sub('b', r'\g<0>', 'a\U0001f600b')) == 3

# escapes in the replacement string
assert re.sub('(b)', r'\\1', 'abc') == r'a\1c'
assert re.sub('b', r'\\n', 'abc') == r'a\nc'
assert re.sub('b', r'\0', 'abc') == 'a\0c'
assert re.sub('b', r'\1011', 'abc') == 'aA1c'
assert re.sub('b', r'\.', 'abc') == r'a\.c'

for repl, msg, pos in [
        (r'\2', 'invalid group reference 2', 1),
        (r'\g<2>', 'invalid group reference 2', 3),
        (r'-\d', r'bad escape \d', 1),
        ('-\\', 'bad escape (end of pattern)', 1),
        (r'\g', 'missing <', 2),
        (r'\g<', 'missing group name', 3),
        (r'\g<1', 'missing >, unterminated name', 3),
        (r'\g<1a>', "bad character in group name '1a'", 3),
        (r'\400', r'octal escape value \400 outside of range 0-0o377', 0)
        ]:
    try:
        re.sub('(b)', repl, 'abc')
        raise Exception('should have raised re.error')
    except re.error as exc:
        assert (exc.msg, exc.pos) == (msg, pos), (repl, exc.msg, exc.pos)

try:
    re.sub('(b)', r'\g<x>', 'abc')
    raise Exception('should have raised IndexError')
except IndexError as exc:
    assert exc.args[0] == "unknown group name 'x'"

print('all tests ok..')
