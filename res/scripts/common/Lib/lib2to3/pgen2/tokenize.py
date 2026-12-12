# Embedded file name: scripts/common/Lib/lib2to3/pgen2/tokenize.py
__author__ = 'Ka-Ping Yee <ping@lfw.org>'
__credits__ = 'GvR, ESR, Tim Peters, Thomas Wouters, Fred Drake, Skip Montanaro'
import string, re
from codecs import BOM_UTF8, lookup
from lib2to3.pgen2.token import *
from . import token
__all__ = [ x for x in dir(token) if x[0] != '_' ] + ['tokenize', 'generate_tokens', 'untokenize']
del token
try:
    bytes
except NameError:
    bytes = str

def group(*choices):
    return '(' + '|'.join(choices) + ')'


def any(*choices):
    return group(*choices) + '*'


def maybe(*choices):
    return group(*choices) + '?'


Whitespace = '[ \\f\\t]*'
Comment = '#[^\\r\\n]*'
Ignore = Whitespace + any('\\\\\\r?\\n' + Whitespace) + maybe(Comment)
Name = '[a-zA-Z_]\\w*'
Binnumber = '0[bB][01]*'
Hexnumber = '0[xX][\\da-fA-F]*[lL]?'
Octnumber = '0[oO]?[0-7]*[lL]?'
Decnumber = '[1-9]\\d*[lL]?'
Intnumber = group(Binnumber, Hexnumber, Octnumber, Decnumber)
Exponent = '[eE][-+]?\\d+'
Pointfloat = group('\\d+\\.\\d*', '\\.\\d+') + maybe(Exponent)
Expfloat = '\\d+' + Exponent
Floatnumber = group(Pointfloat, Expfloat)
Imagnumber = group('\\d+[jJ]', Floatnumber + '[jJ]')
Number = group(Imagnumber, Floatnumber, Intnumber)
Single = "[^'\\\\]*(?:\\\\.[^'\\\\]*)*'"
Double = '[^"\\\\]*(?:\\\\.[^"\\\\]*)*"'
Single3 = "[^'\\\\]*(?:(?:\\\\.|'(?!''))[^'\\\\]*)*'''"
Double3 = '[^"\\\\]*(?:(?:\\\\.|"(?!""))[^"\\\\]*)*"""'
Triple = group("[ubUB]?[rR]?'''", '[ubUB]?[rR]?"""')
String = group("[uU]?[rR]?'[^\\n'\\\\]*(?:\\\\.[^\\n'\\\\]*)*'", '[uU]?[rR]?"[^\\n"\\\\]*(?:\\\\.[^\\n"\\\\]*)*"')
Operator = group('\\*\\*=?', '>>=?', '<<=?', '<>', '!=', '//=?', '->', '[+\\-*/%&@|^=<>]=?', '~')
Bracket = '[][(){}]'
Special = group('\\r?\\n', '[:;.,`@]')
Funny = group(Operator, Bracket, Special)
PlainToken = group(Number, Funny, String, Name)
Token = Ignore + PlainToken
ContStr = group("[uUbB]?[rR]?'[^\\n'\\\\]*(?:\\\\.[^\\n'\\\\]*)*" + group("'", '\\\\\\r?\\n'), '[uUbB]?[rR]?"[^\\n"\\\\]*(?:\\\\.[^\\n"\\\\]*)*' + group('"', '\\\\\\r?\\n'))
PseudoExtras = group('\\\\\\r?\\n', Comment, Triple)
PseudoToken = Whitespace + group(PseudoExtras, Number, Funny, ContStr, Name)
tokenprog, pseudoprog, single3prog, double3prog = map(re.compile, (Token,
 PseudoToken,
 Single3,
 Double3))
endprogs = {"'": re.compile(Single),
 '"': re.compile(Double),
 "'''": single3prog,
 '"""': double3prog,
 "r'''": single3prog,
 'r"""': double3prog,
 "u'''": single3prog,
 'u"""': double3prog,
 "b'''": single3prog,
 'b"""': double3prog,
 "ur'''": single3prog,
 'ur"""': double3prog,
 "br'''": single3prog,
 'br"""': double3prog,
 "R'''": single3prog,
 'R"""': double3prog,
 "U'''": single3prog,
 'U"""': double3prog,
 "B'''": single3prog,
 'B"""': double3prog,
 "uR'''": single3prog,
 'uR"""': double3prog,
 "Ur'''": single3prog,
 'Ur"""': double3prog,
 "UR'''": single3prog,
 'UR"""': double3prog,
 "bR'''": single3prog,
 'bR"""': double3prog,
 "Br'''": single3prog,
 'Br"""': double3prog,
 "BR'''": single3prog,
 'BR"""': double3prog,
 'r': None,
 'R': None,
 'u': None,
 'U': None,
 'b': None,
 'B': None}
