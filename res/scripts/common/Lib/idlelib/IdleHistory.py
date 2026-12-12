# Embedded file name: scripts/common/Lib/idlelib/IdleHistory.py
from idlelib.configHandler import idleConf

class History:

    def __init__(self, text):
        self.text = text
        self.history = []
        self.prefix = None
        self.pointer = None
        self.cyclic = idleConf.GetOption('main', 'History', 'cyclic', 1, 'bool')
        text.bind('<<history-previous>>', self.history_prev)
        text.bind('<<history-next>>', self.history_next)
        return

    def history_next(self, event):
        self.fetch(reverse=False)
        return 'break'

    def history_prev(self, event):
        self.fetch(reverse=True)
        return 'break'

    def fetch--- This code section failed: ---

0	LOAD_GLOBAL       'len'
3	LOAD_FAST         'self'
6	LOAD_ATTR         'history'
9	CALL_FUNCTION_1   None
12	STORE_FAST        'nhist'

15	LOAD_FAST         'self'
18	LOAD_ATTR         'pointer'
21	STORE_FAST        'pointer'

24	LOAD_FAST         'self'
27	LOAD_ATTR         'prefix'
30	STORE_FAST        'prefix'

33	LOAD_FAST         'pointer'
36	LOAD_CONST        None
39	COMPARE_OP        'is not'
42	POP_JUMP_IF_FALSE '150'
45	LOAD_FAST         'prefix'
48	LOAD_CONST        None
51	COMPARE_OP        'is not'
54_0	COME_FROM         '42'
54	POP_JUMP_IF_FALSE '150'

57	LOAD_FAST         'self'
60	LOAD_ATTR         'text'
63	LOAD_ATTR         'compare'
66	LOAD_CONST        'insert'
69	LOAD_CONST        '!='
72	LOAD_CONST        'end-1c'
75	CALL_FUNCTION_3   None
78	POP_JUMP_IF_TRUE  '115'

81	LOAD_FAST         'self'
84	LOAD_ATTR         'text'
87	LOAD_ATTR         'get'
90	LOAD_CONST        'iomark'
93	LOAD_CONST        'end-1c'
96	CALL_FUNCTION_2   None
99	LOAD_FAST         'self'
102	LOAD_ATTR         'history'
105	LOAD_FAST         'pointer'
108	BINARY_SUBSCR     None
109	COMPARE_OP        '!='
112_0	COME_FROM         '78'
112	POP_JUMP_IF_FALSE '150'

115	LOAD_CONST        None
118	DUP_TOP           None
119	STORE_FAST        'pointer'
122	STORE_FAST        'prefix'

125	LOAD_FAST         'self'
128	LOAD_ATTR         'text'
131	LOAD_ATTR         'mark_set'
134	LOAD_CONST        'insert'
137	LOAD_CONST        'end-1c'
140	CALL_FUNCTION_2   None
143	POP_TOP           None
144	JUMP_ABSOLUTE     '150'
147	JUMP_FORWARD      '150'
150_0	COME_FROM         '147'

150	LOAD_FAST         'pointer'
153	LOAD_CONST        None
156	COMPARE_OP        'is'
159	POP_JUMP_IF_TRUE  '174'
162	LOAD_FAST         'prefix'
165	LOAD_CONST        None
168	COMPARE_OP        'is'
171_0	COME_FROM         '159'
171	POP_JUMP_IF_FALSE '248'

174	LOAD_FAST         'self'
177	LOAD_ATTR         'text'
180	LOAD_ATTR         'get'
183	LOAD_CONST        'iomark'
186	LOAD_CONST        'end-1c'
189	CALL_FUNCTION_2   None
192	STORE_FAST        'prefix'

195	LOAD_FAST         'reverse'
198	POP_JUMP_IF_FALSE '210'

201	LOAD_FAST         'nhist'
204	STORE_FAST        'pointer'
207	JUMP_ABSOLUTE     '248'

210	LOAD_FAST         'self'
213	LOAD_ATTR         'cyclic'
216	POP_JUMP_IF_FALSE '228'

219	LOAD_CONST        -1
222	STORE_FAST        'pointer'
225	JUMP_ABSOLUTE     '248'

228	LOAD_FAST         'self'
231	LOAD_ATTR         'text'
234	LOAD_ATTR         'bell'
237	CALL_FUNCTION_0   None
240	POP_TOP           None

241	LOAD_CONST        None
244	RETURN_VALUE      None
245	JUMP_FORWARD      '248'
248_0	COME_FROM         '245'

248	LOAD_GLOBAL       'len'
251	LOAD_FAST         'prefix'
254	CALL_FUNCTION_1   None
257	STORE_FAST        'nprefix'

260	SETUP_LOOP        '523'

263	LOAD_FAST         'pointer'
266	LOAD_FAST         'reverse'
269	POP_JUMP_IF_FALSE '278'
272	LOAD_CONST        -1
275	JUMP_FORWARD      '281'
278	LOAD_CONST        1
281_0	COME_FROM         '275'
281	INPLACE_ADD       None
282	STORE_FAST        'pointer'

