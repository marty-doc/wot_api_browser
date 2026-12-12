# Embedded file name: scripts/common/Lib/sre_parse.py
import sys
from sre_constants import *
SPECIAL_CHARS = '.\\[{()*+?^$|'
REPEAT_CHARS = '*+?{'
DIGITS = set('0123456789')
OCTDIGITS = set('01234567')
HEXDIGITS = set('0123456789abcdefABCDEF')
ASCIILETTERS = set('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ')
WHITESPACE = set(' \t\n\r\x0b\x0c')
ESCAPES = {'\\a': (LITERAL, ord('\x07')),
 '\\b': (LITERAL, ord('\x08')),
 '\\f': (LITERAL, ord('\x0c')),
 '\\n': (LITERAL, ord('\n')),
 '\\r': (LITERAL, ord('\r')),
 '\\t': (LITERAL, ord('\t')),
 '\\v': (LITERAL, ord('\x0b')),
 '\\\\': (LITERAL, ord('\\'))}
CATEGORIES = {'\\A': (AT, AT_BEGINNING_STRING),
 '\\b': (AT, AT_BOUNDARY),
 '\\B': (AT, AT_NON_BOUNDARY),
 '\\d': (IN, [(CATEGORY, CATEGORY_DIGIT)]),
 '\\D': (IN, [(CATEGORY, CATEGORY_NOT_DIGIT)]),
 '\\s': (IN, [(CATEGORY, CATEGORY_SPACE)]),
 '\\S': (IN, [(CATEGORY, CATEGORY_NOT_SPACE)]),
 '\\w': (IN, [(CATEGORY, CATEGORY_WORD)]),
 '\\W': (IN, [(CATEGORY, CATEGORY_NOT_WORD)]),
 '\\Z': (AT, AT_END_STRING)}
FLAGS = {'i': SRE_FLAG_IGNORECASE,
 'L': SRE_FLAG_LOCALE,
 'm': SRE_FLAG_MULTILINE,
 's': SRE_FLAG_DOTALL,
 'x': SRE_FLAG_VERBOSE,
 't': SRE_FLAG_TEMPLATE,
 'u': SRE_FLAG_UNICODE}

class Pattern():

    def __init__(self):
        self.flags = 0
        self.open = []
        self.groups = 1
        self.groupdict = {}
        self.lookbehind = 0

    def opengroup(self, name = None):
        gid = self.groups
        self.groups = gid + 1
        if name is not None:
            ogid = self.groupdict.get(name, None)
            if ogid is not None:
                raise error, 'redefinition of group name %s as group %d; was group %d' % (repr(name), gid, ogid)
            self.groupdict[name] = gid
        self.open.append(gid)
        return gid

    def closegroup(self, gid):
        self.open.remove(gid)

    def checkgroup(self, gid):
        return gid < self.groups and gid not in self.open


class SubPattern():

    def __init__(self, pattern, data = None):
        self.pattern = pattern
        if data is None:
            data = []
        self.data = data
        self.width = None
        return

    def dump(self, level = 0):
        seqtypes = (tuple, list)
        for op, av in self.data:
            print level * '  ' + op,
            if op == IN:
                print
                for op, a in av:
                    print (level + 1) * '  ' + op, a

            elif op == BRANCH:
                print
                for i, a in enumerate(av[1]):
                    if i:
                        print level * '  ' + 'or'
                    a.dump(level + 1)

            elif op == GROUPREF_EXISTS:
                condgroup, item_yes, item_no = av
                print condgroup
                item_yes.dump(level + 1)
                if item_no:
                    print level * '  ' + 'else'
                    item_no.dump(level + 1)
            elif isinstance(av, seqtypes):
                nl = 0
                for a in av:
                    if isinstance(a, SubPattern):
                        if not nl:
                            print
                        a.dump(level + 1)
                        nl = 1
                    else:
                        print a,
                        nl = 0

                if not nl:
                    print
            else:
                print av

    def __repr__(self):
        return repr(self.data)

    def __len__(self):
        return len(self.data)

    def __delitem__(self, index):
        del self.data[index]

    def __getitem__(self, index):
        if isinstance(index, slice):
            return SubPattern(self.pattern, self.data[index])
        return self.data[index]

    def __setitem__(self, index, code):
        self.data[index] = code

    def insert(self, index, code):
        self.data.insert(index, code)

    def append(self, code):
        self.data.append(code)

    def getwidth(self):
        if self.width:
            return self.width
        lo = hi = 0
        UNITCODES = (ANY,
         RANGE,
         IN,
         LITERAL,
         NOT_LITERAL,
         CATEGORY)
        REPEATCODES = (MIN_REPEAT, MAX_REPEAT)
        for op, av in self.data:
            if op is BRANCH:
                i = MAXREPEAT - 1
                j = 0
                for av in av[1]:
                    l, h = av.getwidth()
                    i = min(i, l)
                    j = max(j, h)

                lo = lo + i
                hi = hi + j
            elif op is CALL:
                i, j = av.getwidth()
                lo = lo + i
                hi = hi + j
            elif op is SUBPATTERN:
                i, j = av[1].getwidth()
                lo = lo + i
                hi = hi + j
            elif op in REPEATCODES:
                i, j = av[2].getwidth()
                lo = lo + i * av[0]
                hi = hi + j * av[1]
            elif op in UNITCODES:
                lo = lo + 1
                hi = hi + 1
            elif op == SUCCESS:
                break

        self.width = (min(lo, MAXREPEAT - 1), min(hi, MAXREPEAT))
        return self.width


class Tokenizer():

    def __init__(self, string):
        self.string = string
        self.index = 0
        self.__next()

    def __next(self):
        if self.index >= len(self.string):
            self.next = None
            return
        else:
            char = self.string[self.index]
            if char[0] == '\\':
                try:
                    c = self.string[self.index + 1]
                except IndexError:
                    raise error, 'bogus escape (end of line)'

                char = char + c
            self.index = self.index + len(char)
            self.next = char
            return

    def match(self, char, skip = 1):
        if char == self.next:
            if skip:
                self.__next()
            return 1
        return 0

    def get(self):
        this = self.next
        self.__next()
        return this

    def tell(self):
        return (self.index, self.next)

    def seek(self, index):
        self.index, self.next = index


def isident(char):
    return 'a' <= char <= 'z' or 'A' <= char <= 'Z' or char == '_'


def isdigit(char):
    return '0' <= char <= '9'


def isname(name):
    if not isident(name[0]):
        return False
    for char in name[1:]:
        if not isident(char) and not isdigit(char):
            return False

    return True


def _class_escape(source, escape, nested):
    code = ESCAPES.get(escape)
    if code:
        return code
    code = CATEGORIES.get(escape)
    if code and code[0] == IN:
        return code
    try:
        c = escape[1:2]
        if c == 'x':
            while source.next in HEXDIGITS and len(escape) < 4:
                escape = escape + source.get()

            escape = escape[2:]
            if len(escape) != 2:
                raise error, 'bogus escape: %s' % repr('\\' + escape)
            return (LITERAL, int(escape, 16) & 255)
        if c in OCTDIGITS:
            while source.next in OCTDIGITS and len(escape) < 4:
                escape = escape + source.get()

            escape = escape[1:]
            return (LITERAL, int(escape, 8) & 255)
        if c in DIGITS:
            raise error, 'bogus escape: %s' % repr(escape)
        if len(escape) == 2:
            if sys.py3kwarning and c in ASCIILETTERS:
                import warnings
                if c in 'Uu':
                    warnings.warn('bad escape %s; Unicode escapes are supported only since Python 3.3' % escape, FutureWarning, stacklevel=nested + 6)
                else:
                    warnings.warnpy3k('bad escape %s' % escape, DeprecationWarning, stacklevel=nested + 6)
            return (LITERAL, ord(escape[1]))
    except ValueError:
        pass

    raise error, 'bogus escape: %s' % repr(escape)


def _escape(source, escape, state, nested):
    code = CATEGORIES.get(escape)
    if code:
        return code
    code = ESCAPES.get(escape)
    if code:
        return code
    try:
        c = escape[1:2]
        if c == 'x':
            while source.next in HEXDIGITS and len(escape) < 4:
                escape = escape + source.get()

            if len(escape) != 4:
                raise ValueError
            return (LITERAL, int(escape[2:], 16) & 255)
        if c == '0':
            while source.next in OCTDIGITS and len(escape) < 4:
                escape = escape + source.get()

            return (LITERAL, int(escape[1:], 8) & 255)
        if c in DIGITS:
            if source.next in DIGITS:
                escape = escape + source.get()
                if escape[1] in OCTDIGITS and escape[2] in OCTDIGITS and source.next in OCTDIGITS:
                    escape = escape + source.get()
                    return (LITERAL, int(escape[1:], 8) & 255)
            group = int(escape[1:])
            if group < state.groups:
                if not state.checkgroup(group):
                    raise error, 'cannot refer to open group'
                if state.lookbehind:
                    import warnings
                    warnings.warn('group references in lookbehind assertions are not supported', RuntimeWarning, stacklevel=nested + 6)
                return (GROUPREF, group)
            raise ValueError
        if len(escape) == 2:
            if sys.py3kwarning and c in ASCIILETTERS:
                import warnings
                if c in 'Uu':
                    warnings.warn('bad escape %s; Unicode escapes are supported only since Python 3.3' % escape, FutureWarning, stacklevel=nested + 6)
                else:
                    warnings.warnpy3k('bad escape %s' % escape, DeprecationWarning, stacklevel=nested + 6)
            return (LITERAL, ord(escape[1]))
    except ValueError:
        pass

    raise error, 'bogus escape: %s' % repr(escape)


def _parse_sub--- This code section failed: ---

0	BUILD_LIST_0      None
3	STORE_FAST        'items'

6	LOAD_FAST         'items'
9	LOAD_ATTR         'append'
12	STORE_FAST        'itemsappend'

15	LOAD_FAST         'source'
18	LOAD_ATTR         'match'
21	STORE_FAST        'sourcematch'

24	SETUP_LOOP        '123'

27	LOAD_FAST         'itemsappend'
30	LOAD_GLOBAL       '_parse'
33	LOAD_FAST         'source'
36	LOAD_FAST         'state'
39	LOAD_FAST         'nested'
42	LOAD_CONST        1
45	BINARY_ADD        None
46	CALL_FUNCTION_3   None
49	CALL_FUNCTION_1   None
52	POP_TOP           None

53	LOAD_FAST         'sourcematch'
56	LOAD_CONST        '|'
59	CALL_FUNCTION_1   None
62	POP_JUMP_IF_FALSE '71'

65	CONTINUE          '27'
68	JUMP_FORWARD      '71'
71_0	COME_FROM         '68'

71	LOAD_FAST         'nested'
74	POP_JUMP_IF_TRUE  '81'

77	BREAK_LOOP        None
78	JUMP_FORWARD      '81'
81_0	COME_FROM         '78'