triple_quoted = {}
for t in ("'''", '"""', "r'''", 'r"""', "R'''", 'R"""', "u'''", 'u"""', "U'''", 'U"""', "b'''", 'b"""', "B'''", 'B"""', "ur'''", 'ur"""', "Ur'''", 'Ur"""', "uR'''", 'uR"""', "UR'''", 'UR"""', "br'''", 'br"""', "Br'''", 'Br"""', "bR'''", 'bR"""', "BR'''", 'BR"""'):
    triple_quoted[t] = t

single_quoted = {}
for t in ("'", '"', "r'", 'r"', "R'", 'R"', "u'", 'u"', "U'", 'U"', "b'", 'b"', "B'", 'B"', "ur'", 'ur"', "Ur'", 'Ur"', "uR'", 'uR"', "UR'", 'UR"', "br'", 'br"', "Br'", 'Br"', "bR'", 'bR"', "BR'", 'BR"'):
    single_quoted[t] = t

tabsize = 8

class TokenError(Exception):
    pass


class StopTokenizing(Exception):
    pass


def printtoken(type, token, start, end, line):
    srow, scol = start
    erow, ecol = end
    print '%d,%d-%d,%d:\t%s\t%s' % (srow,
     scol,
     erow,
     ecol,
     tok_name[type],
     repr(token))


def tokenize(readline, tokeneater = printtoken):
    try:
        tokenize_loop(readline, tokeneater)
    except StopTokenizing:
        pass


def tokenize_loop(readline, tokeneater):
    for token_info in generate_tokens(readline):
        tokeneater(*token_info)


class Untokenizer:

    def __init__(self):
        self.tokens = []
        self.prev_row = 1
        self.prev_col = 0

    def add_whitespace(self, start):
        row, col = start
        col_offset = col - self.prev_col
        if col_offset:
            self.tokens.append(' ' * col_offset)

    def untokenize(self, iterable):
        for t in iterable:
            if len(t) == 2:
                self.compat(t, iterable)
                break
            tok_type, token, start, end, line = t
            self.add_whitespace(start)
            self.tokens.append(token)
            self.prev_row, self.prev_col = end
            if tok_type in (NEWLINE, NL):
                self.prev_row += 1
                self.prev_col = 0

        return ''.join(self.tokens)

    def compat(self, token, iterable):
        startline = False
        indents = []
        toks_append = self.tokens.append
        toknum, tokval = token
        if toknum in (NAME, NUMBER):
            tokval += ' '
        if toknum in (NEWLINE, NL):
            startline = True
        for tok in iterable:
            toknum, tokval = tok[:2]
            if toknum in (NAME, NUMBER):
                tokval += ' '
            if toknum == INDENT:
                indents.append(tokval)
                continue
            elif toknum == DEDENT:
                indents.pop()
                continue
            elif toknum in (NEWLINE, NL):
                startline = True
            elif startline and indents:
                toks_append(indents[-1])
                startline = False
            toks_append(tokval)


cookie_re = re.compile('^[ \\t\\f]*#.*?coding[:=][ \\t]*([-\\w.]+)')
blank_re = re.compile('^[ \\t\\f]*(?:[#\\r\\n]|$)')

def _get_normal_name(orig_enc):
    enc = orig_enc[:12].lower().replace('_', '-')
    if enc == 'utf-8' or enc.startswith('utf-8-'):
        return 'utf-8'
    if enc in ('latin-1', 'iso-8859-1', 'iso-latin-1') or enc.startswith(('latin-1-', 'iso-8859-1-', 'iso-latin-1-')):
        return 'iso-8859-1'
    return orig_enc


def detect_encoding(readline):
    bom_found = False
    encoding = None
    default = 'utf-8'

    def read_or_stop():
        try:
            return readline()
        except StopIteration:
            return bytes()

    def find_cookie(line):
        try:
            line_string = line.decode('ascii')
        except UnicodeDecodeError:
            return None

        match = cookie_re.match(line_string)
        if not match:
            return None
        else:
            encoding = _get_normal_name(match.group(1))
            try:
                codec = lookup(encoding)
            except LookupError:
                raise SyntaxError('unknown encoding: ' + encoding)

            if bom_found:
                if codec.name != 'utf-8':
                    raise SyntaxError('encoding problem: utf-8')
                encoding += '-sig'
            return encoding

    first = read_or_stop()
    if first.startswith(BOM_UTF8):
        bom_found = True
        first = first[3:]
        default = 'utf-8-sig'
    if not first:
        return (default, [])
    encoding = find_cookie(first)
    if encoding:
        return (encoding, [first])
    elif not blank_re.match(first):
        return (default, [first])
    second = read_or_stop()
    if not second:
        return (default, [first])
    encoding = find_cookie(second)
    if encoding:
        return (encoding, [first, second])
    else:
        return (default, [first, second])


def untokenize(iterable):
    ut = Untokenizer()
    return ut.untokenize(iterable)


def generate_tokens--- This code section failed: ---

0	LOAD_CONST        0
3	DUP_TOP           None
4	STORE_FAST        'lnum'
7	DUP_TOP           None
8	STORE_FAST        'parenlev'
11	STORE_FAST        'continued'