285	LOAD_FAST         'pointer'
288	LOAD_CONST        0
291	COMPARE_OP        '<'
294	POP_JUMP_IF_TRUE  '309'
297	LOAD_FAST         'pointer'
300	LOAD_FAST         'nhist'
303	COMPARE_OP        '>='
306_0	COME_FROM         '294'
306	POP_JUMP_IF_FALSE '430'

309	LOAD_FAST         'self'
312	LOAD_ATTR         'text'
315	LOAD_ATTR         'bell'
318	CALL_FUNCTION_0   None
321	POP_TOP           None

322	LOAD_FAST         'self'
325	LOAD_ATTR         'cyclic'
328	UNARY_NOT         None
329	POP_JUMP_IF_FALSE '348'
332	LOAD_FAST         'pointer'
335	LOAD_CONST        0
338	COMPARE_OP        '<'
341_0	COME_FROM         '329'
341	POP_JUMP_IF_FALSE '348'

344	LOAD_CONST        None
347	RETURN_END_IF     None

348	LOAD_FAST         'self'
351	LOAD_ATTR         'text'
354	LOAD_ATTR         'get'
357	LOAD_CONST        'iomark'
360	LOAD_CONST        'end-1c'
363	CALL_FUNCTION_2   None
366	LOAD_FAST         'prefix'
369	COMPARE_OP        '!='
372	POP_JUMP_IF_FALSE '416'

375	LOAD_FAST         'self'
378	LOAD_ATTR         'text'
381	LOAD_ATTR         'delete'
384	LOAD_CONST        'iomark'
387	LOAD_CONST        'end-1c'
390	CALL_FUNCTION_2   None
393	POP_TOP           None

394	LOAD_FAST         'self'
397	LOAD_ATTR         'text'
400	LOAD_ATTR         'insert'
403	LOAD_CONST        'iomark'
406	LOAD_FAST         'prefix'
409	CALL_FUNCTION_2   None
412	POP_TOP           None
413	JUMP_FORWARD      '416'
416_0	COME_FROM         '413'

416	LOAD_CONST        None
419	DUP_TOP           None
420	STORE_FAST        'pointer'
423	STORE_FAST        'prefix'

426	BREAK_LOOP        None
427	JUMP_FORWARD      '430'
430_0	COME_FROM         '427'

430	LOAD_FAST         'self'
433	LOAD_ATTR         'history'
436	LOAD_FAST         'pointer'
439	BINARY_SUBSCR     None
440	STORE_FAST        'item'

443	LOAD_FAST         'item'
446	LOAD_FAST         'nprefix'
449	SLICE+2           None
450	LOAD_FAST         'prefix'
453	COMPARE_OP        '=='
456	POP_JUMP_IF_FALSE '263'
459	LOAD_GLOBAL       'len'
462	LOAD_FAST         'item'
465	CALL_FUNCTION_1   None
468	LOAD_FAST         'nprefix'
471	COMPARE_OP        '>'
474_0	COME_FROM         '456'
474	POP_JUMP_IF_FALSE '263'

477	LOAD_FAST         'self'
480	LOAD_ATTR         'text'
483	LOAD_ATTR         'delete'
486	LOAD_CONST        'iomark'
489	LOAD_CONST        'end-1c'
492	CALL_FUNCTION_2   None
495	POP_TOP           None

496	LOAD_FAST         'self'
499	LOAD_ATTR         'text'
502	LOAD_ATTR         'insert'
505	LOAD_CONST        'iomark'
508	LOAD_FAST         'item'
511	CALL_FUNCTION_2   None
514	POP_TOP           None

515	BREAK_LOOP        None
516	JUMP_BACK         '263'
519	JUMP_BACK         '263'
522	POP_BLOCK         None
523_0	COME_FROM         '260'

523	LOAD_FAST         'self'
526	LOAD_ATTR         'text'
529	LOAD_ATTR         'see'
532	LOAD_CONST        'insert'
535	CALL_FUNCTION_1   None
538	POP_TOP           None

539	LOAD_FAST         'self'
542	LOAD_ATTR         'text'
545	LOAD_ATTR         'tag_remove'
548	LOAD_CONST        'sel'
551	LOAD_CONST        '1.0'
554	LOAD_CONST        'end'
557	CALL_FUNCTION_3   None
560	POP_TOP           None

561	LOAD_FAST         'pointer'
564	LOAD_FAST         'self'
567	STORE_ATTR        'pointer'

570	LOAD_FAST         'prefix'
573	LOAD_FAST         'self'
576	STORE_ATTR        'prefix'
579	LOAD_CONST        None
582	RETURN_VALUE      None

Syntax error at or near `POP_BLOCK' token at offset 522

    def store(self, source):
        source = source.strip()
        if len(source) > 2:
            try:
                self.history.remove(source)
            except ValueError:
                pass

            self.history.append(source)
        self.pointer = None
        self.prefix = None
        return


if __name__ == '__main__':
    from unittest import main
    main('idlelib.idle_test.test_idlehistory', verbosity=2, exit=False)