# Embedded file name: scripts/common/Lib/Crypto/PublicKey/_DSA.py
__revision__ = '$Id$'
from Crypto.PublicKey.pubkey import *
from Crypto.Util import number
from Crypto.Util.number import bytes_to_long, long_to_bytes
from Crypto.Hash import SHA1
from Crypto.Util.py3compat import *

class error(Exception):
    pass


def generateQ(randfunc):
    S = randfunc(20)
    hash1 = SHA1.new(S).digest()
    hash2 = SHA1.new(long_to_bytes(bytes_to_long(S) + 1)).digest()
    q = bignum(0)
    for i in range(0, 20):
        c = bord(hash1[i]) ^ bord(hash2[i])
        if i == 0:
            c = c | 128
        if i == 19:
            c = c | 1
        q = q * 256 + c

    while not isPrime(q):
        q = q + 2

    if pow(2, 159L) < q < pow(2, 160L):
        return (S, q)
    raise RuntimeError('Bad q value generated')


def generate_py--- This code section failed: ---

0	LOAD_FAST         'bits'
3	LOAD_CONST        160
6	COMPARE_OP        '<'
9	POP_JUMP_IF_FALSE '27'

12	LOAD_GLOBAL       'ValueError'
15	LOAD_CONST        'Key length < 160 bits'
18	CALL_FUNCTION_1   None
21	RAISE_VARARGS_1   None
24	JUMP_FORWARD      '27'
27_0	COME_FROM         '24'

27	LOAD_GLOBAL       'DSAobj'
30	CALL_FUNCTION_0   None
33	STORE_FAST        'obj'

36	LOAD_FAST         'progress_func'
39	POP_JUMP_IF_FALSE '55'

42	LOAD_FAST         'progress_func'
45	LOAD_CONST        'p,q\n'
48	CALL_FUNCTION_1   None
51	POP_TOP           None
52	JUMP_FORWARD      '55'
55_0	COME_FROM         '52'

55	SETUP_LOOP        '477'

58	LOAD_GLOBAL       'generateQ'
61	LOAD_FAST         'randfunc'
64	CALL_FUNCTION_1   None
67	UNPACK_SEQUENCE_2 None
70	STORE_FAST        'S'
73	LOAD_FAST         'obj'
76	STORE_ATTR        'q'

79	LOAD_GLOBAL       'divmod'
82	LOAD_FAST         'bits'
85	LOAD_CONST        1
88	BINARY_SUBTRACT   None
89	LOAD_CONST        160
92	CALL_FUNCTION_2   None
95	LOAD_CONST        0
98	BINARY_SUBSCR     None
99	STORE_FAST        'n'

102	LOAD_CONST        0
105	LOAD_CONST        2
108	BUILD_MAP         None
111	ROT_THREE         None
112	ROT_TWO           None
113	STORE_FAST        'C'
116	STORE_FAST        'N'
119	STORE_FAST        'V'

122	LOAD_FAST         'obj'
125	LOAD_ATTR         'q'
128	LOAD_CONST        5
131	BINARY_RSHIFT     None
132	LOAD_CONST        15
135	BINARY_AND        None
136	STORE_FAST        'b'

139	LOAD_GLOBAL       'pow'
142	LOAD_GLOBAL       'bignum'
145	LOAD_CONST        2
148	CALL_FUNCTION_1   None
151	LOAD_FAST         'b'
154	CALL_FUNCTION_2   None
157	STORE_FAST        'powb'

160	LOAD_GLOBAL       'pow'
163	LOAD_GLOBAL       'bignum'
166	LOAD_CONST        2
169	CALL_FUNCTION_1   None
172	LOAD_FAST         'bits'
175	LOAD_CONST        1
178	BINARY_SUBTRACT   None
179	CALL_FUNCTION_2   None
182	STORE_FAST        'powL1'

185	SETUP_LOOP        '438'
188	LOAD_FAST         'C'
191	LOAD_CONST        4096
194	COMPARE_OP        '<'
197	POP_JUMP_IF_FALSE '437'

200	SETUP_LOOP        '281'
203	LOAD_GLOBAL       'range'
206	LOAD_CONST        0
209	LOAD_FAST         'n'
212	LOAD_CONST        1
215	BINARY_ADD        None
216	CALL_FUNCTION_2   None
219	GET_ITER          None
220	FOR_ITER          '280'
223	STORE_FAST        'k'