81	LOAD_FAST         'source'
84	LOAD_ATTR         'next'
87	UNARY_NOT         None
88	POP_JUMP_IF_TRUE  '106'
91	LOAD_FAST         'sourcematch'
94	LOAD_CONST        ')'
97	LOAD_CONST        0
100	CALL_FUNCTION_2   None
103_0	COME_FROM         '88'
103	POP_JUMP_IF_FALSE '110'

106	BREAK_LOOP        None
107	JUMP_BACK         '27'

110	LOAD_GLOBAL       'error'
113	LOAD_CONST        'pattern not properly closed'
116	RAISE_VARARGS_2   None
119	JUMP_BACK         '27'
122	POP_BLOCK         None
123_0	COME_FROM         '24'

123	LOAD_GLOBAL       'len'
126	LOAD_FAST         'items'
129	CALL_FUNCTION_1   None
132	LOAD_CONST        1
135	COMPARE_OP        '=='
138	POP_JUMP_IF_FALSE '149'

141	LOAD_FAST         'items'
144	LOAD_CONST        0
147	BINARY_SUBSCR     None
148	RETURN_END_IF     None

149	LOAD_GLOBAL       'SubPattern'
152	LOAD_FAST         'state'
155	CALL_FUNCTION_1   None
158	STORE_FAST        'subpattern'

161	LOAD_FAST         'subpattern'
164	LOAD_ATTR         'append'
167	STORE_FAST        'subpatternappend'

170	SETUP_LOOP        '293'

173	LOAD_CONST        None
176	STORE_FAST        'prefix'

179	SETUP_LOOP        '288'
182	LOAD_FAST         'items'
185	GET_ITER          None
186	FOR_ITER          '250'
189	STORE_FAST        'item'

192	LOAD_FAST         'item'
195	POP_JUMP_IF_TRUE  '202'

198	BREAK_LOOP        None
199	JUMP_FORWARD      '202'
202_0	COME_FROM         '199'

202	LOAD_FAST         'prefix'
205	LOAD_CONST        None
208	COMPARE_OP        'is'
211	POP_JUMP_IF_FALSE '227'

214	LOAD_FAST         'item'
217	LOAD_CONST        0
220	BINARY_SUBSCR     None
221	STORE_FAST        'prefix'
224	JUMP_BACK         '186'

227	LOAD_FAST         'item'
230	LOAD_CONST        0
233	BINARY_SUBSCR     None
234	LOAD_FAST         'prefix'
237	COMPARE_OP        '!='
240	POP_JUMP_IF_FALSE '186'

243	BREAK_LOOP        None
244	JUMP_BACK         '186'
247	JUMP_BACK         '186'
250	POP_BLOCK         None

251	SETUP_LOOP        '275'
254	LOAD_FAST         'items'
257	GET_ITER          None
258	FOR_ITER          '274'
261	STORE_FAST        'item'

264	LOAD_FAST         'item'
267	LOAD_CONST        0
270	DELETE_SUBSCR     None
271	JUMP_BACK         '258'
274	POP_BLOCK         None
275_0	COME_FROM         '251'

275	LOAD_FAST         'subpatternappend'
278	LOAD_FAST         'prefix'
281	CALL_FUNCTION_1   None
284	POP_TOP           None

285	CONTINUE          '173'
288_0	COME_FROM         '179'

288	BREAK_LOOP        None
289	JUMP_BACK         '173'
292	POP_BLOCK         None
293_0	COME_FROM         '170'

293	SETUP_LOOP        '418'
296	LOAD_FAST         'items'
299	GET_ITER          None
300	FOR_ITER          '351'
303	STORE_FAST        'item'

306	LOAD_GLOBAL       'len'
309	LOAD_FAST         'item'
312	CALL_FUNCTION_1   None
315	LOAD_CONST        1
318	COMPARE_OP        '!='
321	POP_JUMP_IF_TRUE  '344'
324	LOAD_FAST         'item'
327	LOAD_CONST        0
330	BINARY_SUBSCR     None
331	LOAD_CONST        0
334	BINARY_SUBSCR     None
335	LOAD_GLOBAL       'LITERAL'
338	COMPARE_OP        '!='
341_0	COME_FROM         '321'
341	POP_JUMP_IF_FALSE '300'

344	BREAK_LOOP        None
345	JUMP_BACK         '300'
348	JUMP_BACK         '300'
351	POP_BLOCK         None

352	BUILD_LIST_0      None
355	STORE_FAST        'set'

358	LOAD_FAST         'set'
361	LOAD_ATTR         'append'
364	STORE_FAST        'setappend'

367	SETUP_LOOP        '398'
370	LOAD_FAST         'items'
373	GET_ITER          None
374	FOR_ITER          '397'
377	STORE_FAST        'item'

380	LOAD_FAST         'setappend'
383	LOAD_FAST         'item'
386	LOAD_CONST        0
389	BINARY_SUBSCR     None
390	CALL_FUNCTION_1   None
393	POP_TOP           None
394	JUMP_BACK         '374'
397	POP_BLOCK         None
398_0	COME_FROM         '367'

398	LOAD_FAST         'subpatternappend'
401	LOAD_GLOBAL       'IN'
404	LOAD_FAST         'set'
407	BUILD_TUPLE_2     None
410	CALL_FUNCTION_1   None
413	POP_TOP           None

414	LOAD_FAST         'subpattern'
417	RETURN_VALUE      None
418_0	COME_FROM         '293'

418	LOAD_FAST         'subpattern'
421	LOAD_ATTR         'append'
424	LOAD_GLOBAL       'BRANCH'
427	LOAD_CONST        None
430	LOAD_FAST         'items'
433	BUILD_TUPLE_2     None
436	BUILD_TUPLE_2     None
439	CALL_FUNCTION_1   None
442	POP_TOP           None

443	LOAD_FAST         'subpattern'
446	RETURN_VALUE      None

