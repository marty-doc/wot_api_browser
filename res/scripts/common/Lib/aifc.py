# Embedded file name: scripts/common/Lib/aifc.py
--- This code section failed: ---

0	LOAD_CONST        -1
3	LOAD_CONST        None
6	IMPORT_NAME       'struct'
9	STORE_NAME        'struct'

12	LOAD_CONST        -1
15	LOAD_CONST        None
18	IMPORT_NAME       '__builtin__'
21	STORE_NAME        '__builtin__'

24	LOAD_CONST        'Error'
27	LOAD_CONST        'open'
30	LOAD_CONST        'openfp'
33	BUILD_LIST_3      None
36	STORE_NAME        '__all__'

39	LOAD_CONST        'Error'
42	LOAD_NAME         'Exception'
45	BUILD_TUPLE_1     None
48	LOAD_CONST        '<code_object Error>'
51	MAKE_FUNCTION_0   None
54	CALL_FUNCTION_0   None
57	BUILD_CLASS       None
58	STORE_NAME        'Error'

61	LOAD_CONST        2726318400L
64	STORE_NAME        '_AIFC_version'

67	LOAD_CONST        '<code_object _read_long>'
70	MAKE_FUNCTION_0   None
73	STORE_NAME        '_read_long'

76	LOAD_CONST        '<code_object _read_ulong>'
79	MAKE_FUNCTION_0   None
82	STORE_NAME        '_read_ulong'

85	LOAD_CONST        '<code_object _read_short>'
88	MAKE_FUNCTION_0   None
91	STORE_NAME        '_read_short'

94	LOAD_CONST        '<code_object _read_ushort>'
97	MAKE_FUNCTION_0   None
100	STORE_NAME        '_read_ushort'

103	LOAD_CONST        '<code_object _read_string>'
106	MAKE_FUNCTION_0   None
109	STORE_NAME        '_read_string'

112	LOAD_CONST        1.79769313486231e+308
115	STORE_NAME        '_HUGE_VAL'

118	LOAD_CONST        '<code_object _read_float>'
121	MAKE_FUNCTION_0   None
124	STORE_NAME        '_read_float'

127	LOAD_CONST        '<code_object _write_short>'
130	MAKE_FUNCTION_0   None
133	STORE_NAME        '_write_short'

136	LOAD_CONST        '<code_object _write_ushort>'
139	MAKE_FUNCTION_0   None
142	STORE_NAME        '_write_ushort'

145	LOAD_CONST        '<code_object _write_long>'
148	MAKE_FUNCTION_0   None
151	STORE_NAME        '_write_long'

154	LOAD_CONST        '<code_object _write_ulong>'
157	MAKE_FUNCTION_0   None
160	STORE_NAME        '_write_ulong'

163	LOAD_CONST        '<code_object _write_string>'
166	MAKE_FUNCTION_0   None
169	STORE_NAME        '_write_string'

172	LOAD_CONST        '<code_object _write_float>'
175	MAKE_FUNCTION_0   None
178	STORE_NAME        '_write_float'

181	LOAD_CONST        -1
184	LOAD_CONST        ('Chunk',)
187	IMPORT_NAME       'chunk'
190	IMPORT_FROM       'Chunk'
193	STORE_NAME        'Chunk'
196	POP_TOP           None

197	LOAD_CONST        'Aifc_read'
200	BUILD_TUPLE_0     None
203	LOAD_CONST        '<code_object Aifc_read>'
206	MAKE_FUNCTION_0   None
209	CALL_FUNCTION_0   None
212	BUILD_CLASS       None
213	STORE_NAME        'Aifc_read'

216	LOAD_CONST        'Aifc_write'
219	BUILD_TUPLE_0     None
222	LOAD_CONST        '<code_object Aifc_write>'
225	MAKE_FUNCTION_0   None
228	CALL_FUNCTION_0   None
231	BUILD_CLASS       None
232	STORE_NAME        'Aifc_write'

235	LOAD_NAME         'None'
238	LOAD_CONST        '<code_object open>'
241	MAKE_FUNCTION_1   None
244	STORE_NAME        'open'

247	LOAD_NAME         'open'
250	STORE_NAME        'openfp'

253	LOAD_NAME         '__name__'
256	LOAD_CONST        '__main__'
259	COMPARE_OP        '=='
262	POP_JUMP_IF_FALSE '599'

265	LOAD_CONST        -1
268	LOAD_CONST        None
271	IMPORT_NAME       'sys'
274	STORE_NAME        'sys'

277	LOAD_NAME         'sys'
280	LOAD_ATTR         'argv'
283	LOAD_CONST        1
286	SLICE+1           None
287	UNARY_NOT         None
288	POP_JUMP_IF_FALSE '310'

291	LOAD_NAME         'sys'
294	LOAD_ATTR         'argv'
297	LOAD_ATTR         'append'
300	LOAD_CONST        '/usr/demos/data/audio/bach.aiff'
303	CALL_FUNCTION_1   None
306	POP_TOP           None
307	JUMP_FORWARD      '310'
310_0	COME_FROM         '307'

310	LOAD_NAME         'sys'
313	LOAD_ATTR         'argv'
316	LOAD_CONST        1
319	BINARY_SUBSCR     None
320	STORE_NAME        'fn'