226	LOAD_GLOBAL       'bytes_to_long'
229	LOAD_GLOBAL       'SHA1'
232	LOAD_ATTR         'new'
235	LOAD_FAST         'S'
238	LOAD_GLOBAL       'bstr'
241	LOAD_FAST         'N'
244	CALL_FUNCTION_1   None
247	BINARY_ADD        None
248	LOAD_GLOBAL       'bstr'
251	LOAD_FAST         'k'
254	CALL_FUNCTION_1   None
257	BINARY_ADD        None
258	CALL_FUNCTION_1   None
261	LOAD_ATTR         'digest'
264	CALL_FUNCTION_0   None
267	CALL_FUNCTION_1   None
270	LOAD_FAST         'V'
273	LOAD_FAST         'k'
276	STORE_SUBSCR      None
277	JUMP_BACK         '220'
280	POP_BLOCK         None
281_0	COME_FROM         '200'

281	LOAD_FAST         'V'
284	LOAD_FAST         'n'
287	BINARY_SUBSCR     None
288	LOAD_FAST         'powb'
291	BINARY_MODULO     None
292	STORE_FAST        'W'

295	SETUP_LOOP        '346'
298	LOAD_GLOBAL       'range'
301	LOAD_FAST         'n'
304	LOAD_CONST        1
307	BINARY_SUBTRACT   None
308	LOAD_CONST        -1
311	LOAD_CONST        -1
314	CALL_FUNCTION_3   None
317	GET_ITER          None
318	FOR_ITER          '345'
321	STORE_FAST        'k'

324	LOAD_FAST         'W'
327	LOAD_CONST        160L
330	BINARY_LSHIFT     None
331	LOAD_FAST         'V'
334	LOAD_FAST         'k'
337	BINARY_SUBSCR     None
338	BINARY_ADD        None
339	STORE_FAST        'W'
342	JUMP_BACK         '318'
345	POP_BLOCK         None
346_0	COME_FROM         '295'

346	LOAD_FAST         'W'
349	LOAD_FAST         'powL1'
352	BINARY_ADD        None
353	STORE_FAST        'X'

356	LOAD_FAST         'X'
359	LOAD_FAST         'X'
362	LOAD_CONST        2
365	LOAD_FAST         'obj'
368	LOAD_ATTR         'q'
371	BINARY_MULTIPLY   None
372	BINARY_MODULO     None
373	LOAD_CONST        1
376	BINARY_SUBTRACT   None
377	BINARY_SUBTRACT   None
378	STORE_FAST        'p'

381	LOAD_FAST         'powL1'
384	LOAD_FAST         'p'
387	COMPARE_OP        '<='
390	POP_JUMP_IF_FALSE '409'
393	LOAD_GLOBAL       'isPrime'
396	LOAD_FAST         'p'
399	CALL_FUNCTION_1   None
402_0	COME_FROM         '390'
402	POP_JUMP_IF_FALSE '409'

405	BREAK_LOOP        None
406	JUMP_FORWARD      '409'
409_0	COME_FROM         '406'

409	LOAD_FAST         'C'
412	LOAD_CONST        1
415	BINARY_ADD        None
416	LOAD_FAST         'N'
419	LOAD_FAST         'n'
422	BINARY_ADD        None
423	LOAD_CONST        1
426	BINARY_ADD        None
427	ROT_TWO           None
428	STORE_FAST        'C'
431	STORE_FAST        'N'
434	JUMP_BACK         '188'
437	POP_BLOCK         None
438_0	COME_FROM         '185'

438	LOAD_FAST         'C'
441	LOAD_CONST        4096
444	COMPARE_OP        '<'
447	POP_JUMP_IF_FALSE '454'

450	BREAK_LOOP        None
451	JUMP_FORWARD      '454'
454_0	COME_FROM         '451'

454	LOAD_FAST         'progress_func'
457	POP_JUMP_IF_FALSE '58'

460	LOAD_FAST         'progress_func'
463	LOAD_CONST        '4096 multiples failed\n'
466	CALL_FUNCTION_1   None
469	POP_TOP           None
470	JUMP_BACK         '58'
473	JUMP_BACK         '58'
476	POP_BLOCK         None
477_0	COME_FROM         '55'

477	LOAD_FAST         'p'
480	LOAD_FAST         'obj'
483	STORE_ATTR        'p'