Syntax error at or near `POP_BLOCK' token at offset 122


def _parse_sub_cond(source, state, condgroup, nested):
    item_yes = _parse(source, state, nested + 1)
    if source.match('|'):
        item_no = _parse(source, state, nested + 1)
        if source.match('|'):
            raise error, 'conditional backref with more than two branches'
    else:
        item_no = None
    if source.next and not source.match(')', 0):
        raise error, 'pattern not properly closed'
    subpattern = SubPattern(state)
    subpattern.append((GROUPREF_EXISTS, (condgroup, item_yes, item_no)))
    return subpattern


_PATTERNENDERS = set('|)')
_ASSERTCHARS = set('=!<')
_LOOKBEHINDASSERTCHARS = set('=!')
_REPEATCODES = set([MIN_REPEAT, MAX_REPEAT])

def _parse--- This code section failed: ---

0	LOAD_GLOBAL       'SubPattern'
3	LOAD_FAST         'state'
6	CALL_FUNCTION_1   None
9	STORE_FAST        'subpattern'

12	LOAD_FAST         'subpattern'
15	LOAD_ATTR         'append'
18	STORE_FAST        'subpatternappend'

21	LOAD_FAST         'source'
24	LOAD_ATTR         'get'
27	STORE_FAST        'sourceget'

30	LOAD_FAST         'source'
33	LOAD_ATTR         'match'
36	STORE_FAST        'sourcematch'

39	LOAD_GLOBAL       'len'
42	STORE_FAST        '_len'

45	LOAD_GLOBAL       '_PATTERNENDERS'
48	STORE_FAST        'PATTERNENDERS'

51	LOAD_GLOBAL       '_ASSERTCHARS'
54	STORE_FAST        'ASSERTCHARS'

57	LOAD_GLOBAL       '_LOOKBEHINDASSERTCHARS'
60	STORE_FAST        'LOOKBEHINDASSERTCHARS'

63	LOAD_GLOBAL       '_REPEATCODES'
66	STORE_FAST        'REPEATCODES'

69	SETUP_LOOP        '3239'

72	LOAD_FAST         'source'
75	LOAD_ATTR         'next'
78	LOAD_FAST         'PATTERNENDERS'
81	COMPARE_OP        'in'
84	POP_JUMP_IF_FALSE '91'

87	BREAK_LOOP        None
88	JUMP_FORWARD      '91'
91_0	COME_FROM         '88'

91	LOAD_FAST         'sourceget'
94	CALL_FUNCTION_0   None
97	STORE_FAST        'this'

100	LOAD_FAST         'this'
103	LOAD_CONST        None
106	COMPARE_OP        'is'
109	POP_JUMP_IF_FALSE '116'

112	BREAK_LOOP        None
113	JUMP_FORWARD      '116'
116_0	COME_FROM         '113'

116	LOAD_FAST         'state'
119	LOAD_ATTR         'flags'
122	LOAD_GLOBAL       'SRE_FLAG_VERBOSE'
125	BINARY_AND        None
126	POP_JUMP_IF_FALSE '200'

129	LOAD_FAST         'this'
132	LOAD_GLOBAL       'WHITESPACE'
135	COMPARE_OP        'in'
138	POP_JUMP_IF_FALSE '147'

141	CONTINUE          '72'
144	JUMP_FORWARD      '147'
147_0	COME_FROM         '144'

147	LOAD_FAST         'this'
150	LOAD_CONST        '#'
153	COMPARE_OP        '=='
156	POP_JUMP_IF_FALSE '200'

159	SETUP_LOOP        '191'

162	LOAD_FAST         'sourceget'
165	CALL_FUNCTION_0   None
168	STORE_FAST        'this'

171	LOAD_FAST         'this'
174	LOAD_CONST        (None, '\n')
177	COMPARE_OP        'in'
180	POP_JUMP_IF_FALSE '162'

183	BREAK_LOOP        None
184	JUMP_BACK         '162'
187	JUMP_BACK         '162'
190	POP_BLOCK         None
191_0	COME_FROM         '159'

191	CONTINUE          '72'
194	JUMP_ABSOLUTE     '200'
197	JUMP_FORWARD      '200'
200_0	COME_FROM         '197'

200	LOAD_FAST         'this'
203	POP_JUMP_IF_FALSE '247'
206	LOAD_FAST         'this'
209	LOAD_CONST        0
212	BINARY_SUBSCR     None
213	LOAD_GLOBAL       'SPECIAL_CHARS'
216	COMPARE_OP        'not in'
219_0	COME_FROM         '203'
219	POP_JUMP_IF_FALSE '247'

222	LOAD_FAST         'subpatternappend'
225	LOAD_GLOBAL       'LITERAL'
228	LOAD_GLOBAL       'ord'
231	LOAD_FAST         'this'
234	CALL_FUNCTION_1   None
237	BUILD_TUPLE_2     None
240	CALL_FUNCTION_1   None
243	POP_TOP           None
244	JUMP_BACK         '72'

247	LOAD_FAST         'this'
250	LOAD_CONST        '['
253	COMPARE_OP        '=='
256	POP_JUMP_IF_FALSE '933'

259	BUILD_LIST_0      None
262	STORE_FAST        'set'

265	LOAD_FAST         'set'
268	LOAD_ATTR         'append'
271	STORE_FAST        'setappend'

274	LOAD_FAST         'sourcematch'
277	LOAD_CONST        '^'
280	CALL_FUNCTION_1   None
283	POP_JUMP_IF_FALSE '305'

286	LOAD_FAST         'setappend'
289	LOAD_GLOBAL       'NEGATE'
292	LOAD_CONST        None
295	BUILD_TUPLE_2     None
298	CALL_FUNCTION_1   None
301	POP_TOP           None
302	JUMP_FORWARD      '305'
305_0	COME_FROM         '302'

305	LOAD_FAST         'set'
308	SLICE+0           None
309	STORE_FAST        'start'

312	SETUP_LOOP        '774'

315	LOAD_FAST         'sourceget'
318	CALL_FUNCTION_0   None
321	STORE_FAST        'this'

324	LOAD_FAST         'this'
327	LOAD_CONST        ']'
330	COMPARE_OP        '=='
333	POP_JUMP_IF_FALSE '352'
336	LOAD_FAST         'set'
339	LOAD_FAST         'start'
342	COMPARE_OP        '!='
345_0	COME_FROM         '333'
345	POP_JUMP_IF_FALSE '352'

348	BREAK_LOOP        None
349	JUMP_FORWARD      '435'

352	LOAD_FAST         'this'
355	POP_JUMP_IF_FALSE '399'
358	LOAD_FAST         'this'
361	LOAD_CONST        0
364	BINARY_SUBSCR     None
365	LOAD_CONST        '\\'
368	COMPARE_OP        '=='
371_0	COME_FROM         '355'
371	POP_JUMP_IF_FALSE '399'

374	LOAD_GLOBAL       '_class_escape'
377	LOAD_FAST         'source'
380	LOAD_FAST         'this'
383	LOAD_FAST         'nested'
386	LOAD_CONST        1
389	BINARY_ADD        None
390	CALL_FUNCTION_3   None
393	STORE_FAST        'code1'
396	JUMP_FORWARD      '435'

399	LOAD_FAST         'this'
402	POP_JUMP_IF_FALSE '426'

405	LOAD_GLOBAL       'LITERAL'
408	LOAD_GLOBAL       'ord'
411	LOAD_FAST         'this'
414	CALL_FUNCTION_1   None
417	BUILD_TUPLE_2     None
420	STORE_FAST        'code1'
423	JUMP_FORWARD      '435'

426	LOAD_GLOBAL       'error'
429	LOAD_CONST        'unexpected end of regular expression'
432	RAISE_VARARGS_2   None
435_0	COME_FROM         '349'
435_1	COME_FROM         '396'
435_2	COME_FROM         '423'

435	LOAD_FAST         'sourcematch'
438	LOAD_CONST        '-'
441	CALL_FUNCTION_1   None
444	POP_JUMP_IF_FALSE '727'

447	LOAD_FAST         'sourceget'
450	CALL_FUNCTION_0   None
453	STORE_FAST        'this'

456	LOAD_FAST         'this'
459	LOAD_CONST        ']'
462	COMPARE_OP        '=='
465	POP_JUMP_IF_FALSE '537'

468	LOAD_FAST         'code1'
471	LOAD_CONST        0
474	BINARY_SUBSCR     None
475	LOAD_GLOBAL       'IN'
478	COMPARE_OP        'is'
481	POP_JUMP_IF_FALSE '501'

484	LOAD_FAST         'code1'
487	LOAD_CONST        1
490	BINARY_SUBSCR     None
491	LOAD_CONST        0
494	BINARY_SUBSCR     None
495	STORE_FAST        'code1'
498	JUMP_FORWARD      '501'
501_0	COME_FROM         '498'

501	LOAD_FAST         'setappend'
504	LOAD_FAST         'code1'
507	CALL_FUNCTION_1   None
510	POP_TOP           None

511	LOAD_FAST         'setappend'
514	LOAD_GLOBAL       'LITERAL'
517	LOAD_GLOBAL       'ord'
520	LOAD_CONST        '-'
523	CALL_FUNCTION_1   None
526	BUILD_TUPLE_2     None
529	CALL_FUNCTION_1   None
532	POP_TOP           None

533	BREAK_LOOP        None
534	JUMP_ABSOLUTE     '770'

537	LOAD_FAST         'this'
540	POP_JUMP_IF_FALSE '715'

543	LOAD_FAST         'this'
546	LOAD_CONST        0
549	BINARY_SUBSCR     None
550	LOAD_CONST        '\\'
553	COMPARE_OP        '=='
556	POP_JUMP_IF_FALSE '584'

559	LOAD_GLOBAL       '_class_escape'
562	LOAD_FAST         'source'
565	LOAD_FAST         'this'
568	LOAD_FAST         'nested'
571	LOAD_CONST        1
574	BINARY_ADD        None
575	CALL_FUNCTION_3   None
578	STORE_FAST        'code2'
581	JUMP_FORWARD      '602'

584	LOAD_GLOBAL       'LITERAL'
587	LOAD_GLOBAL       'ord'
590	LOAD_FAST         'this'
593	CALL_FUNCTION_1   None
596	BUILD_TUPLE_2     None
599	STORE_FAST        'code2'
602_0	COME_FROM         '581'

602	LOAD_FAST         'code1'
605	LOAD_CONST        0
608	BINARY_SUBSCR     None
609	LOAD_GLOBAL       'LITERAL'
612	COMPARE_OP        '!='
615	POP_JUMP_IF_TRUE  '634'
618	LOAD_FAST         'code2'
621	LOAD_CONST        0
624	BINARY_SUBSCR     None
625	LOAD_GLOBAL       'LITERAL'
628	COMPARE_OP        '!='
631_0	COME_FROM         '615'
631	POP_JUMP_IF_FALSE '646'

634	LOAD_GLOBAL       'error'
637	LOAD_CONST        'bad character range'
640	RAISE_VARARGS_2   None
643	JUMP_FORWARD      '646'
646_0	COME_FROM         '643'

646	LOAD_FAST         'code1'
649	LOAD_CONST        1
652	BINARY_SUBSCR     None
653	STORE_FAST        'lo'

656	LOAD_FAST         'code2'
659	LOAD_CONST        1
662	BINARY_SUBSCR     None
663	STORE_FAST        'hi'

666	LOAD_FAST         'hi'
669	LOAD_FAST         'lo'
672	COMPARE_OP        '<'
675	POP_JUMP_IF_FALSE '690'

678	LOAD_GLOBAL       'error'
681	LOAD_CONST        'bad character range'
684	RAISE_VARARGS_2   None
687	JUMP_FORWARD      '690'
690_0	COME_FROM         '687'

690	LOAD_FAST         'setappend'
693	LOAD_GLOBAL       'RANGE'
696	LOAD_FAST         'lo'
699	LOAD_FAST         'hi'
702	BUILD_TUPLE_2     None
705	BUILD_TUPLE_2     None
708	CALL_FUNCTION_1   None
711	POP_TOP           None
712	JUMP_ABSOLUTE     '770'

715	LOAD_GLOBAL       'error'
718	LOAD_CONST        'unexpected end of regular expression'
721	RAISE_VARARGS_2   None
724	JUMP_BACK         '315'

727	LOAD_FAST         'code1'
730	LOAD_CONST        0
733	BINARY_SUBSCR     None
734	LOAD_GLOBAL       'IN'
737	COMPARE_OP        'is'
740	POP_JUMP_IF_FALSE '760'

743	LOAD_FAST         'code1'
746	LOAD_CONST        1
749	BINARY_SUBSCR     None
750	LOAD_CONST        0
753	BINARY_SUBSCR     None
754	STORE_FAST        'code1'
757	JUMP_FORWARD      '760'
760_0	COME_FROM         '757'

760	LOAD_FAST         'setappend'
763	LOAD_FAST         'code1'
766	CALL_FUNCTION_1   None
769	POP_TOP           None
770	JUMP_BACK         '315'
773	POP_BLOCK         None
774_0	COME_FROM         '312'

774	LOAD_FAST         '_len'
777	LOAD_FAST         'set'
780	CALL_FUNCTION_1   None
783	LOAD_CONST        1
786	COMPARE_OP        '=='
789	POP_JUMP_IF_FALSE '829'
792	LOAD_FAST         'set'
795	LOAD_CONST        0
798	BINARY_SUBSCR     None
799	LOAD_CONST        0
802	BINARY_SUBSCR     None
803	LOAD_GLOBAL       'LITERAL'
806	COMPARE_OP        'is'
809_0	COME_FROM         '789'
809	POP_JUMP_IF_FALSE '829'

812	LOAD_FAST         'subpatternappend'
815	LOAD_FAST         'set'
818	LOAD_CONST        0
821	BINARY_SUBSCR     None
822	CALL_FUNCTION_1   None
825	POP_TOP           None
826	JUMP_ABSOLUTE     '3235'

829	LOAD_FAST         '_len'
832	LOAD_FAST         'set'
835	CALL_FUNCTION_1   None
838	LOAD_CONST        2
841	COMPARE_OP        '=='
844	POP_JUMP_IF_FALSE '914'
847	LOAD_FAST         'set'
850	LOAD_CONST        0
853	BINARY_SUBSCR     None
854	LOAD_CONST        0
857	BINARY_SUBSCR     None
858	LOAD_GLOBAL       'NEGATE'
861	COMPARE_OP        'is'
864	POP_JUMP_IF_FALSE '914'
867	LOAD_FAST         'set'
870	LOAD_CONST        1
873	BINARY_SUBSCR     None
874	LOAD_CONST        0
877	BINARY_SUBSCR     None
878	LOAD_GLOBAL       'LITERAL'
881	COMPARE_OP        'is'
884_0	COME_FROM         '844'
884_1	COME_FROM         '864'
884	POP_JUMP_IF_FALSE '914'

887	LOAD_FAST         'subpatternappend'
890	LOAD_GLOBAL       'NOT_LITERAL'
893	LOAD_FAST         'set'
896	LOAD_CONST        1
899	BINARY_SUBSCR     None
900	LOAD_CONST        1
903	BINARY_SUBSCR     None
904	BUILD_TUPLE_2     None
907	CALL_FUNCTION_1   None
910	POP_TOP           None
911	JUMP_ABSOLUTE     '3235'

914	LOAD_FAST         'subpatternappend'
917	LOAD_GLOBAL       'IN'
920	LOAD_FAST         'set'
923	BUILD_TUPLE_2     None
926	CALL_FUNCTION_1   None
929	POP_TOP           None
930	JUMP_BACK         '72'

933	LOAD_FAST         'this'
936	POP_JUMP_IF_FALSE '1592'
939	LOAD_FAST         'this'
942	LOAD_CONST        0
945	BINARY_SUBSCR     None
946	LOAD_GLOBAL       'REPEAT_CHARS'
949	COMPARE_OP        'in'
952_0	COME_FROM         '936'
952	POP_JUMP_IF_FALSE '1592'

955	LOAD_FAST         'this'
958	LOAD_CONST        '?'
961	COMPARE_OP        '=='
964	POP_JUMP_IF_FALSE '982'

967	LOAD_CONST        (0, 1)
970	UNPACK_SEQUENCE_2 None
973	STORE_FAST        'min'
976	STORE_FAST        'max'
979	JUMP_FORWARD      '1410'

982	LOAD_FAST         'this'
985	LOAD_CONST        '*'
988	COMPARE_OP        '=='
991	POP_JUMP_IF_FALSE '1010'

994	LOAD_CONST        0
997	LOAD_GLOBAL       'MAXREPEAT'
1000	ROT_TWO           None
1001	STORE_FAST        'min'
1004	STORE_FAST        'max'
1007	JUMP_FORWARD      '1410'

1010	LOAD_FAST         'this'
1013	LOAD_CONST        '+'
1016	COMPARE_OP        '=='
1019	POP_JUMP_IF_FALSE '1038'

1022	LOAD_CONST        1
1025	LOAD_GLOBAL       'MAXREPEAT'
1028	ROT_TWO           None
1029	STORE_FAST        'min'
1032	STORE_FAST        'max'
1035	JUMP_FORWARD      '1410'

1038	LOAD_FAST         'this'
1041	LOAD_CONST        '{'
1044	COMPARE_OP        '=='
1047	POP_JUMP_IF_FALSE '1401'

1050	LOAD_FAST         'source'
1053	LOAD_ATTR         'next'
1056	LOAD_CONST        '}'
1059	COMPARE_OP        '=='
1062	POP_JUMP_IF_FALSE '1093'

1065	LOAD_FAST         'subpatternappend'
1068	LOAD_GLOBAL       'LITERAL'
1071	LOAD_GLOBAL       'ord'
1074	LOAD_FAST         'this'
1077	CALL_FUNCTION_1   None
1080	BUILD_TUPLE_2     None
1083	CALL_FUNCTION_1   None
1086	POP_TOP           None

1087	CONTINUE          '72'
1090	JUMP_FORWARD      '1093'
1093_0	COME_FROM         '1090'

1093	LOAD_FAST         'source'
1096	LOAD_ATTR         'tell'
1099	CALL_FUNCTION_0   None
1102	STORE_FAST        'here'

1105	LOAD_CONST        0
1108	LOAD_GLOBAL       'MAXREPEAT'
1111	ROT_TWO           None
1112	STORE_FAST        'min'
1115	STORE_FAST        'max'

1118	LOAD_CONST        ''
1121	DUP_TOP           None
1122	STORE_FAST        'lo'
1125	STORE_FAST        'hi'

1128	SETUP_LOOP        '1166'
1131	LOAD_FAST         'source'
1134	LOAD_ATTR         'next'
1137	LOAD_GLOBAL       'DIGITS'
1140	COMPARE_OP        'in'
1143	POP_JUMP_IF_FALSE '1165'

1146	LOAD_FAST         'lo'
1149	LOAD_FAST         'source'
1152	LOAD_ATTR         'get'
1155	CALL_FUNCTION_0   None
1158	BINARY_ADD        None
1159	STORE_FAST        'lo'
1162	JUMP_BACK         '1131'
1165	POP_BLOCK         None
1166_0	COME_FROM         '1128'

1166	LOAD_FAST         'sourcematch'
1169	LOAD_CONST        ','
1172	CALL_FUNCTION_1   None
1175	POP_JUMP_IF_FALSE '1216'

1178	SETUP_LOOP        '1222'
1181	LOAD_FAST         'source'
1184	LOAD_ATTR         'next'
1187	LOAD_GLOBAL       'DIGITS'
1190	COMPARE_OP        'in'
1193	POP_JUMP_IF_FALSE '1212'

1196	LOAD_FAST         'hi'
1199	LOAD_FAST         'sourceget'
1202	CALL_FUNCTION_0   None
1205	BINARY_ADD        None
1206	STORE_FAST        'hi'
1209	JUMP_BACK         '1181'
1212	POP_BLOCK         None
1213_0	COME_FROM         '1178'
1213	JUMP_FORWARD      '1222'

1216	LOAD_FAST         'lo'
1219	STORE_FAST        'hi'
1222_0	COME_FROM         '1213'

1222	LOAD_FAST         'sourcematch'
1225	LOAD_CONST        '}'
1228	CALL_FUNCTION_1   None
1231	POP_JUMP_IF_TRUE  '1275'

1234	LOAD_FAST         'subpatternappend'
1237	LOAD_GLOBAL       'LITERAL'
1240	LOAD_GLOBAL       'ord'
1243	LOAD_FAST         'this'
1246	CALL_FUNCTION_1   None
1249	BUILD_TUPLE_2     None
1252	CALL_FUNCTION_1   None
1255	POP_TOP           None

1256	LOAD_FAST         'source'
1259	LOAD_ATTR         'seek'
1262	LOAD_FAST         'here'
1265	CALL_FUNCTION_1   None
1268	POP_TOP           None

1269	CONTINUE          '72'
1272	JUMP_FORWARD      '1275'
1275_0	COME_FROM         '1272'

1275	LOAD_FAST         'lo'
1278	POP_JUMP_IF_FALSE '1323'

1281	LOAD_GLOBAL       'int'
1284	LOAD_FAST         'lo'
1287	CALL_FUNCTION_1   None
1290	STORE_FAST        'min'

1293	LOAD_FAST         'min'
1296	LOAD_GLOBAL       'MAXREPEAT'
1299	COMPARE_OP        '>='
1302	POP_JUMP_IF_FALSE '1323'

1305	LOAD_GLOBAL       'OverflowError'
1308	LOAD_CONST        'the repetition number is too large'
1311	CALL_FUNCTION_1   None
1314	RAISE_VARARGS_1   None
1317	JUMP_ABSOLUTE     '1323'
1320	JUMP_FORWARD      '1323'
1323_0	COME_FROM         '1320'

1323	LOAD_FAST         'hi'
1326	POP_JUMP_IF_FALSE '1410'

1329	LOAD_GLOBAL       'int'
1332	LOAD_FAST         'hi'
1335	CALL_FUNCTION_1   None
1338	STORE_FAST        'max'

1341	LOAD_FAST         'max'
1344	LOAD_GLOBAL       'MAXREPEAT'
1347	COMPARE_OP        '>='
1350	POP_JUMP_IF_FALSE '1368'

1353	LOAD_GLOBAL       'OverflowError'
1356	LOAD_CONST        'the repetition number is too large'
1359	CALL_FUNCTION_1   None
1362	RAISE_VARARGS_1   None
1365	JUMP_FORWARD      '1368'
1368_0	COME_FROM         '1365'

1368	LOAD_FAST         'max'
1371	LOAD_FAST         'min'
1374	COMPARE_OP        '<'
1377	POP_JUMP_IF_FALSE '1398'

1380	LOAD_GLOBAL       'error'
1383	LOAD_CONST        'bad repeat interval'
1386	CALL_FUNCTION_1   None
1389	RAISE_VARARGS_1   None
1392	JUMP_ABSOLUTE     '1398'
1395	JUMP_ABSOLUTE     '1410'
1398	JUMP_FORWARD      '1410'

1401	LOAD_GLOBAL       'error'
1404	LOAD_CONST        'not supported'
1407	RAISE_VARARGS_2   None
1410_0	COME_FROM         '979'
1410_1	COME_FROM         '1007'
1410_2	COME_FROM         '1035'
1410_3	COME_FROM         '1398'

1410	LOAD_FAST         'subpattern'
1413	POP_JUMP_IF_FALSE '1429'

1416	LOAD_FAST         'subpattern'
1419	LOAD_CONST        -1
1422	SLICE+1           None
1423	STORE_FAST        'item'
1426	JUMP_FORWARD      '1435'

1429	LOAD_CONST        None
1432	STORE_FAST        'item'
1435_0	COME_FROM         '1426'

1435	LOAD_FAST         'item'
1438	UNARY_NOT         None
1439	POP_JUMP_IF_TRUE  '1480'
1442	LOAD_FAST         '_len'
1445	LOAD_FAST         'item'
1448	CALL_FUNCTION_1   None
1451	LOAD_CONST        1
1454	COMPARE_OP        '=='
1457	POP_JUMP_IF_FALSE '1492'
1460	LOAD_FAST         'item'
1463	LOAD_CONST        0
1466	BINARY_SUBSCR     None
1467	LOAD_CONST        0
1470	BINARY_SUBSCR     None
1471	LOAD_GLOBAL       'AT'
1474	COMPARE_OP        '=='
1477_0	COME_FROM         '1439'
1477_1	COME_FROM         '1457'
1477	POP_JUMP_IF_FALSE '1492'

1480	LOAD_GLOBAL       'error'
1483	LOAD_CONST        'nothing to repeat'
1486	RAISE_VARARGS_2   None
1489	JUMP_FORWARD      '1492'
1492_0	COME_FROM         '1489'

1492	LOAD_FAST         'item'
1495	LOAD_CONST        0
1498	BINARY_SUBSCR     None
1499	LOAD_CONST        0
1502	BINARY_SUBSCR     None
1503	LOAD_FAST         'REPEATCODES'
1506	COMPARE_OP        'in'
1509	POP_JUMP_IF_FALSE '1524'

1512	LOAD_GLOBAL       'error'
1515	LOAD_CONST        'multiple repeat'
1518	RAISE_VARARGS_2   None
1521	JUMP_FORWARD      '1524'
1524_0	COME_FROM         '1521'

1524	LOAD_FAST         'sourcematch'
1527	LOAD_CONST        '?'
1530	CALL_FUNCTION_1   None
1533	POP_JUMP_IF_FALSE '1564'

1536	LOAD_GLOBAL       'MIN_REPEAT'
1539	LOAD_FAST         'min'
1542	LOAD_FAST         'max'
1545	LOAD_FAST         'item'
1548	BUILD_TUPLE_3     None
1551	BUILD_TUPLE_2     None
1554	LOAD_FAST         'subpattern'
1557	LOAD_CONST        -1
1560	STORE_SUBSCR      None
1561	JUMP_ABSOLUTE     '3235'

1564	LOAD_GLOBAL       'MAX_REPEAT'
1567	LOAD_FAST         'min'
1570	LOAD_FAST         'max'
1573	LOAD_FAST         'item'
1576	BUILD_TUPLE_3     None
1579	BUILD_TUPLE_2     None
1582	LOAD_FAST         'subpattern'
1585	LOAD_CONST        -1
1588	STORE_SUBSCR      None
1589	JUMP_BACK         '72'

1592	LOAD_FAST         'this'
1595	LOAD_CONST        '.'
1598	COMPARE_OP        '=='
1601	POP_JUMP_IF_FALSE '1623'

1604	LOAD_FAST         'subpatternappend'
1607	LOAD_GLOBAL       'ANY'
1610	LOAD_CONST        None
1613	BUILD_TUPLE_2     None
1616	CALL_FUNCTION_1   None
1619	POP_TOP           None
1620	JUMP_BACK         '72'

1623	LOAD_FAST         'this'
1626	LOAD_CONST        '('
1629	COMPARE_OP        '=='
1632	POP_JUMP_IF_FALSE '3101'

1635	LOAD_CONST        1
1638	STORE_FAST        'group'

1641	LOAD_CONST        None
1644	STORE_FAST        'name'

1647	LOAD_CONST        None
1650	STORE_FAST        'condgroup'

1653	LOAD_FAST         'sourcematch'
1656	LOAD_CONST        '?'
1659	CALL_FUNCTION_1   None
1662	POP_JUMP_IF_FALSE '2858'

1665	LOAD_CONST        0
1668	STORE_FAST        'group'

1671	LOAD_FAST         'sourcematch'
1674	LOAD_CONST        'P'
1677	CALL_FUNCTION_1   None
1680	POP_JUMP_IF_FALSE '2145'

1683	LOAD_FAST         'sourcematch'
1686	LOAD_CONST        '<'
1689	CALL_FUNCTION_1   None
1692	POP_JUMP_IF_FALSE '1828'

1695	LOAD_CONST        ''
1698	STORE_FAST        'name'

1701	SETUP_LOOP        '1767'

1704	LOAD_FAST         'sourceget'
1707	CALL_FUNCTION_0   None
1710	STORE_FAST        'char'

1713	LOAD_FAST         'char'
1716	LOAD_CONST        None
1719	COMPARE_OP        'is'
1722	POP_JUMP_IF_FALSE '1737'

1725	LOAD_GLOBAL       'error'
1728	LOAD_CONST        'unterminated name'
1731	RAISE_VARARGS_2   None
1734	JUMP_FORWARD      '1737'
1737_0	COME_FROM         '1734'

1737	LOAD_FAST         'char'
1740	LOAD_CONST        '>'
1743	COMPARE_OP        '=='
1746	POP_JUMP_IF_FALSE '1753'

1749	BREAK_LOOP        None
1750	JUMP_FORWARD      '1753'
1753_0	COME_FROM         '1750'

1753	LOAD_FAST         'name'
1756	LOAD_FAST         'char'
1759	BINARY_ADD        None
1760	STORE_FAST        'name'
1763	JUMP_BACK         '1704'
1766	POP_BLOCK         None
1767_0	COME_FROM         '1701'

1767	LOAD_CONST        1
1770	STORE_FAST        'group'

1773	LOAD_FAST         'name'
1776	POP_JUMP_IF_TRUE  '1794'

1779	LOAD_GLOBAL       'error'
1782	LOAD_CONST        'missing group name'
1785	CALL_FUNCTION_1   None
1788	RAISE_VARARGS_1   None
1791	JUMP_FORWARD      '1794'
1794_0	COME_FROM         '1791'

1794	LOAD_GLOBAL       'isname'
1797	LOAD_FAST         'name'
1800	CALL_FUNCTION_1   None
1803	POP_JUMP_IF_TRUE  '2142'

1806	LOAD_GLOBAL       'error'
1809	LOAD_CONST        'bad character in group name %r'

1812	LOAD_FAST         'name'
1815	BINARY_MODULO     None
1816	CALL_FUNCTION_1   None
1819	RAISE_VARARGS_1   None
1822	JUMP_ABSOLUTE     '2142'
1825	JUMP_ABSOLUTE     '2855'

1828	LOAD_FAST         'sourcematch'
1831	LOAD_CONST        '='
1834	CALL_FUNCTION_1   None
1837	POP_JUMP_IF_FALSE '2096'

1840	LOAD_CONST        ''
1843	STORE_FAST        'name'

1846	SETUP_LOOP        '1912'

1849	LOAD_FAST         'sourceget'
1852	CALL_FUNCTION_0   None
1855	STORE_FAST        'char'

1858	LOAD_FAST         'char'
1861	LOAD_CONST        None
1864	COMPARE_OP        'is'
1867	POP_JUMP_IF_FALSE '1882'

1870	LOAD_GLOBAL       'error'
1873	LOAD_CONST        'unterminated name'
1876	RAISE_VARARGS_2   None
1879	JUMP_FORWARD      '1882'
1882_0	COME_FROM         '1879'

1882	LOAD_FAST         'char'
1885	LOAD_CONST        ')'
1888	COMPARE_OP        '=='
1891	POP_JUMP_IF_FALSE '1898'

1894	BREAK_LOOP        None
1895	JUMP_FORWARD      '1898'
1898_0	COME_FROM         '1895'

1898	LOAD_FAST         'name'
1901	LOAD_FAST         'char'
1904	BINARY_ADD        None
1905	STORE_FAST        'name'
1908	JUMP_BACK         '1849'
1911	POP_BLOCK         None
1912_0	COME_FROM         '1846'

1912	LOAD_FAST         'name'
1915	POP_JUMP_IF_TRUE  '1933'

1918	LOAD_GLOBAL       'error'
1921	LOAD_CONST        'missing group name'
1924	CALL_FUNCTION_1   None
1927	RAISE_VARARGS_1   None
1930	JUMP_FORWARD      '1933'
1933_0	COME_FROM         '1930'

1933	LOAD_GLOBAL       'isname'
1936	LOAD_FAST         'name'
1939	CALL_FUNCTION_1   None
1942	POP_JUMP_IF_TRUE  '1964'

1945	LOAD_GLOBAL       'error'
1948	LOAD_CONST        'bad character in backref group name %r'

1951	LOAD_FAST         'name'
1954	BINARY_MODULO     None
1955	CALL_FUNCTION_1   None
1958	RAISE_VARARGS_1   None
1961	JUMP_FORWARD      '1964'
1964_0	COME_FROM         '1961'

1964	LOAD_FAST         'state'
1967	LOAD_ATTR         'groupdict'
1970	LOAD_ATTR         'get'
1973	LOAD_FAST         'name'
1976	CALL_FUNCTION_1   None
1979	STORE_FAST        'gid'

1982	LOAD_FAST         'gid'
1985	LOAD_CONST        None
1988	COMPARE_OP        'is'
1991	POP_JUMP_IF_FALSE '2024'

1994	LOAD_CONST        'unknown group name: {0!r}'
1997	LOAD_ATTR         'format'
2000	LOAD_FAST         'name'
2003	CALL_FUNCTION_1   None
2006	STORE_FAST        'msg'

2009	LOAD_GLOBAL       'error'
2012	LOAD_FAST         'msg'
2015	CALL_FUNCTION_1   None
2018	RAISE_VARARGS_1   None
2021	JUMP_FORWARD      '2024'
2024_0	COME_FROM         '2021'

2024	LOAD_FAST         'state'
2027	LOAD_ATTR         'lookbehind'
2030	POP_JUMP_IF_FALSE '2074'

2033	LOAD_CONST        -1
2036	LOAD_CONST        None
2039	IMPORT_NAME       'warnings'
2042	STORE_FAST        'warnings'

2045	LOAD_FAST         'warnings'
2048	LOAD_ATTR         'warn'
2051	LOAD_CONST        'group references in lookbehind assertions are not supported'

2054	LOAD_GLOBAL       'RuntimeWarning'
2057	LOAD_CONST        'stacklevel'
2060	LOAD_FAST         'nested'
2063	LOAD_CONST        6
2066	BINARY_ADD        None
2067	CALL_FUNCTION_258 None
2070	POP_TOP           None
2071	JUMP_FORWARD      '2074'
2074_0	COME_FROM         '2071'

2074	LOAD_FAST         'subpatternappend'
2077	LOAD_GLOBAL       'GROUPREF'
2080	LOAD_FAST         'gid'
2083	BUILD_TUPLE_2     None
2086	CALL_FUNCTION_1   None
2089	POP_TOP           None

2090	CONTINUE          '72'
2093	JUMP_ABSOLUTE     '2855'

2096	LOAD_FAST         'sourceget'
2099	CALL_FUNCTION_0   None
2102	STORE_FAST        'char'

2105	LOAD_FAST         'char'
2108	LOAD_CONST        None
2111	COMPARE_OP        'is'
2114	POP_JUMP_IF_FALSE '2129'

2117	LOAD_GLOBAL       'error'
2120	LOAD_CONST        'unexpected end of pattern'
2123	RAISE_VARARGS_2   None
2126	JUMP_FORWARD      '2129'
2129_0	COME_FROM         '2126'

2129	LOAD_GLOBAL       'error'
2132	LOAD_CONST        'unknown specifier: ?P%s'
2135	LOAD_FAST         'char'
2138	BINARY_MODULO     None
2139	RAISE_VARARGS_2   None
2142	JUMP_ABSOLUTE     '2858'

2145	LOAD_FAST         'sourcematch'
2148	LOAD_CONST        ':'
2151	CALL_FUNCTION_1   None
2154	POP_JUMP_IF_FALSE '2166'

2157	LOAD_CONST        2
2160	STORE_FAST        'group'
2163	JUMP_ABSOLUTE     '2858'

2166	LOAD_FAST         'sourcematch'
2169	LOAD_CONST        '#'
2172	CALL_FUNCTION_1   None
2175	POP_JUMP_IF_FALSE '2256'

2178	SETUP_LOOP        '2226'

2181	LOAD_FAST         'source'
2184	LOAD_ATTR         'next'
2187	LOAD_CONST        None
2190	COMPARE_OP        'is'
2193	POP_JUMP_IF_TRUE  '2211'
2196	LOAD_FAST         'source'
2199	LOAD_ATTR         'next'
2202	LOAD_CONST        ')'
2205	COMPARE_OP        '=='
2208_0	COME_FROM         '2193'
2208	POP_JUMP_IF_FALSE '2215'

2211	BREAK_LOOP        None
2212	JUMP_FORWARD      '2215'
2215_0	COME_FROM         '2212'

2215	LOAD_FAST         'sourceget'
2218	CALL_FUNCTION_0   None
2221	POP_TOP           None
2222	JUMP_BACK         '2181'
2225	POP_BLOCK         None
2226_0	COME_FROM         '2178'

2226	LOAD_FAST         'sourcematch'
2229	LOAD_CONST        ')'
2232	CALL_FUNCTION_1   None
2235	POP_JUMP_IF_TRUE  '72'

2238	LOAD_GLOBAL       'error'
2241	LOAD_CONST        'unbalanced parenthesis'
2244	RAISE_VARARGS_2   None
2247	JUMP_BACK         '72'

2250	CONTINUE          '72'
2253	JUMP_ABSOLUTE     '2858'

2256	LOAD_FAST         'source'
2259	LOAD_ATTR         'next'
2262	LOAD_FAST         'ASSERTCHARS'
2265	COMPARE_OP        'in'
2268	POP_JUMP_IF_FALSE '2499'

2271	LOAD_FAST         'sourceget'
2274	CALL_FUNCTION_0   None
2277	STORE_FAST        'char'

2280	LOAD_CONST        1
2283	STORE_FAST        'dir'

2286	LOAD_FAST         'char'
2289	LOAD_CONST        '<'
2292	COMPARE_OP        '=='
2295	POP_JUMP_IF_FALSE '2358'

2298	LOAD_FAST         'source'
2301	LOAD_ATTR         'next'
2304	LOAD_FAST         'LOOKBEHINDASSERTCHARS'
2307	COMPARE_OP        'not in'
2310	POP_JUMP_IF_FALSE '2325'

2313	LOAD_GLOBAL       'error'
2316	LOAD_CONST        'syntax error'
2319	RAISE_VARARGS_2   None
2322	JUMP_FORWARD      '2325'
2325_0	COME_FROM         '2322'

2325	LOAD_CONST        -1
2328	STORE_FAST        'dir'

2331	LOAD_FAST         'sourceget'
2334	CALL_FUNCTION_0   None
2337	STORE_FAST        'char'

2340	LOAD_FAST         'state'
2343	DUP_TOP           None
2344	LOAD_ATTR         'lookbehind'
2347	LOAD_CONST        1
2350	INPLACE_ADD       None
2351	ROT_TWO           None
2352	STORE_ATTR        'lookbehind'
2355	JUMP_FORWARD      '2358'
2358_0	COME_FROM         '2355'

2358	LOAD_GLOBAL       '_parse_sub'
2361	LOAD_FAST         'source'
2364	LOAD_FAST         'state'
2367	LOAD_FAST         'nested'
2370	LOAD_CONST        1
2373	BINARY_ADD        None
2374	CALL_FUNCTION_3   None
2377	STORE_FAST        'p'

2380	LOAD_FAST         'dir'
2383	LOAD_CONST        0
2386	COMPARE_OP        '<'
2389	POP_JUMP_IF_FALSE '2410'

2392	LOAD_FAST         'state'
2395	DUP_TOP           None
2396	LOAD_ATTR         'lookbehind'
2399	LOAD_CONST        1
2402	INPLACE_SUBTRACT  None
2403	ROT_TWO           None
2404	STORE_ATTR        'lookbehind'
2407	JUMP_FORWARD      '2410'
2410_0	COME_FROM         '2407'

2410	LOAD_FAST         'sourcematch'
2413	LOAD_CONST        ')'
2416	CALL_FUNCTION_1   None
2419	POP_JUMP_IF_TRUE  '2434'

2422	LOAD_GLOBAL       'error'
2425	LOAD_CONST        'unbalanced parenthesis'
2428	RAISE_VARARGS_2   None
2431	JUMP_FORWARD      '2434'
2434_0	COME_FROM         '2431'

2434	LOAD_FAST         'char'
2437	LOAD_CONST        '='
2440	COMPARE_OP        '=='
2443	POP_JUMP_IF_FALSE '2471'

2446	LOAD_FAST         'subpatternappend'
2449	LOAD_GLOBAL       'ASSERT'
2452	LOAD_FAST         'dir'
2455	LOAD_FAST         'p'
2458	BUILD_TUPLE_2     None
2461	BUILD_TUPLE_2     None
2464	CALL_FUNCTION_1   None
2467	POP_TOP           None
2468	JUMP_BACK         '72'

2471	LOAD_FAST         'subpatternappend'
2474	LOAD_GLOBAL       'ASSERT_NOT'
2477	LOAD_FAST         'dir'
2480	LOAD_FAST         'p'
2483	BUILD_TUPLE_2     None
2486	BUILD_TUPLE_2     None
2489	CALL_FUNCTION_1   None
2492	POP_TOP           None

2493	CONTINUE          '72'
2496	JUMP_ABSOLUTE     '2858'

2499	LOAD_FAST         'sourcematch'
2502	LOAD_CONST        '('
2505	CALL_FUNCTION_1   None
2508	POP_JUMP_IF_FALSE '2783'

2511	LOAD_CONST        ''
2514	STORE_FAST        'condname'

2517	SETUP_LOOP        '2583'

2520	LOAD_FAST         'sourceget'
2523	CALL_FUNCTION_0   None
2526	STORE_FAST        'char'

2529	LOAD_FAST         'char'
2532	LOAD_CONST        None
2535	COMPARE_OP        'is'
2538	POP_JUMP_IF_FALSE '2553'

2541	LOAD_GLOBAL       'error'
2544	LOAD_CONST        'unterminated name'
2547	RAISE_VARARGS_2   None
2550	JUMP_FORWARD      '2553'
2553_0	COME_FROM         '2550'

2553	LOAD_FAST         'char'
2556	LOAD_CONST        ')'
2559	COMPARE_OP        '=='
2562	POP_JUMP_IF_FALSE '2569'

2565	BREAK_LOOP        None
2566	JUMP_FORWARD      '2569'
2569_0	COME_FROM         '2566'

2569	LOAD_FAST         'condname'
2572	LOAD_FAST         'char'
2575	BINARY_ADD        None
2576	STORE_FAST        'condname'
2579	JUMP_BACK         '2520'
2582	POP_BLOCK         None
2583_0	COME_FROM         '2517'

2583	LOAD_CONST        2
2586	STORE_FAST        'group'

2589	LOAD_FAST         'condname'
2592	POP_JUMP_IF_TRUE  '2610'

2595	LOAD_GLOBAL       'error'
2598	LOAD_CONST        'missing group name'
2601	CALL_FUNCTION_1   None
2604	RAISE_VARARGS_1   None
2607	JUMP_FORWARD      '2610'
2610_0	COME_FROM         '2607'

2610	LOAD_GLOBAL       'isname'
2613	LOAD_FAST         'condname'
2616	CALL_FUNCTION_1   None
2619	POP_JUMP_IF_FALSE '2685'

2622	LOAD_FAST         'state'
2625	LOAD_ATTR         'groupdict'
2628	LOAD_ATTR         'get'
2631	LOAD_FAST         'condname'
2634	CALL_FUNCTION_1   None
2637	STORE_FAST        'condgroup'

2640	LOAD_FAST         'condgroup'
2643	LOAD_CONST        None
2646	COMPARE_OP        'is'
2649	POP_JUMP_IF_FALSE '2730'

2652	LOAD_CONST        'unknown group name: {0!r}'
2655	LOAD_ATTR         'format'
2658	LOAD_FAST         'condname'
2661	CALL_FUNCTION_1   None
2664	STORE_FAST        'msg'

2667	LOAD_GLOBAL       'error'
2670	LOAD_FAST         'msg'
2673	CALL_FUNCTION_1   None
2676	RAISE_VARARGS_1   None
2679	JUMP_ABSOLUTE     '2730'
2682	JUMP_FORWARD      '2730'

2685	SETUP_EXCEPT      '2704'

2688	LOAD_GLOBAL       'int'
2691	LOAD_FAST         'condname'
2694	CALL_FUNCTION_1   None
2697	STORE_FAST        'condgroup'
2700	POP_BLOCK         None
2701	JUMP_FORWARD      '2730'
2704_0	COME_FROM         '2685'

2704	DUP_TOP           None
2705	LOAD_GLOBAL       'ValueError'
2708	COMPARE_OP        'exception match'
2711	POP_JUMP_IF_FALSE '2729'
2714	POP_TOP           None
2715	POP_TOP           None
2716	POP_TOP           None

2717	LOAD_GLOBAL       'error'
2720	LOAD_CONST        'bad character in group name'
2723	RAISE_VARARGS_2   None
2726	JUMP_FORWARD      '2730'
2729	END_FINALLY       None
2730_0	COME_FROM         '2682'
2730_1	COME_FROM         '2701'
2730_2	COME_FROM         '2729'

2730	LOAD_FAST         'state'
2733	LOAD_ATTR         'lookbehind'
2736	POP_JUMP_IF_FALSE '2855'

2739	LOAD_CONST        -1
2742	LOAD_CONST        None
2745	IMPORT_NAME       'warnings'
2748	STORE_FAST        'warnings'

2751	LOAD_FAST         'warnings'
2754	LOAD_ATTR         'warn'
2757	LOAD_CONST        'group references in lookbehind assertions are not supported'

2760	LOAD_GLOBAL       'RuntimeWarning'
2763	LOAD_CONST        'stacklevel'
2766	LOAD_FAST         'nested'
2769	LOAD_CONST        6
2772	BINARY_ADD        None
2773	CALL_FUNCTION_258 None
2776	POP_TOP           None
2777	JUMP_ABSOLUTE     '2855'
2780	JUMP_ABSOLUTE     '2858'

2783	LOAD_FAST         'source'
2786	LOAD_ATTR         'next'
2789	LOAD_GLOBAL       'FLAGS'
2792	COMPARE_OP        'not in'
2795	POP_JUMP_IF_FALSE '2810'

2798	LOAD_GLOBAL       'error'
2801	LOAD_CONST        'unexpected end of pattern'
2804	RAISE_VARARGS_2   None
2807	JUMP_FORWARD      '2810'
2810_0	COME_FROM         '2807'

2810	SETUP_LOOP        '2858'
2813	LOAD_FAST         'source'
2816	LOAD_ATTR         'next'
2819	LOAD_GLOBAL       'FLAGS'
2822	COMPARE_OP        'in'
2825	POP_JUMP_IF_FALSE '2854'

2828	LOAD_FAST         'state'
2831	LOAD_ATTR         'flags'
2834	LOAD_GLOBAL       'FLAGS'
2837	LOAD_FAST         'sourceget'
2840	CALL_FUNCTION_0   None
2843	BINARY_SUBSCR     None
2844	BINARY_OR         None
2845	LOAD_FAST         'state'
2848	STORE_ATTR        'flags'
2851	JUMP_BACK         '2813'
2854	POP_BLOCK         None
2855_0	COME_FROM         '2810'
2855	JUMP_FORWARD      '2858'
2858_0	COME_FROM         '2855'

2858	LOAD_FAST         'group'
2861	POP_JUMP_IF_FALSE '3033'

2864	LOAD_FAST         'group'
2867	LOAD_CONST        2
2870	COMPARE_OP        '=='
2873	POP_JUMP_IF_FALSE '2885'

2876	LOAD_CONST        None
2879	STORE_FAST        'group'
2882	JUMP_FORWARD      '2900'

2885	LOAD_FAST         'state'
2888	LOAD_ATTR         'opengroup'
2891	LOAD_FAST         'name'
2894	CALL_FUNCTION_1   None
2897	STORE_FAST        'group'
2900_0	COME_FROM         '2882'

2900	LOAD_FAST         'condgroup'
2903	POP_JUMP_IF_FALSE '2934'

2906	LOAD_GLOBAL       '_parse_sub_cond'
2909	LOAD_FAST         'source'
2912	LOAD_FAST         'state'
2915	LOAD_FAST         'condgroup'
2918	LOAD_FAST         'nested'
2921	LOAD_CONST        1
2924	BINARY_ADD        None
2925	CALL_FUNCTION_4   None
2928	STORE_FAST        'p'
2931	JUMP_FORWARD      '2956'

2934	LOAD_GLOBAL       '_parse_sub'
2937	LOAD_FAST         'source'
2940	LOAD_FAST         'state'
2943	LOAD_FAST         'nested'
2946	LOAD_CONST        1
2949	BINARY_ADD        None
2950	CALL_FUNCTION_3   None
2953	STORE_FAST        'p'
2956_0	COME_FROM         '2931'

2956	LOAD_FAST         'sourcematch'
2959	LOAD_CONST        ')'
2962	CALL_FUNCTION_1   None
2965	POP_JUMP_IF_TRUE  '2980'

2968	LOAD_GLOBAL       'error'
2971	LOAD_CONST        'unbalanced parenthesis'
2974	RAISE_VARARGS_2   None
2977	JUMP_FORWARD      '2980'
2980_0	COME_FROM         '2977'

2980	LOAD_FAST         'group'
2983	LOAD_CONST        None
2986	COMPARE_OP        'is not'
2989	POP_JUMP_IF_FALSE '3008'

2992	LOAD_FAST         'state'
2995	LOAD_ATTR         'closegroup'
2998	LOAD_FAST         'group'
3001	CALL_FUNCTION_1   None
3004	POP_TOP           None
3005	JUMP_FORWARD      '3008'
3008_0	COME_FROM         '3005'

3008	LOAD_FAST         'subpatternappend'
3011	LOAD_GLOBAL       'SUBPATTERN'
3014	LOAD_FAST         'group'
3017	LOAD_FAST         'p'
3020	BUILD_TUPLE_2     None
3023	BUILD_TUPLE_2     None
3026	CALL_FUNCTION_1   None
3029	POP_TOP           None
3030	JUMP_ABSOLUTE     '3235'

3033	SETUP_LOOP        '3235'

3036	LOAD_FAST         'sourceget'
3039	CALL_FUNCTION_0   None
3042	STORE_FAST        'char'

3045	LOAD_FAST         'char'
3048	LOAD_CONST        None
3051	COMPARE_OP        'is'
3054	POP_JUMP_IF_FALSE '3069'

3057	LOAD_GLOBAL       'error'
3060	LOAD_CONST        'unexpected end of pattern'
3063	RAISE_VARARGS_2   None
3066	JUMP_FORWARD      '3069'
3069_0	COME_FROM         '3066'

3069	LOAD_FAST         'char'
3072	LOAD_CONST        ')'
3075	COMPARE_OP        '=='
3078	POP_JUMP_IF_FALSE '3085'

3081	BREAK_LOOP        None
3082	JUMP_FORWARD      '3085'
3085_0	COME_FROM         '3082'

3085	LOAD_GLOBAL       'error'
3088	LOAD_CONST        'unknown extension'
3091	RAISE_VARARGS_2   None
3094	JUMP_BACK         '3036'
3097	POP_BLOCK         None
3098_0	COME_FROM         '3033'
3098	JUMP_BACK         '72'

3101	LOAD_FAST         'this'
3104	LOAD_CONST        '^'
3107	COMPARE_OP        '=='
3110	POP_JUMP_IF_FALSE '3132'

3113	LOAD_FAST         'subpatternappend'
3116	LOAD_GLOBAL       'AT'
3119	LOAD_GLOBAL       'AT_BEGINNING'
3122	BUILD_TUPLE_2     None
3125	CALL_FUNCTION_1   None
3128	POP_TOP           None
3129	JUMP_BACK         '72'

3132	LOAD_FAST         'this'
3135	LOAD_CONST        '$'
3138	COMPARE_OP        '=='
3141	POP_JUMP_IF_FALSE '3166'

3144	LOAD_FAST         'subpattern'
3147	LOAD_ATTR         'append'
3150	LOAD_GLOBAL       'AT'
3153	LOAD_GLOBAL       'AT_END'
3156	BUILD_TUPLE_2     None
3159	CALL_FUNCTION_1   None
3162	POP_TOP           None
3163	JUMP_BACK         '72'

3166	LOAD_FAST         'this'
3169	POP_JUMP_IF_FALSE '3226'
3172	LOAD_FAST         'this'
3175	LOAD_CONST        0
3178	BINARY_SUBSCR     None
3179	LOAD_CONST        '\\'
3182	COMPARE_OP        '=='
3185_0	COME_FROM         '3169'
3185	POP_JUMP_IF_FALSE '3226'

3188	LOAD_GLOBAL       '_escape'
3191	LOAD_FAST         'source'
3194	LOAD_FAST         'this'
3197	LOAD_FAST         'state'
3200	LOAD_FAST         'nested'
3203	LOAD_CONST        1
3206	BINARY_ADD        None
3207	CALL_FUNCTION_4   None
3210	STORE_FAST        'code'

3213	LOAD_FAST         'subpatternappend'
3216	LOAD_FAST         'code'
3219	CALL_FUNCTION_1   None
3222	POP_TOP           None
3223	JUMP_BACK         '72'

3226	LOAD_GLOBAL       'error'
3229	LOAD_CONST        'parser error'
3232	RAISE_VARARGS_2   None
3235	JUMP_BACK         '72'
3238	POP_BLOCK         None
3239_0	COME_FROM         '69'

3239	LOAD_FAST         'subpattern'
3242	RETURN_VALUE      None

Syntax error at or near `POP_BLOCK' token at offset 190