14	LOAD_GLOBAL       'string'
17	LOAD_ATTR         'ascii_letters'
20	LOAD_CONST        '_'
23	BINARY_ADD        None
24	LOAD_CONST        '0123456789'
27	ROT_TWO           None
28	STORE_FAST        'namechars'
31	STORE_FAST        'numchars'

34	LOAD_CONST        ('', 0)
37	UNPACK_SEQUENCE_2 None
40	STORE_FAST        'contstr'
43	STORE_FAST        'needcont'

46	LOAD_CONST        None
49	STORE_FAST        'contline'

52	LOAD_CONST        0
55	BUILD_LIST_1      None
58	STORE_FAST        'indents'

61	SETUP_LOOP        '1767'

64	SETUP_EXCEPT      '80'

67	LOAD_FAST         'readline'
70	CALL_FUNCTION_0   None
73	STORE_FAST        'line'
76	POP_BLOCK         None
77	JUMP_FORWARD      '103'
80_0	COME_FROM         '64'

80	DUP_TOP           None
81	LOAD_GLOBAL       'StopIteration'
84	COMPARE_OP        'exception match'
87	POP_JUMP_IF_FALSE '102'
90	POP_TOP           None
91	POP_TOP           None
92	POP_TOP           None

93	LOAD_CONST        ''
96	STORE_FAST        'line'
99	JUMP_FORWARD      '103'
102	END_FINALLY       None
103_0	COME_FROM         '77'
103_1	COME_FROM         '102'

103	LOAD_FAST         'lnum'
106	LOAD_CONST        1
109	BINARY_ADD        None
110	STORE_FAST        'lnum'

113	LOAD_CONST        0
116	LOAD_GLOBAL       'len'
119	LOAD_FAST         'line'
122	CALL_FUNCTION_1   None
125	ROT_TWO           None
126	STORE_FAST        'pos'
129	STORE_FAST        'max'

132	LOAD_FAST         'contstr'
135	POP_JUMP_IF_FALSE '379'

138	LOAD_FAST         'line'
141	POP_JUMP_IF_TRUE  '162'

144	LOAD_GLOBAL       'TokenError'
147	LOAD_CONST        'EOF in multi-line string'
150	LOAD_FAST         'strstart'
153	BUILD_TUPLE_2     None
156	RAISE_VARARGS_2   None
159	JUMP_FORWARD      '162'
162_0	COME_FROM         '159'

162	LOAD_FAST         'endprog'
165	LOAD_ATTR         'match'
168	LOAD_FAST         'line'
171	CALL_FUNCTION_1   None
174	STORE_FAST        'endmatch'

177	LOAD_FAST         'endmatch'
180	POP_JUMP_IF_FALSE '261'

183	LOAD_FAST         'endmatch'
186	LOAD_ATTR         'end'
189	LOAD_CONST        0
192	CALL_FUNCTION_1   None
195	DUP_TOP           None
196	STORE_FAST        'pos'
199	STORE_FAST        'end'

202	LOAD_GLOBAL       'STRING'
205	LOAD_FAST         'contstr'
208	LOAD_FAST         'line'
211	LOAD_FAST         'end'
214	SLICE+2           None
215	BINARY_ADD        None

216	LOAD_FAST         'strstart'
219	LOAD_FAST         'lnum'
222	LOAD_FAST         'end'
225	BUILD_TUPLE_2     None
228	LOAD_FAST         'contline'
231	LOAD_FAST         'line'
234	BINARY_ADD        None
235	BUILD_TUPLE_5     None
238	YIELD_VALUE       None
239	POP_TOP           None

240	LOAD_CONST        ('', 0)
243	UNPACK_SEQUENCE_2 None
246	STORE_FAST        'contstr'
249	STORE_FAST        'needcont'

252	LOAD_CONST        None
255	STORE_FAST        'contline'
258	JUMP_ABSOLUTE     '987'

261	LOAD_FAST         'needcont'
264	POP_JUMP_IF_FALSE '353'
267	LOAD_FAST         'line'
270	LOAD_CONST        -2
273	SLICE+1           None
274	LOAD_CONST        '\\\n'
277	COMPARE_OP        '!='
280	POP_JUMP_IF_FALSE '353'
283	LOAD_FAST         'line'
286	LOAD_CONST        -3
289	SLICE+1           None
290	LOAD_CONST        '\\\r\n'
293	COMPARE_OP        '!='
296_0	COME_FROM         '264'
296_1	COME_FROM         '280'
296	POP_JUMP_IF_FALSE '353'

299	LOAD_GLOBAL       'ERRORTOKEN'
302	LOAD_FAST         'contstr'
305	LOAD_FAST         'line'
308	BINARY_ADD        None

309	LOAD_FAST         'strstart'
312	LOAD_FAST         'lnum'
315	LOAD_GLOBAL       'len'
318	LOAD_FAST         'line'
321	CALL_FUNCTION_1   None
324	BUILD_TUPLE_2     None
327	LOAD_FAST         'contline'
330	BUILD_TUPLE_5     None
333	YIELD_VALUE       None
334	POP_TOP           None

