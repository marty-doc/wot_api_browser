# Embedded file name: scripts/common/Lib/_MozillaCookieJar.py
import re, time
from cookielib import _warn_unhandled_exception, FileCookieJar, LoadError, Cookie, MISSING_FILENAME_TEXT

class MozillaCookieJar(FileCookieJar):
    magic_re = '#( Netscape)? HTTP Cookie File'
    header = '# Netscape HTTP Cookie File\n# http://curl.haxx.se/rfc/cookie_spec.html\n# This is a generated file!  Do not edit.\n\n'

    def _really_load--- This code section failed: ---

0	LOAD_GLOBAL       'time'
3	LOAD_ATTR         'time'
6	CALL_FUNCTION_0   None
9	STORE_FAST        'now'

12	LOAD_FAST         'f'
15	LOAD_ATTR         'readline'
18	CALL_FUNCTION_0   None
21	STORE_FAST        'magic'

24	LOAD_GLOBAL       're'
27	LOAD_ATTR         'search'
30	LOAD_FAST         'self'
33	LOAD_ATTR         'magic_re'
36	LOAD_FAST         'magic'
39	CALL_FUNCTION_2   None
42	POP_JUMP_IF_TRUE  '74'

45	LOAD_FAST         'f'
48	LOAD_ATTR         'close'
51	CALL_FUNCTION_0   None
54	POP_TOP           None

55	LOAD_GLOBAL       'LoadError'

58	LOAD_CONST        '%r does not look like a Netscape format cookies file'

61	LOAD_FAST         'filename'
64	BINARY_MODULO     None
65	CALL_FUNCTION_1   None
68	RAISE_VARARGS_1   None
71	JUMP_FORWARD      '74'
74_0	COME_FROM         '71'

74	SETUP_EXCEPT      '444'

77	SETUP_LOOP        '440'

80	LOAD_FAST         'f'
83	LOAD_ATTR         'readline'
86	CALL_FUNCTION_0   None
89	STORE_FAST        'line'

92	LOAD_FAST         'line'
95	LOAD_CONST        ''
98	COMPARE_OP        '=='
101	POP_JUMP_IF_FALSE '108'
104	BREAK_LOOP        None
105	JUMP_FORWARD      '108'
108_0	COME_FROM         '105'

108	LOAD_FAST         'line'
111	LOAD_ATTR         'endswith'
114	LOAD_CONST        '\n'
117	CALL_FUNCTION_1   None
120	POP_JUMP_IF_FALSE '136'
123	LOAD_FAST         'line'
126	LOAD_CONST        -1
129	SLICE+2           None
130	STORE_FAST        'line'
133	JUMP_FORWARD      '136'
136_0	COME_FROM         '133'

136	LOAD_FAST         'line'
139	LOAD_ATTR         'strip'
142	CALL_FUNCTION_0   None
145	LOAD_ATTR         'startswith'
148	LOAD_CONST        ('#', '$')
151	CALL_FUNCTION_1   None
154	POP_JUMP_IF_TRUE  '80'

157	LOAD_FAST         'line'
160	LOAD_ATTR         'strip'
163	CALL_FUNCTION_0   None
166	LOAD_CONST        ''
169	COMPARE_OP        '=='
172_0	COME_FROM         '154'
172	POP_JUMP_IF_FALSE '181'

175	CONTINUE          '80'
178	JUMP_FORWARD      '181'
181_0	COME_FROM         '178'

181	LOAD_FAST         'line'
184	LOAD_ATTR         'split'
187	LOAD_CONST        '\t'
190	CALL_FUNCTION_1   None
193	UNPACK_SEQUENCE_7 None
196	STORE_FAST        'domain'
199	STORE_FAST        'domain_specified'
202	STORE_FAST        'path'
205	STORE_FAST        'secure'
208	STORE_FAST        'expires'
211	STORE_FAST        'name'
214	STORE_FAST        'value'

217	LOAD_FAST         'secure'
220	LOAD_CONST        'TRUE'
223	COMPARE_OP        '=='
226	STORE_FAST        'secure'

229	LOAD_FAST         'domain_specified'
232	LOAD_CONST        'TRUE'
235	COMPARE_OP        '=='
238	STORE_FAST        'domain_specified'

241	LOAD_FAST         'name'
244	LOAD_CONST        ''
247	COMPARE_OP        '=='
250	POP_JUMP_IF_FALSE '268'

253	LOAD_FAST         'value'
256	STORE_FAST        'name'

259	LOAD_CONST        None
262	STORE_FAST        'value'
265	JUMP_FORWARD      '268'
268_0	COME_FROM         '265'

268	LOAD_FAST         'domain'
271	LOAD_ATTR         'startswith'
274	LOAD_CONST        '.'
277	CALL_FUNCTION_1   None
280	STORE_FAST        'initial_dot'

283	LOAD_GLOBAL       'False'
286	STORE_FAST        'discard'