def parse(str, flags = 0, pattern = None):
    source = Tokenizer(str)
    if pattern is None:
        pattern = Pattern()
    pattern.flags = flags
    pattern.str = str
    p = _parse_sub(source, pattern, 0)
    if sys.py3kwarning and p.pattern.flags & SRE_FLAG_LOCALE and p.pattern.flags & SRE_FLAG_UNICODE:
        import warnings
        warnings.warnpy3k('LOCALE and UNICODE flags are incompatible', DeprecationWarning, stacklevel=5)
    tail = source.get()
    if tail == ')':
        raise error, 'unbalanced parenthesis'
    elif tail:
        raise error, 'bogus characters at end of regular expression'
    if not flags & SRE_FLAG_VERBOSE and p.pattern.flags & SRE_FLAG_VERBOSE:
        return parse(str, p.pattern.flags)
    else:
        if flags & SRE_FLAG_DEBUG:
            p.dump()
        return p


def parse_template--- This code section failed: ---

0	LOAD_GLOBAL       'Tokenizer'
3	LOAD_FAST         'source'
6	CALL_FUNCTION_1   None
9	STORE_FAST        's'

12	LOAD_FAST         's'
15	LOAD_ATTR         'get'
18	STORE_FAST        'sget'

21	BUILD_LIST_0      None
24	STORE_FAST        'p'