335	LOAD_CONST        ''
338	STORE_FAST        'contstr'

341	LOAD_CONST        None
344	STORE_FAST        'contline'

347	CONTINUE          '64'
350	JUMP_ABSOLUTE     '987'

353	LOAD_FAST         'contstr'
356	LOAD_FAST         'line'
359	BINARY_ADD        None
360	STORE_FAST        'contstr'

363	LOAD_FAST         'contline'
366	LOAD_FAST         'line'
369	BINARY_ADD        None
370	STORE_FAST        'contline'

373	CONTINUE          '64'
376	JUMP_FORWARD      '987'

379	LOAD_FAST         'parenlev'
382	LOAD_CONST        0
385	COMPARE_OP        '=='
388	POP_JUMP_IF_FALSE '951'
391	LOAD_FAST         'continued'
394	UNARY_NOT         None
395_0	COME_FROM         '388'
395	POP_JUMP_IF_FALSE '951'

398	LOAD_FAST         'line'
401	POP_JUMP_IF_TRUE  '408'
404	BREAK_LOOP        None
405	JUMP_FORWARD      '408'
408_0	COME_FROM         '405'

408	LOAD_CONST        0
411	STORE_FAST        'column'

414	SETUP_LOOP        '535'
417	LOAD_FAST         'pos'
420	LOAD_FAST         'max'
423	COMPARE_OP        '<'
426	POP_JUMP_IF_FALSE '534'

429	LOAD_FAST         'line'
432	LOAD_FAST         'pos'
435	BINARY_SUBSCR     None
436	LOAD_CONST        ' '
439	COMPARE_OP        '=='
442	POP_JUMP_IF_FALSE '458'
445	LOAD_FAST         'column'
448	LOAD_CONST        1
451	BINARY_ADD        None
452	STORE_FAST        'column'
455	JUMP_FORWARD      '521'

458	LOAD_FAST         'line'
461	LOAD_FAST         'pos'
464	BINARY_SUBSCR     None
465	LOAD_CONST        '\t'
468	COMPARE_OP        '=='
471	POP_JUMP_IF_FALSE '495'
474	LOAD_FAST         'column'
477	LOAD_GLOBAL       'tabsize'
480	BINARY_FLOOR_DIVIDE None
481	LOAD_CONST        1
484	BINARY_ADD        None
485	LOAD_GLOBAL       'tabsize'
488	BINARY_MULTIPLY   None
489	STORE_FAST        'column'
492	JUMP_FORWARD      '521'

495	LOAD_FAST         'line'
498	LOAD_FAST         'pos'
501	BINARY_SUBSCR     None
502	LOAD_CONST        '\x0c'
505	COMPARE_OP        '=='
508	POP_JUMP_IF_FALSE '520'
511	LOAD_CONST        0
514	STORE_FAST        'column'
517	JUMP_FORWARD      '521'

520	BREAK_LOOP        None
521_0	COME_FROM         '455'
521_1	COME_FROM         '492'
521_2	COME_FROM         '517'

521	LOAD_FAST         'pos'
524	LOAD_CONST        1
527	BINARY_ADD        None
528	STORE_FAST        'pos'
531	JUMP_BACK         '417'
534	POP_BLOCK         None
535_0	COME_FROM         '414'

535	LOAD_FAST         'pos'
538	LOAD_FAST         'max'
541	COMPARE_OP        '=='
544	POP_JUMP_IF_FALSE '551'
547	BREAK_LOOP        None
548	JUMP_FORWARD      '551'
551_0	COME_FROM         '548'

551	LOAD_FAST         'line'
554	LOAD_FAST         'pos'
557	BINARY_SUBSCR     None
558	LOAD_CONST        '#\r\n'
561	COMPARE_OP        'in'
564	POP_JUMP_IF_FALSE '773'

567	LOAD_FAST         'line'
570	LOAD_FAST         'pos'
573	BINARY_SUBSCR     None
574	LOAD_CONST        '#'
577	COMPARE_OP        '=='
580	POP_JUMP_IF_FALSE '705'

583	LOAD_FAST         'line'
586	LOAD_FAST         'pos'
589	SLICE+1           None
590	LOAD_ATTR         'rstrip'
593	LOAD_CONST        '\r\n'
596	CALL_FUNCTION_1   None
599	STORE_FAST        'comment_token'

602	LOAD_FAST         'pos'
605	LOAD_GLOBAL       'len'
608	LOAD_FAST         'comment_token'
611	CALL_FUNCTION_1   None
614	BINARY_ADD        None
615	STORE_FAST        'nl_pos'

618	LOAD_GLOBAL       'COMMENT'
621	LOAD_FAST         'comment_token'

624	LOAD_FAST         'lnum'
627	LOAD_FAST         'pos'
630	BUILD_TUPLE_2     None
633	LOAD_FAST         'lnum'
636	LOAD_FAST         'pos'
639	LOAD_GLOBAL       'len'
642	LOAD_FAST         'comment_token'
645	CALL_FUNCTION_1   None
648	BINARY_ADD        None
649	BUILD_TUPLE_2     None
652	LOAD_FAST         'line'
655	BUILD_TUPLE_5     None
658	YIELD_VALUE       None
659	POP_TOP           None