323	LOAD_NAME         'open'
326	LOAD_NAME         'fn'
329	LOAD_CONST        'r'
332	CALL_FUNCTION_2   None
335	STORE_NAME        'f'

338	SETUP_FINALLY     '585'

341	LOAD_CONST        'Reading'
344	PRINT_ITEM        None
345	LOAD_NAME         'fn'
348	PRINT_ITEM_CONT   None
349	PRINT_NEWLINE_CONT None

350	LOAD_CONST        'nchannels ='
353	PRINT_ITEM        None
354	LOAD_NAME         'f'
357	LOAD_ATTR         'getnchannels'
360	CALL_FUNCTION_0   None
363	PRINT_ITEM_CONT   None
364	PRINT_NEWLINE_CONT None

365	LOAD_CONST        'nframes   ='
368	PRINT_ITEM        None
369	LOAD_NAME         'f'
372	LOAD_ATTR         'getnframes'
375	CALL_FUNCTION_0   None
378	PRINT_ITEM_CONT   None
379	PRINT_NEWLINE_CONT None

380	LOAD_CONST        'sampwidth ='
383	PRINT_ITEM        None
384	LOAD_NAME         'f'
387	LOAD_ATTR         'getsampwidth'
390	CALL_FUNCTION_0   None
393	PRINT_ITEM_CONT   None
394	PRINT_NEWLINE_CONT None

395	LOAD_CONST        'framerate ='
398	PRINT_ITEM        None
399	LOAD_NAME         'f'
402	LOAD_ATTR         'getframerate'
405	CALL_FUNCTION_0   None
408	PRINT_ITEM_CONT   None
409	PRINT_NEWLINE_CONT None

410	LOAD_CONST        'comptype  ='
413	PRINT_ITEM        None
414	LOAD_NAME         'f'
417	LOAD_ATTR         'getcomptype'
420	CALL_FUNCTION_0   None
423	PRINT_ITEM_CONT   None
424	PRINT_NEWLINE_CONT None

425	LOAD_CONST        'compname  ='
428	PRINT_ITEM        None
429	LOAD_NAME         'f'
432	LOAD_ATTR         'getcompname'
435	CALL_FUNCTION_0   None
438	PRINT_ITEM_CONT   None
439	PRINT_NEWLINE_CONT None

440	LOAD_NAME         'sys'
443	LOAD_ATTR         'argv'
446	LOAD_CONST        2
449	SLICE+1           None
450	POP_JUMP_IF_FALSE '581'

453	LOAD_NAME         'sys'
456	LOAD_ATTR         'argv'
459	LOAD_CONST        2
462	BINARY_SUBSCR     None
463	STORE_NAME        'gn'

466	LOAD_CONST        'Writing'
469	PRINT_ITEM        None
470	LOAD_NAME         'gn'
473	PRINT_ITEM_CONT   None
474	PRINT_NEWLINE_CONT None

475	LOAD_NAME         'open'
478	LOAD_NAME         'gn'
481	LOAD_CONST        'w'
484	CALL_FUNCTION_2   None
487	STORE_NAME        'g'

490	SETUP_FINALLY     '562'

493	LOAD_NAME         'g'
496	LOAD_ATTR         'setparams'
499	LOAD_NAME         'f'
502	LOAD_ATTR         'getparams'
505	CALL_FUNCTION_0   None
508	CALL_FUNCTION_1   None
511	POP_TOP           None

512	SETUP_LOOP        '558'

515	LOAD_NAME         'f'
518	LOAD_ATTR         'readframes'
521	LOAD_CONST        1024
524	CALL_FUNCTION_1   None
527	STORE_NAME        'data'

530	LOAD_NAME         'data'
533	UNARY_NOT         None
534	POP_JUMP_IF_FALSE '541'

537	BREAK_LOOP        None
538	JUMP_FORWARD      '541'
541_0	COME_FROM         '538'

541	LOAD_NAME         'g'
544	LOAD_ATTR         'writeframes'
547	LOAD_NAME         'data'
550	CALL_FUNCTION_1   None
553	POP_TOP           None
554	JUMP_BACK         '515'
557	POP_BLOCK         None
558_0	COME_FROM         '512'
558	POP_BLOCK         None
559	LOAD_CONST        None
562_0	COME_FROM         '490'

562	LOAD_NAME         'g'
565	LOAD_ATTR         'close'
568	CALL_FUNCTION_0   None
571	POP_TOP           None
572	END_FINALLY       None

573	LOAD_CONST        'Done.'
576	PRINT_ITEM        None
577	PRINT_NEWLINE_CONT None
578	JUMP_FORWARD      '581'
581_0	COME_FROM         '578'
581	POP_BLOCK         None
582	LOAD_CONST        None
585_0	COME_FROM         '338'

585	LOAD_NAME         'f'
588	LOAD_ATTR         'close'
591	CALL_FUNCTION_0   None
594	POP_TOP           None
595	END_FINALLY       None
596	JUMP_FORWARD      '599'
599_0	COME_FROM         '596'

Syntax error at or near `POP_BLOCK' token at offset 557