27	LOAD_FAST         'p'
30	LOAD_ATTR         'append'
33	STORE_FAST        'a'

36	LOAD_FAST         'p'
39	LOAD_FAST         'a'
42	LOAD_CONST        '<code_object literal>'
45	MAKE_FUNCTION_2   None
48	STORE_FAST        'literal'

51	LOAD_FAST         'source'
54	LOAD_CONST        0
57	SLICE+2           None
58	STORE_FAST        'sep'

61	LOAD_GLOBAL       'type'
64	LOAD_FAST         'sep'
67	CALL_FUNCTION_1   None
70	LOAD_GLOBAL       'type'
73	LOAD_CONST        ''
76	CALL_FUNCTION_1   None
79	COMPARE_OP        'is'
82	POP_JUMP_IF_FALSE '94'

85	LOAD_GLOBAL       'chr'
88	STORE_FAST        'makechar'
91	JUMP_FORWARD      '100'

94	LOAD_GLOBAL       'unichr'
97	STORE_FAST        'makechar'
100_0	COME_FROM         '91'

100	SETUP_LOOP        '878'

103	LOAD_FAST         'sget'
106	CALL_FUNCTION_0   None
109	STORE_FAST        'this'

112	LOAD_FAST         'this'
115	LOAD_CONST        None
118	COMPARE_OP        'is'
121	POP_JUMP_IF_FALSE '128'