660	LOAD_GLOBAL       'NL'
663	LOAD_FAST         'line'
666	LOAD_FAST         'nl_pos'
669	SLICE+1           None

670	LOAD_FAST         'lnum'
673	LOAD_FAST         'nl_pos'
676	BUILD_TUPLE_2     None
679	LOAD_FAST         'lnum'
682	LOAD_GLOBAL       'len'
685	LOAD_FAST         'line'
688	CALL_FUNCTION_1   None
691	BUILD_TUPLE_2     None
694	LOAD_FAST         'line'
697	BUILD_TUPLE_5     None
700	YIELD_VALUE       None
701	POP_TOP           None
702	JUMP_BACK         '64'

705	LOAD_GLOBAL       'NL'
708	LOAD_GLOBAL       'COMMENT'
711	BUILD_TUPLE_2     None
714	LOAD_FAST         'line'
717	LOAD_FAST         'pos'
720	BINARY_SUBSCR     None
721	LOAD_CONST        '#'
724	COMPARE_OP        '=='
727	BINARY_SUBSCR     None
728	LOAD_FAST         'line'
731	LOAD_FAST         'pos'
734	SLICE+1           None

735	LOAD_FAST         'lnum'
738	LOAD_FAST         'pos'
741	BUILD_TUPLE_2     None
744	LOAD_FAST         'lnum'
747	LOAD_GLOBAL       'len'
750	LOAD_FAST         'line'
753	CALL_FUNCTION_1   None
756	BUILD_TUPLE_2     None
759	LOAD_FAST         'line'
762	BUILD_TUPLE_5     None
765	YIELD_VALUE       None
766	POP_TOP           None

767	CONTINUE          '64'
770	JUMP_FORWARD      '773'
773_0	COME_FROM         '770'

773	LOAD_FAST         'column'
776	LOAD_FAST         'indents'
779	LOAD_CONST        -1
782	BINARY_SUBSCR     None
783	COMPARE_OP        '>'
786	POP_JUMP_IF_FALSE '841'

789	LOAD_FAST         'indents'
792	LOAD_ATTR         'append'
795	LOAD_FAST         'column'
798	CALL_FUNCTION_1   None
801	POP_TOP           None

802	LOAD_GLOBAL       'INDENT'
805	LOAD_FAST         'line'
808	LOAD_FAST         'pos'
811	SLICE+2           None
812	LOAD_FAST         'lnum'
815	LOAD_CONST        0
818	BUILD_TUPLE_2     None
821	LOAD_FAST         'lnum'
824	LOAD_FAST         'pos'
827	BUILD_TUPLE_2     None
830	LOAD_FAST         'line'
833	BUILD_TUPLE_5     None
836	YIELD_VALUE       None
837	POP_TOP           None
838	JUMP_FORWARD      '841'
841_0	COME_FROM         '838'

841	SETUP_LOOP        '987'
844	LOAD_FAST         'column'
847	LOAD_FAST         'indents'
850	LOAD_CONST        -1
853	BINARY_SUBSCR     None
854	COMPARE_OP        '<'
857	POP_JUMP_IF_FALSE '947'

860	LOAD_FAST         'column'
863	LOAD_FAST         'indents'
866	COMPARE_OP        'not in'
869	POP_JUMP_IF_FALSE '902'

872	LOAD_GLOBAL       'IndentationError'

875	LOAD_CONST        'unindent does not match any outer indentation level'

878	LOAD_CONST        '<tokenize>'
881	LOAD_FAST         'lnum'
884	LOAD_FAST         'pos'
887	LOAD_FAST         'line'
890	BUILD_TUPLE_4     None
893	CALL_FUNCTION_2   None
896	RAISE_VARARGS_1   None
899	JUMP_FORWARD      '902'
902_0	COME_FROM         '899'

902	LOAD_FAST         'indents'
905	LOAD_CONST        -1
908	SLICE+2           None
909	STORE_FAST        'indents'

912	LOAD_GLOBAL       'DEDENT'
915	LOAD_CONST        ''
918	LOAD_FAST         'lnum'
921	LOAD_FAST         'pos'
924	BUILD_TUPLE_2     None
927	LOAD_FAST         'lnum'
930	LOAD_FAST         'pos'
933	BUILD_TUPLE_2     None
936	LOAD_FAST         'line'
939	BUILD_TUPLE_5     None
942	YIELD_VALUE       None
943	POP_TOP           None
944	JUMP_BACK         '844'
947	POP_BLOCK         None
948_0	COME_FROM         '841'
948	JUMP_FORWARD      '987'

951	LOAD_FAST         'line'
954	POP_JUMP_IF_TRUE  '981'

