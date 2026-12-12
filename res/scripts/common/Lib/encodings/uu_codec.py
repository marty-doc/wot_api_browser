# Embedded file name: scripts/common/Lib/encodings/uu_codec.py
import codecs, binascii

def uu_encode(input, errors = 'strict', filename = '<data>', mode = 438):
    from cStringIO import StringIO
    from binascii import b2a_uu
    infile = StringIO(str(input))
    outfile = StringIO()
    read = infile.read
    write = outfile.write
    filename = filename.replace('\n', '\\n')
    filename = filename.replace('\r', '\\r')
    write('begin %o %s\n' % (mode & 511, filename))
    chunk = read(45)
    while chunk:
        write(b2a_uu(chunk))
        chunk = read(45)

    write(' \nend\n')
    return (outfile.getvalue(), len(input))


def uu_decode--- This code section failed: ---

0	LOAD_CONST        -1
3	LOAD_CONST        ('StringIO',)
6	IMPORT_NAME       'cStringIO'
9	IMPORT_FROM       'StringIO'
12	STORE_FAST        'StringIO'
15	POP_TOP           None

16	LOAD_CONST        -1
19	LOAD_CONST        ('a2b_uu',)
22	IMPORT_NAME       'binascii'
25	IMPORT_FROM       'a2b_uu'
28	STORE_FAST        'a2b_uu'
31	POP_TOP           None

32	LOAD_FAST         'StringIO'
35	LOAD_GLOBAL       'str'
38	LOAD_FAST         'input'
41	CALL_FUNCTION_1   None
44	CALL_FUNCTION_1   None
47	STORE_FAST        'infile'

50	LOAD_FAST         'StringIO'
53	CALL_FUNCTION_0   None
56	STORE_FAST        'outfile'

59	LOAD_FAST         'infile'
62	LOAD_ATTR         'readline'
65	STORE_FAST        'readline'

68	LOAD_FAST         'outfile'
71	LOAD_ATTR         'write'
74	STORE_FAST        'write'

77	SETUP_LOOP        '131'

80	LOAD_FAST         'readline'
83	CALL_FUNCTION_0   None
86	STORE_FAST        's'

89	LOAD_FAST         's'
92	POP_JUMP_IF_TRUE  '107'

95	LOAD_GLOBAL       'ValueError'
98	LOAD_CONST        'Missing "begin" line in input data'
101	RAISE_VARARGS_2   None
104	JUMP_FORWARD      '107'
107_0	COME_FROM         '104'

107	LOAD_FAST         's'
110	LOAD_CONST        5
113	SLICE+2           None
114	LOAD_CONST        'begin'
117	COMPARE_OP        '=='
120	POP_JUMP_IF_FALSE '80'

123	BREAK_LOOP        None
124	JUMP_BACK         '80'
127	JUMP_BACK         '80'
130	POP_BLOCK         None
131_0	COME_FROM         '77'

131	SETUP_LOOP        '273'

134	LOAD_FAST         'readline'
137	CALL_FUNCTION_0   None
140	STORE_FAST        's'

143	LOAD_FAST         's'
146	UNARY_NOT         None
147	POP_JUMP_IF_TRUE  '162'

150	LOAD_FAST         's'
153	LOAD_CONST        'end\n'
156	COMPARE_OP        '=='
159_0	COME_FROM         '147'
159	POP_JUMP_IF_FALSE '166'

162	BREAK_LOOP        None
163	JUMP_FORWARD      '166'
166_0	COME_FROM         '163'

166	SETUP_EXCEPT      '185'

169	LOAD_FAST         'a2b_uu'
172	LOAD_FAST         's'
175	CALL_FUNCTION_1   None
178	STORE_FAST        'data'
181	POP_BLOCK         None
182	JUMP_FORWARD      '259'
185_0	COME_FROM         '166'

185	DUP_TOP           None
186	LOAD_GLOBAL       'binascii'
189	LOAD_ATTR         'Error'
192	COMPARE_OP        'exception match'
195	POP_JUMP_IF_FALSE '258'
198	POP_TOP           None
199	STORE_FAST        'v'
202	POP_TOP           None

203	LOAD_GLOBAL       'ord'
206	LOAD_FAST         's'
209	LOAD_CONST        0
212	BINARY_SUBSCR     None
213	CALL_FUNCTION_1   None
216	LOAD_CONST        32
219	BINARY_SUBTRACT   None
220	LOAD_CONST        63
223	BINARY_AND        None
224	LOAD_CONST        4
227	BINARY_MULTIPLY   None
228	LOAD_CONST        5
231	BINARY_ADD        None
232	LOAD_CONST        3
235	BINARY_FLOOR_DIVIDE None
236	STORE_FAST        'nbytes'

239	LOAD_FAST         'a2b_uu'
242	LOAD_FAST         's'
245	LOAD_FAST         'nbytes'
248	SLICE+2           None
249	CALL_FUNCTION_1   None
252	STORE_FAST        'data'
255	JUMP_FORWARD      '259'
258	END_FINALLY       None
259_0	COME_FROM         '182'
259_1	COME_FROM         '258'

259	LOAD_FAST         'write'
262	LOAD_FAST         'data'
265	CALL_FUNCTION_1   None
268	POP_TOP           None
269	JUMP_BACK         '134'
272	POP_BLOCK         None
273_0	COME_FROM         '131'

273	LOAD_FAST         's'
276	POP_JUMP_IF_TRUE  '291'

279	LOAD_GLOBAL       'ValueError'
282	LOAD_CONST        'Truncated input data'
285	RAISE_VARARGS_2   None
288	JUMP_FORWARD      '291'
291_0	COME_FROM         '288'

291	LOAD_FAST         'outfile'
294	LOAD_ATTR         'getvalue'
297	CALL_FUNCTION_0   None
300	LOAD_GLOBAL       'len'
303	LOAD_FAST         'input'
306	CALL_FUNCTION_1   None
309	BUILD_TUPLE_2     None
312	RETURN_VALUE      None
-1	RETURN_LAST       None

Syntax error at or near `POP_BLOCK' token at offset 130


class Codec(codecs.Codec):

    def encode(self, input, errors = 'strict'):
        return uu_encode(input, errors)

    def decode(self, input, errors = 'strict'):
        return uu_decode(input, errors)


class IncrementalEncoder(codecs.IncrementalEncoder):

    def encode(self, input, final = False):
        return uu_encode(input, self.errors)[0]


class IncrementalDecoder(codecs.IncrementalDecoder):

    def decode(self, input, final = False):
        return uu_decode(input, self.errors)[0]


class StreamWriter(Codec, codecs.StreamWriter):
    pass


class StreamReader(Codec, codecs.StreamReader):
    pass


def getregentry():
    return codecs.CodecInfo(name='uu', encode=uu_encode, decode=uu_decode, incrementalencoder=IncrementalEncoder, incrementaldecoder=IncrementalDecoder, streamreader=StreamReader, streamwriter=StreamWriter, _is_text_encoding=False)