124	BREAK_LOOP        None
125	JUMP_FORWARD      '128'
128_0	COME_FROM         '125'

128	LOAD_FAST         'this'
131	POP_JUMP_IF_FALSE '864'
134	LOAD_FAST         'this'
137	LOAD_CONST        0
140	BINARY_SUBSCR     None
141	LOAD_CONST        '\\'
144	COMPARE_OP        '=='
147_0	COME_FROM         '131'
147	POP_JUMP_IF_FALSE '864'

150	LOAD_FAST         'this'
153	LOAD_CONST        1
156	LOAD_CONST        2
159	SLICE+3           None
160	STORE_FAST        'c'

163	LOAD_FAST         'c'
166	LOAD_CONST        'g'
169	COMPARE_OP        '=='
172	POP_JUMP_IF_FALSE '450'

175	LOAD_CONST        ''
178	STORE_FAST        'name'

181	LOAD_FAST         's'
184	LOAD_ATTR         'match'
187	LOAD_CONST        '<'
190	CALL_FUNCTION_1   None
193	POP_JUMP_IF_FALSE '265'

196	SETUP_LOOP        '265'

199	LOAD_FAST         'sget'
202	CALL_FUNCTION_0   None
205	STORE_FAST        'char'

208	LOAD_FAST         'char'
211	LOAD_CONST        None
214	COMPARE_OP        'is'
217	POP_JUMP_IF_FALSE '232'