957	LOAD_GLOBAL       'TokenError'
960	LOAD_CONST        'EOF in multi-line statement'
963	LOAD_FAST         'lnum'
966	LOAD_CONST        0
969	BUILD_TUPLE_2     None
972	BUILD_TUPLE_2     None
975	RAISE_VARARGS_2   None
978	JUMP_FORWARD      '981'
981_0	COME_FROM         '978'

981	LOAD_CONST        0
984	STORE_FAST        'continued'
987_0	COME_FROM         '376'
987_1	COME_FROM         '948'

987	SETUP_LOOP        '1763'
990	LOAD_FAST         'pos'
993	LOAD_FAST         'max'
996	COMPARE_OP        '<'
999	POP_JUMP_IF_FALSE '1762'

1002	LOAD_GLOBAL       'pseudoprog'
1005	LOAD_ATTR         'match'
1008	LOAD_FAST         'line'
1011	LOAD_FAST         'pos'
1014	CALL_FUNCTION_2   None
1017	STORE_FAST        'pseudomatch'

1020	LOAD_FAST         'pseudomatch'
1023	POP_JUMP_IF_FALSE '1709'

1026	LOAD_FAST         'pseudomatch'
1029	LOAD_ATTR         'span'
1032	LOAD_CONST        1
1035	CALL_FUNCTION_1   None
1038	UNPACK_SEQUENCE_2 None
1041	STORE_FAST        'start'
1044	STORE_FAST        'end'

1047	LOAD_FAST         'lnum'
1050	LOAD_FAST         'start'
1053	BUILD_TUPLE_2     None
1056	LOAD_FAST         'lnum'
1059	LOAD_FAST         'end'
1062	BUILD_TUPLE_2     None
1065	LOAD_FAST         'end'
1068	ROT_THREE         None
1069	ROT_TWO           None
1070	STORE_FAST        'spos'
1073	STORE_FAST        'epos'
1076	STORE_FAST        'pos'

1079	LOAD_FAST         'line'
1082	LOAD_FAST         'start'
1085	LOAD_FAST         'end'
1088	SLICE+3           None
1089	LOAD_FAST         'line'
1092	LOAD_FAST         'start'
1095	BINARY_SUBSCR     None
1096	ROT_TWO           None
1097	STORE_FAST        'token'
1100	STORE_FAST        'initial'

1103	LOAD_FAST         'initial'
1106	LOAD_FAST         'numchars'
1109	COMPARE_OP        'in'
1112	POP_JUMP_IF_TRUE  '1139'

1115	LOAD_FAST         'initial'
1118	LOAD_CONST        '.'
1121	COMPARE_OP        '=='
1124	POP_JUMP_IF_FALSE '1162'
1127	LOAD_FAST         'token'
1130	LOAD_CONST        '.'
1133	COMPARE_OP        '!='
1136_0	COME_FROM         '1112'
1136_1	COME_FROM         '1124'
1136	POP_JUMP_IF_FALSE '1162'

1139	LOAD_GLOBAL       'NUMBER'
1142	LOAD_FAST         'token'
1145	LOAD_FAST         'spos'
1148	LOAD_FAST         'epos'
1151	LOAD_FAST         'line'
1154	BUILD_TUPLE_5     None
1157	YIELD_VALUE       None
1158	POP_TOP           None
1159	JUMP_ABSOLUTE     '1759'

1162	LOAD_FAST         'initial'
1165	LOAD_CONST        '\r\n'
1168	COMPARE_OP        'in'
1171	POP_JUMP_IF_FALSE '1224'

1174	LOAD_GLOBAL       'NEWLINE'
1177	STORE_FAST        'newline'

1180	LOAD_FAST         'parenlev'
1183	LOAD_CONST        0
1186	COMPARE_OP        '>'
1189	POP_JUMP_IF_FALSE '1201'

1192	LOAD_GLOBAL       'NL'
1195	STORE_FAST        'newline'
1198	JUMP_FORWARD      '1201'
1201_0	COME_FROM         '1198'

1201	LOAD_FAST         'newline'
1204	LOAD_FAST         'token'
1207	LOAD_FAST         'spos'
1210	LOAD_FAST         'epos'
1213	LOAD_FAST         'line'
1216	BUILD_TUPLE_5     None
1219	YIELD_VALUE       None
1220	POP_TOP           None
1221	JUMP_ABSOLUTE     '1759'

1224	LOAD_FAST         'initial'
1227	LOAD_CONST        '#'
1230	COMPARE_OP        '=='
1233	POP_JUMP_IF_FALSE '1259'

1236	LOAD_GLOBAL       'COMMENT'
1239	LOAD_FAST         'token'
1242	LOAD_FAST         'spos'
1245	LOAD_FAST         'epos'
1248	LOAD_FAST         'line'
1251	BUILD_TUPLE_5     None
1254	YIELD_VALUE       None
1255	POP_TOP           None
1256	JUMP_ABSOLUTE     '1759'

1259	LOAD_FAST         'token'
1262	LOAD_GLOBAL       'triple_quoted'
1265	COMPARE_OP        'in'
1268	POP_JUMP_IF_FALSE '1394'