486	LOAD_GLOBAL       'divmod'
489	LOAD_FAST         'p'
492	LOAD_CONST        1
495	BINARY_SUBTRACT   None
496	LOAD_FAST         'obj'
499	LOAD_ATTR         'q'
502	CALL_FUNCTION_2   None
505	LOAD_CONST        0
508	BINARY_SUBSCR     None
509	STORE_FAST        'power'

512	LOAD_FAST         'progress_func'
515	POP_JUMP_IF_FALSE '531'

518	LOAD_FAST         'progress_func'
521	LOAD_CONST        'h,g\n'
524	CALL_FUNCTION_1   None
527	POP_TOP           None
528	JUMP_FORWARD      '531'
531_0	COME_FROM         '528'

531	SETUP_LOOP        '630'

534	LOAD_GLOBAL       'bytes_to_long'
537	LOAD_FAST         'randfunc'
540	LOAD_FAST         'bits'
543	CALL_FUNCTION_1   None
546	CALL_FUNCTION_1   None
549	LOAD_FAST         'p'
552	LOAD_CONST        1
555	BINARY_SUBTRACT   None
556	BINARY_MODULO     None
557	STORE_FAST        'h'

560	LOAD_GLOBAL       'pow'
563	LOAD_FAST         'h'
566	LOAD_FAST         'power'
569	LOAD_FAST         'p'
572	CALL_FUNCTION_3   None
575	STORE_FAST        'g'

578	LOAD_CONST        1
581	LOAD_FAST         'h'
584	DUP_TOP           None
585	ROT_THREE         None
586	COMPARE_OP        '<'
589	JUMP_IF_FALSE_OR_POP '605'
592	LOAD_FAST         'p'
595	LOAD_CONST        1
598	BINARY_SUBTRACT   None
599	COMPARE_OP        '<'
602	JUMP_FORWARD      '607'
605_0	COME_FROM         '589'
605	ROT_TWO           None
606	POP_TOP           None
607_0	COME_FROM         '602'
607	POP_JUMP_IF_FALSE '534'
610	LOAD_FAST         'g'
613	LOAD_CONST        1
616	COMPARE_OP        '>'
619_0	COME_FROM         '607'
619	POP_JUMP_IF_FALSE '534'

622	BREAK_LOOP        None
623	JUMP_BACK         '534'
626	JUMP_BACK         '534'
629	POP_BLOCK         None
630_0	COME_FROM         '531'

630	LOAD_FAST         'g'
633	LOAD_FAST         'obj'
636	STORE_ATTR        'g'

639	LOAD_FAST         'progress_func'
642	POP_JUMP_IF_FALSE '658'

645	LOAD_FAST         'progress_func'
648	LOAD_CONST        'x,y\n'
651	CALL_FUNCTION_1   None
654	POP_TOP           None
655	JUMP_FORWARD      '658'
658_0	COME_FROM         '655'

658	SETUP_LOOP        '718'

661	LOAD_GLOBAL       'bytes_to_long'
664	LOAD_FAST         'randfunc'
667	LOAD_CONST        20
670	CALL_FUNCTION_1   None
673	CALL_FUNCTION_1   None
676	STORE_FAST        'x'

679	LOAD_CONST        0
682	LOAD_FAST         'x'
685	DUP_TOP           None
686	ROT_THREE         None
687	COMPARE_OP        '<'
690	JUMP_IF_FALSE_OR_POP '705'
693	LOAD_FAST         'obj'
696	LOAD_ATTR         'q'
699	COMPARE_OP        '<'
702	JUMP_FORWARD      '707'
705_0	COME_FROM         '690'
705	ROT_TWO           None
706	POP_TOP           None
707_0	COME_FROM         '702'
707	POP_JUMP_IF_FALSE '661'

710	BREAK_LOOP        None
711	JUMP_BACK         '661'
714	JUMP_BACK         '661'
717	POP_BLOCK         None
718_0	COME_FROM         '658'

718	LOAD_FAST         'x'
721	LOAD_GLOBAL       'pow'
724	LOAD_FAST         'g'
727	LOAD_FAST         'x'
730	LOAD_FAST         'p'
733	CALL_FUNCTION_3   None
736	ROT_TWO           None
737	LOAD_FAST         'obj'
740	STORE_ATTR        'x'
743	LOAD_FAST         'obj'
746	STORE_ATTR        'y'

749	LOAD_FAST         'obj'
752	RETURN_VALUE      None
-1	RETURN_LAST       None

Syntax error at or near `POP_BLOCK' token at offset 476


class DSAobj:
    pass