220	LOAD_GLOBAL       'error'
223	LOAD_CONST        'unterminated group name'
226	RAISE_VARARGS_2   None
229	JUMP_FORWARD      '232'
232_0	COME_FROM         '229'

232	LOAD_FAST         'char'
235	LOAD_CONST        '>'
238	COMPARE_OP        '=='
241	POP_JUMP_IF_FALSE '248'

244	BREAK_LOOP        None
245	JUMP_FORWARD      '248'
248_0	COME_FROM         '245'

248	LOAD_FAST         'name'
251	LOAD_FAST         'char'
254	BINARY_ADD        None
255	STORE_FAST        'name'
258	JUMP_BACK         '199'
261	POP_BLOCK         None
262_0	COME_FROM         '196'
262	JUMP_FORWARD      '265'
265_0	COME_FROM         '262'

265	LOAD_FAST         'name'
268	POP_JUMP_IF_TRUE  '283'

271	LOAD_GLOBAL       'error'
274	LOAD_CONST        'missing group name'
277	RAISE_VARARGS_2   None
280	JUMP_FORWARD      '283'
283_0	COME_FROM         '280'

283	SETUP_EXCEPT      '326'

286	LOAD_GLOBAL       'int'
289	LOAD_FAST         'name'
292	CALL_FUNCTION_1   None
295	STORE_FAST        'index'

298	LOAD_FAST         'index'
301	LOAD_CONST        0
304	COMPARE_OP        '<'
307	POP_JUMP_IF_FALSE '322'

310	LOAD_GLOBAL       'error'
313	LOAD_CONST        'negative group number'
316	RAISE_VARARGS_2   None
319	JUMP_FORWARD      '322'
322_0	COME_FROM         '319'
322	POP_BLOCK         None
323	JUMP_FORWARD      '431'
326_0	COME_FROM         '283'

326	DUP_TOP           None
327	LOAD_GLOBAL       'ValueError'
330	COMPARE_OP        'exception match'
333	POP_JUMP_IF_FALSE '430'
336	POP_TOP           None
337	POP_TOP           None
338	POP_TOP           None