1271	LOAD_GLOBAL       'endprogs'
1274	LOAD_FAST         'token'
1277	BINARY_SUBSCR     None
1278	STORE_FAST        'endprog'

1281	LOAD_FAST         'endprog'
1284	LOAD_ATTR         'match'
1287	LOAD_FAST         'line'
1290	LOAD_FAST         'pos'
1293	CALL_FUNCTION_2   None
1296	STORE_FAST        'endmatch'

1299	LOAD_FAST         'endmatch'
1302	POP_JUMP_IF_FALSE '1362'

1305	LOAD_FAST         'endmatch'
1308	LOAD_ATTR         'end'
1311	LOAD_CONST        0
1314	CALL_FUNCTION_1   None
1317	STORE_FAST        'pos'

1320	LOAD_FAST         'line'
1323	LOAD_FAST         'start'
1326	LOAD_FAST         'pos'
1329	SLICE+3           None
1330	STORE_FAST        'token'

1333	LOAD_GLOBAL       'STRING'
1336	LOAD_FAST         'token'
1339	LOAD_FAST         'spos'
1342	LOAD_FAST         'lnum'
1345	LOAD_FAST         'pos'
1348	BUILD_TUPLE_2     None
1351	LOAD_FAST         'line'
1354	BUILD_TUPLE_5     None
1357	YIELD_VALUE       None
1358	POP_TOP           None
1359	JUMP_ABSOLUTE     '1706'

1362	LOAD_FAST         'lnum'
1365	LOAD_FAST         'start'
1368	BUILD_TUPLE_2     None
1371	STORE_FAST        'strstart'

1374	LOAD_FAST         'line'
1377	LOAD_FAST         'start'
1380	SLICE+1           None
1381	STORE_FAST        'contstr'

1384	LOAD_FAST         'line'
1387	STORE_FAST        'contline'

1390	BREAK_LOOP        None
1391	JUMP_ABSOLUTE     '1759'

1394	LOAD_FAST         'initial'
1397	LOAD_GLOBAL       'single_quoted'
1400	COMPARE_OP        'in'
1403	POP_JUMP_IF_TRUE  '1438'

1406	LOAD_FAST         'token'
1409	LOAD_CONST        2
1412	SLICE+2           None
1413	LOAD_GLOBAL       'single_quoted'
1416	COMPARE_OP        'in'
1419	POP_JUMP_IF_TRUE  '1438'

1422	LOAD_FAST         'token'
1425	LOAD_CONST        3
1428	SLICE+2           None
1429	LOAD_GLOBAL       'single_quoted'
1432	COMPARE_OP        'in'
1435_0	COME_FROM         '1403'
1435_1	COME_FROM         '1419'
1435	POP_JUMP_IF_FALSE '1554'

1438	LOAD_FAST         'token'
1441	LOAD_CONST        -1
1444	BINARY_SUBSCR     None
1445	LOAD_CONST        '\n'
1448	COMPARE_OP        '=='
1451	POP_JUMP_IF_FALSE '1531'

1454	LOAD_FAST         'lnum'
1457	LOAD_FAST         'start'
1460	BUILD_TUPLE_2     None
1463	STORE_FAST        'strstart'

1466	LOAD_GLOBAL       'endprogs'
1469	LOAD_FAST         'initial'
1472	BINARY_SUBSCR     None
1473	JUMP_IF_TRUE_OR_POP '1501'
1476	LOAD_GLOBAL       'endprogs'
1479	LOAD_FAST         'token'
1482	LOAD_CONST        1
1485	BINARY_SUBSCR     None
1486	BINARY_SUBSCR     None
1487	JUMP_IF_TRUE_OR_POP '1501'

1490	LOAD_GLOBAL       'endprogs'
1493	LOAD_FAST         'token'
1496	LOAD_CONST        2
1499	BINARY_SUBSCR     None
1500	BINARY_SUBSCR     None
1501_0	COME_FROM         '1473'
1501_1	COME_FROM         '1487'
1501	STORE_FAST        'endprog'

1504	LOAD_FAST         'line'
1507	LOAD_FAST         'start'
1510	SLICE+1           None
1511	LOAD_CONST        1
1514	ROT_TWO           None
1515	STORE_FAST        'contstr'
1518	STORE_FAST        'needcont'

1521	LOAD_FAST         'line'
1524	STORE_FAST        'contline'

1527	BREAK_LOOP        None
1528	JUMP_ABSOLUTE     '1706'

1531	LOAD_GLOBAL       'STRING'
1534	LOAD_FAST         'token'
1537	LOAD_FAST         'spos'
1540	LOAD_FAST         'epos'
1543	LOAD_FAST         'line'
1546	BUILD_TUPLE_5     None
1549	YIELD_VALUE       None
1550	POP_TOP           None
1551	JUMP_ABSOLUTE     '1759'

1554	LOAD_FAST         'initial'
1557	LOAD_FAST         'namechars'
1560	COMPARE_OP        'in'
1563	POP_JUMP_IF_FALSE '1589'