289	LOAD_FAST         'expires'
292	LOAD_CONST        ''
295	COMPARE_OP        '=='
298	POP_JUMP_IF_FALSE '316'

301	LOAD_CONST        None
304	STORE_FAST        'expires'

307	LOAD_GLOBAL       'True'
310	STORE_FAST        'discard'
313	JUMP_FORWARD      '316'
316_0	COME_FROM         '313'

316	LOAD_GLOBAL       'Cookie'
319	LOAD_CONST        0
322	LOAD_FAST         'name'
325	LOAD_FAST         'value'

328	LOAD_CONST        None
331	LOAD_GLOBAL       'False'

334	LOAD_FAST         'domain'
337	LOAD_FAST         'domain_specified'
340	LOAD_FAST         'initial_dot'

343	LOAD_FAST         'path'
346	LOAD_GLOBAL       'False'

349	LOAD_FAST         'secure'

352	LOAD_FAST         'expires'

355	LOAD_FAST         'discard'

358	LOAD_CONST        None

361	LOAD_CONST        None

364	BUILD_MAP         None
367	CALL_FUNCTION_16  None
370	STORE_FAST        'c'

373	LOAD_FAST         'ignore_discard'
376	UNARY_NOT         None
377	POP_JUMP_IF_FALSE '395'
380	LOAD_FAST         'c'
383	LOAD_ATTR         'discard'
386_0	COME_FROM         '377'
386	POP_JUMP_IF_FALSE '395'

389	CONTINUE          '80'
392	JUMP_FORWARD      '395'
395_0	COME_FROM         '392'

395	LOAD_FAST         'ignore_expires'
398	UNARY_NOT         None
399	POP_JUMP_IF_FALSE '423'
402	LOAD_FAST         'c'
405	LOAD_ATTR         'is_expired'
408	LOAD_FAST         'now'
411	CALL_FUNCTION_1   None
414_0	COME_FROM         '399'
414	POP_JUMP_IF_FALSE '423'

417	CONTINUE          '80'
420	JUMP_FORWARD      '423'
423_0	COME_FROM         '420'

423	LOAD_FAST         'self'
426	LOAD_ATTR         'set_cookie'
429	LOAD_FAST         'c'
432	CALL_FUNCTION_1   None
435	POP_TOP           None
436	JUMP_BACK         '80'
439	POP_BLOCK         None
440_0	COME_FROM         '77'
440	POP_BLOCK         None
441	JUMP_FORWARD      '509'
444_0	COME_FROM         '74'

444	DUP_TOP           None
445	LOAD_GLOBAL       'IOError'
448	COMPARE_OP        'exception match'
451	POP_JUMP_IF_FALSE '463'
454	POP_TOP           None
455	POP_TOP           None
456	POP_TOP           None

457	RAISE_VARARGS_0   None
460	JUMP_FORWARD      '509'

463	DUP_TOP           None
464	LOAD_GLOBAL       'Exception'
467	COMPARE_OP        'exception match'
470	POP_JUMP_IF_FALSE '508'
473	POP_TOP           None
474	POP_TOP           None
475	POP_TOP           None

476	LOAD_GLOBAL       '_warn_unhandled_exception'
479	CALL_FUNCTION_0   None
482	POP_TOP           None

483	LOAD_GLOBAL       'LoadError'
486	LOAD_CONST        'invalid Netscape format cookies file %r: %r'

489	LOAD_FAST         'filename'
492	LOAD_FAST         'line'
495	BUILD_TUPLE_2     None
498	BINARY_MODULO     None
499	CALL_FUNCTION_1   None
502	RAISE_VARARGS_1   None
505	JUMP_FORWARD      '509'
508	END_FINALLY       None
509_0	COME_FROM         '441'
509_1	COME_FROM         '508'
509	LOAD_CONST        None
512	RETURN_VALUE      None

Syntax error at or near `POP_BLOCK' token at offset 439

    def save(self, filename = None, ignore_discard = False, ignore_expires = False):
        if filename is None:
            if self.filename is not None:
                filename = self.filename
            else:
                raise ValueError(MISSING_FILENAME_TEXT)
        f = open(filename, 'w')
        try:
            f.write(self.header)
            now = time.time()
            for cookie in self:
                if not ignore_discard and cookie.discard:
                    continue
                if not ignore_expires and cookie.is_expired(now):
                    continue
                if cookie.secure:
                    secure = 'TRUE'
                else:
                    secure = 'FALSE'
                if cookie.domain.startswith('.'):
                    initial_dot = 'TRUE'
                else:
                    initial_dot = 'FALSE'
                if cookie.expires is not None:
                    expires = str(cookie.expires)
                else:
                    expires = ''
                if cookie.value is None:
                    name = ''
                    value = cookie.name
                else:
                    name = cookie.name
                    value = cookie.value
                f.write('\t'.join([cookie.domain,
                 initial_dot,
                 cookie.path,
                 secure,
                 expires,
                 name,
                 value]) + '\n')

        finally:
            f.close()

        return