339	LOAD_GLOBAL       'isname'
342	LOAD_FAST         'name'
345	CALL_FUNCTION_1   None
348	POP_JUMP_IF_TRUE  '363'

351	LOAD_GLOBAL       'error'
354	LOAD_CONST        'bad character in group name'
357	RAISE_VARARGS_2   None
360	JUMP_FORWARD      '363'
363_0	COME_FROM         '360'

363	SETUP_EXCEPT      '383'

366	LOAD_FAST         'pattern'
369	LOAD_ATTR         'groupindex'
372	LOAD_FAST         'name'
375	BINARY_SUBSCR     None
376	STORE_FAST        'index'
379	POP_BLOCK         None
380	JUMP_ABSOLUTE     '431'
383_0	COME_FROM         '363'

383	DUP_TOP           None
384	LOAD_GLOBAL       'KeyError'
387	COMPARE_OP        'exception match'
390	POP_JUMP_IF_FALSE '426'
393	POP_TOP           None
394	POP_TOP           None
395	POP_TOP           None

396	LOAD_CONST        'unknown group name: {0!r}'
399	LOAD_ATTR         'format'
402	LOAD_FAST         'name'
405	CALL_FUNCTION_1   None
408	STORE_FAST        'msg'

411	LOAD_GLOBAL       'IndexError'
414	LOAD_FAST         'msg'
417	CALL_FUNCTION_1   None
420	RAISE_VARARGS_1   None
423	JUMP_ABSOLUTE     '431'
426	END_FINALLY       None
427_0	COME_FROM         '426'
427	JUMP_FORWARD      '431'
430	END_FINALLY       None
431_0	COME_FROM         '323'
431_1	COME_FROM         '430'

431	LOAD_FAST         'a'
434	LOAD_GLOBAL       'MARK'
437	LOAD_FAST         'index'
440	BUILD_TUPLE_2     None
443	CALL_FUNCTION_1   None
446	POP_TOP           None
447	JUMP_ABSOLUTE     '874'

450	LOAD_FAST         'c'
453	LOAD_CONST        '0'
456	COMPARE_OP        '=='
459	POP_JUMP_IF_FALSE '560'

462	LOAD_FAST         's'
465	LOAD_ATTR         'next'
468	LOAD_GLOBAL       'OCTDIGITS'
471	COMPARE_OP        'in'
474	POP_JUMP_IF_FALSE '524'

477	LOAD_FAST         'this'
480	LOAD_FAST         'sget'
483	CALL_FUNCTION_0   None
486	BINARY_ADD        None
487	STORE_FAST        'this'

490	LOAD_FAST         's'
493	LOAD_ATTR         'next'
496	LOAD_GLOBAL       'OCTDIGITS'
499	COMPARE_OP        'in'
502	POP_JUMP_IF_FALSE '524'

505	LOAD_FAST         'this'
508	LOAD_FAST         'sget'
511	CALL_FUNCTION_0   None
514	BINARY_ADD        None
515	STORE_FAST        'this'
518	JUMP_ABSOLUTE     '524'
521	JUMP_FORWARD      '524'
524_0	COME_FROM         '521'

524	LOAD_FAST         'literal'
527	LOAD_FAST         'makechar'
530	LOAD_GLOBAL       'int'
533	LOAD_FAST         'this'
536	LOAD_CONST        1
539	SLICE+1           None
540	LOAD_CONST        8
543	CALL_FUNCTION_2   None
546	LOAD_CONST        255
549	BINARY_AND        None
550	CALL_FUNCTION_1   None
553	CALL_FUNCTION_1   None
556	POP_TOP           None
557	JUMP_ABSOLUTE     '874'

560	LOAD_FAST         'c'
563	LOAD_GLOBAL       'DIGITS'
566	COMPARE_OP        'in'
569	POP_JUMP_IF_FALSE '745'

572	LOAD_GLOBAL       'False'
575	STORE_FAST        'isoctal'

578	LOAD_FAST         's'
581	LOAD_ATTR         'next'
584	LOAD_GLOBAL       'DIGITS'
587	COMPARE_OP        'in'
590	POP_JUMP_IF_FALSE '707'

593	LOAD_FAST         'this'
596	LOAD_FAST         'sget'
599	CALL_FUNCTION_0   None
602	BINARY_ADD        None
603	STORE_FAST        'this'

606	LOAD_FAST         'c'
609	LOAD_GLOBAL       'OCTDIGITS'
612	COMPARE_OP        'in'
615	POP_JUMP_IF_FALSE '707'
618	LOAD_FAST         'this'
621	LOAD_CONST        2
624	BINARY_SUBSCR     None
625	LOAD_GLOBAL       'OCTDIGITS'
628	COMPARE_OP        'in'
631_0	COME_FROM         '615'
631	POP_JUMP_IF_FALSE '707'

634	LOAD_FAST         's'
637	LOAD_ATTR         'next'
640	LOAD_GLOBAL       'OCTDIGITS'
643	COMPARE_OP        'in'
646_0	COME_FROM         '631'
646	POP_JUMP_IF_FALSE '707'

649	LOAD_FAST         'this'
652	LOAD_FAST         'sget'
655	CALL_FUNCTION_0   None
658	BINARY_ADD        None
659	STORE_FAST        'this'

662	LOAD_GLOBAL       'True'
665	STORE_FAST        'isoctal'

668	LOAD_FAST         'literal'
671	LOAD_FAST         'makechar'
674	LOAD_GLOBAL       'int'
677	LOAD_FAST         'this'
680	LOAD_CONST        1
683	SLICE+1           None
684	LOAD_CONST        8
687	CALL_FUNCTION_2   None
690	LOAD_CONST        255
693	BINARY_AND        None
694	CALL_FUNCTION_1   None
697	CALL_FUNCTION_1   None
700	POP_TOP           None
701	JUMP_ABSOLUTE     '707'
704	JUMP_FORWARD      '707'
707_0	COME_FROM         '704'

707	LOAD_FAST         'isoctal'
710	POP_JUMP_IF_TRUE  '861'

713	LOAD_FAST         'a'
716	LOAD_GLOBAL       'MARK'
719	LOAD_GLOBAL       'int'
722	LOAD_FAST         'this'
725	LOAD_CONST        1
728	SLICE+1           None
729	CALL_FUNCTION_1   None
732	BUILD_TUPLE_2     None
735	CALL_FUNCTION_1   None
738	POP_TOP           None
739	JUMP_ABSOLUTE     '861'
742	JUMP_ABSOLUTE     '874'

745	SETUP_EXCEPT      '772'

748	LOAD_FAST         'makechar'
751	LOAD_GLOBAL       'ESCAPES'
754	LOAD_FAST         'this'
757	BINARY_SUBSCR     None
758	LOAD_CONST        1
761	BINARY_SUBSCR     None
762	CALL_FUNCTION_1   None
765	STORE_FAST        'this'
768	POP_BLOCK         None
769	JUMP_FORWARD      '851'
772_0	COME_FROM         '745'

772	DUP_TOP           None
773	LOAD_GLOBAL       'KeyError'
776	COMPARE_OP        'exception match'
779	POP_JUMP_IF_FALSE '850'
782	POP_TOP           None
783	POP_TOP           None
784	POP_TOP           None

785	LOAD_GLOBAL       'sys'
788	LOAD_ATTR         'py3kwarning'
791	POP_JUMP_IF_FALSE '851'
794	LOAD_FAST         'c'
797	LOAD_GLOBAL       'ASCIILETTERS'
800	COMPARE_OP        'in'
803_0	COME_FROM         '791'
803	POP_JUMP_IF_FALSE '851'

806	LOAD_CONST        -1
809	LOAD_CONST        None
812	IMPORT_NAME       'warnings'
815	STORE_FAST        'warnings'

818	LOAD_FAST         'warnings'
821	LOAD_ATTR         'warnpy3k'
824	LOAD_CONST        'bad escape %s'
827	LOAD_FAST         'this'
830	BINARY_MODULO     None

831	LOAD_GLOBAL       'DeprecationWarning'
834	LOAD_CONST        'stacklevel'
837	LOAD_CONST        4
840	CALL_FUNCTION_258 None
843	POP_TOP           None
844	JUMP_ABSOLUTE     '851'
847	JUMP_FORWARD      '851'
850	END_FINALLY       None
851_0	COME_FROM         '769'
851_1	COME_FROM         '850'

851	LOAD_FAST         'literal'
854	LOAD_FAST         'this'
857	CALL_FUNCTION_1   None
860	POP_TOP           None
861	JUMP_BACK         '103'

864	LOAD_FAST         'literal'
867	LOAD_FAST         'this'
870	CALL_FUNCTION_1   None
873	POP_TOP           None
874	JUMP_BACK         '103'
877	POP_BLOCK         None
878_0	COME_FROM         '100'

878	LOAD_CONST        0
881	STORE_FAST        'i'

884	BUILD_LIST_0      None
887	STORE_FAST        'groups'

890	LOAD_FAST         'groups'
893	LOAD_ATTR         'append'
896	STORE_FAST        'groupsappend'

899	LOAD_CONST        None
902	BUILD_LIST_1      None
905	LOAD_GLOBAL       'len'
908	LOAD_FAST         'p'
911	CALL_FUNCTION_1   None
914	BINARY_MULTIPLY   None
915	STORE_FAST        'literals'

918	SETUP_LOOP        '992'
921	LOAD_FAST         'p'
924	GET_ITER          None
925	FOR_ITER          '991'
928	UNPACK_SEQUENCE_2 None
931	STORE_FAST        'c'
934	STORE_FAST        's'

937	LOAD_FAST         'c'
940	LOAD_GLOBAL       'MARK'
943	COMPARE_OP        'is'
946	POP_JUMP_IF_FALSE '968'

949	LOAD_FAST         'groupsappend'
952	LOAD_FAST         'i'
955	LOAD_FAST         's'
958	BUILD_TUPLE_2     None
961	CALL_FUNCTION_1   None
964	POP_TOP           None
965	JUMP_FORWARD      '978'

968	LOAD_FAST         's'
971	LOAD_FAST         'literals'
974	LOAD_FAST         'i'
977	STORE_SUBSCR      None
978_0	COME_FROM         '965'

978	LOAD_FAST         'i'
981	LOAD_CONST        1
984	BINARY_ADD        None
985	STORE_FAST        'i'
988	JUMP_BACK         '925'
991	POP_BLOCK         None
992_0	COME_FROM         '918'

992	LOAD_FAST         'groups'
995	LOAD_FAST         'literals'
998	BUILD_TUPLE_2     None
1001	RETURN_VALUE      None

Syntax error at or near `POP_BLOCK' token at offset 261


def expand_template(template, match):
    g = match.group
    sep = match.string[:0]
    groups, literals = template
    literals = literals[:]
    try:
        for index, group in groups:
            literals[index] = s = g(group)
            if s is None:
                raise error, 'unmatched group'

    except IndexError:
        raise error, 'invalid group reference'

    return sep.join(literals)