1566	LOAD_GLOBAL       'NAME'
1569	LOAD_FAST         'token'
1572	LOAD_FAST         'spos'
1575	LOAD_FAST         'epos'
1578	LOAD_FAST         'line'
1581	BUILD_TUPLE_5     None
1584	YIELD_VALUE       None
1585	POP_TOP           None
1586	JUMP_ABSOLUTE     '1759'

1589	LOAD_FAST         'initial'
1592	LOAD_CONST        '\\'
1595	COMPARE_OP        '=='
1598	POP_JUMP_IF_FALSE '1636'

1601	LOAD_GLOBAL       'NL'
1604	LOAD_FAST         'token'
1607	LOAD_FAST         'spos'
1610	LOAD_FAST         'lnum'
1613	LOAD_FAST         'pos'
1616	BUILD_TUPLE_2     None
1619	LOAD_FAST         'line'
1622	BUILD_TUPLE_5     None
1625	YIELD_VALUE       None
1626	POP_TOP           None

1627	LOAD_CONST        1
1630	STORE_FAST        'continued'
1633	JUMP_ABSOLUTE     '1759'

1636	LOAD_FAST         'initial'
1639	LOAD_CONST        '([{'
1642	COMPARE_OP        'in'
1645	POP_JUMP_IF_FALSE '1661'
1648	LOAD_FAST         'parenlev'
1651	LOAD_CONST        1
1654	BINARY_ADD        None
1655	STORE_FAST        'parenlev'
1658	JUMP_FORWARD      '1686'

1661	LOAD_FAST         'initial'
1664	LOAD_CONST        ')]}'
1667	COMPARE_OP        'in'
1670	POP_JUMP_IF_FALSE '1686'
1673	LOAD_FAST         'parenlev'
1676	LOAD_CONST        1
1679	BINARY_SUBTRACT   None
1680	STORE_FAST        'parenlev'
1683	JUMP_FORWARD      '1686'
1686_0	COME_FROM         '1658'
1686_1	COME_FROM         '1683'

1686	LOAD_GLOBAL       'OP'
1689	LOAD_FAST         'token'
1692	LOAD_FAST         'spos'
1695	LOAD_FAST         'epos'
1698	LOAD_FAST         'line'
1701	BUILD_TUPLE_5     None
1704	YIELD_VALUE       None
1705	POP_TOP           None
1706	JUMP_BACK         '990'

1709	LOAD_GLOBAL       'ERRORTOKEN'
1712	LOAD_FAST         'line'
1715	LOAD_FAST         'pos'
1718	BINARY_SUBSCR     None

1719	LOAD_FAST         'lnum'
1722	LOAD_FAST         'pos'
1725	BUILD_TUPLE_2     None
1728	LOAD_FAST         'lnum'
1731	LOAD_FAST         'pos'
1734	LOAD_CONST        1
1737	BINARY_ADD        None
1738	BUILD_TUPLE_2     None
1741	LOAD_FAST         'line'
1744	BUILD_TUPLE_5     None
1747	YIELD_VALUE       None
1748	POP_TOP           None

1749	LOAD_FAST         'pos'
1752	LOAD_CONST        1
1755	BINARY_ADD        None
1756	STORE_FAST        'pos'
1759	JUMP_BACK         '990'
1762	POP_BLOCK         None
1763_0	COME_FROM         '987'
1763	JUMP_BACK         '64'
1766	POP_BLOCK         None
1767_0	COME_FROM         '61'

1767	SETUP_LOOP        '1820'
1770	LOAD_FAST         'indents'
1773	LOAD_CONST        1
1776	SLICE+1           None
1777	GET_ITER          None
1778	FOR_ITER          '1819'
1781	STORE_FAST        'indent'

1784	LOAD_GLOBAL       'DEDENT'
1787	LOAD_CONST        ''
1790	LOAD_FAST         'lnum'
1793	LOAD_CONST        0
1796	BUILD_TUPLE_2     None
1799	LOAD_FAST         'lnum'
1802	LOAD_CONST        0
1805	BUILD_TUPLE_2     None
1808	LOAD_CONST        ''
1811	BUILD_TUPLE_5     None
1814	YIELD_VALUE       None
1815	POP_TOP           None
1816	JUMP_BACK         '1778'
1819	POP_BLOCK         None
1820_0	COME_FROM         '1767'

1820	LOAD_GLOBAL       'ENDMARKER'
1823	LOAD_CONST        ''
1826	LOAD_FAST         'lnum'
1829	LOAD_CONST        0
1832	BUILD_TUPLE_2     None
1835	LOAD_FAST         'lnum'
1838	LOAD_CONST        0
1841	BUILD_TUPLE_2     None
1844	LOAD_CONST        ''
1847	BUILD_TUPLE_5     None
1850	YIELD_VALUE       None
1851	POP_TOP           None
1852	LOAD_CONST        None
1855	RETURN_VALUE      None

Syntax error at or near `POP_BLOCK' token at offset 1766


if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1:
        tokenize(open(sys.argv[1]).readline)
    else:
        tokenize(sys.stdin.readline)