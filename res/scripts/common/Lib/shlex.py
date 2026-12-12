# Embedded file name: scripts/common/Lib/shlex.py
--- This code section failed: ---

0	LOAD_CONST        -1
3	LOAD_CONST        None
6	IMPORT_NAME       'os.path'
9	STORE_NAME        'os'

12	LOAD_CONST        -1
15	LOAD_CONST        None
18	IMPORT_NAME       'sys'
21	STORE_NAME        'sys'

24	LOAD_CONST        -1
27	LOAD_CONST        ('deque',)
30	IMPORT_NAME       'collections'
33	IMPORT_FROM       'deque'
36	STORE_NAME        'deque'
39	POP_TOP           None

40	SETUP_EXCEPT      '63'

43	LOAD_CONST        -1
46	LOAD_CONST        ('StringIO',)
49	IMPORT_NAME       'cStringIO'
52	IMPORT_FROM       'StringIO'
55	STORE_NAME        'StringIO'
58	POP_TOP           None
59	POP_BLOCK         None
60	JUMP_FORWARD      '96'
63_0	COME_FROM         '40'

63	DUP_TOP           None
64	LOAD_NAME         'ImportError'
67	COMPARE_OP        'exception match'
70	POP_JUMP_IF_FALSE '95'
73	POP_TOP           None
74	POP_TOP           None
75	POP_TOP           None

76	LOAD_CONST        -1
79	LOAD_CONST        ('StringIO',)
82	IMPORT_NAME       'StringIO'
85	IMPORT_FROM       'StringIO'
88	STORE_NAME        'StringIO'
91	POP_TOP           None
92	JUMP_FORWARD      '96'
95	END_FINALLY       None
96_0	COME_FROM         '60'
96_1	COME_FROM         '95'

96	LOAD_CONST        'shlex'
99	LOAD_CONST        'split'
102	BUILD_LIST_2      None
105	STORE_NAME        '__all__'

108	LOAD_CONST        'shlex'
111	LOAD_CONST        ()
114	LOAD_CONST        '<code_object shlex>'
117	MAKE_FUNCTION_0   None
120	CALL_FUNCTION_0   None
123	BUILD_CLASS       None
124	STORE_NAME        'shlex'

127	LOAD_NAME         'False'
130	LOAD_NAME         'True'
133	LOAD_CONST        '<code_object split>'
136	MAKE_FUNCTION_2   None
139	STORE_NAME        'split'

142	LOAD_NAME         '__name__'
145	LOAD_CONST        '__main__'
148	COMPARE_OP        '=='
151	POP_JUMP_IF_FALSE '268'

154	LOAD_NAME         'len'
157	LOAD_NAME         'sys'
160	LOAD_ATTR         'argv'
163	CALL_FUNCTION_1   None
166	LOAD_CONST        1
169	COMPARE_OP        '=='
172	POP_JUMP_IF_FALSE '187'

175	LOAD_NAME         'shlex'
178	CALL_FUNCTION_0   None
181	STORE_NAME        'lexer'
184	JUMP_FORWARD      '221'

187	LOAD_NAME         'sys'
190	LOAD_ATTR         'argv'
193	LOAD_CONST        1
196	BINARY_SUBSCR     None
197	STORE_NAME        'file'

200	LOAD_NAME         'shlex'
203	LOAD_NAME         'open'
206	LOAD_NAME         'file'
209	CALL_FUNCTION_1   None
212	LOAD_NAME         'file'
215	CALL_FUNCTION_2   None
218	STORE_NAME        'lexer'
221_0	COME_FROM         '184'

221	SETUP_LOOP        '268'

224	LOAD_NAME         'lexer'
227	LOAD_ATTR         'get_token'
230	CALL_FUNCTION_0   None
233	STORE_NAME        'tt'

236	LOAD_NAME         'tt'
239	POP_JUMP_IF_FALSE '260'

242	LOAD_CONST        'Token: '
245	LOAD_NAME         'repr'
248	LOAD_NAME         'tt'
251	CALL_FUNCTION_1   None
254	BINARY_ADD        None
255	PRINT_ITEM        None
256	PRINT_NEWLINE_CONT None
257	JUMP_BACK         '224'

260	BREAK_LOOP        None
261	JUMP_BACK         '224'
264	POP_BLOCK         None
265_0	COME_FROM         '221'
265	JUMP_FORWARD      '268'
268_0	COME_FROM         '265'

Syntax error at or near `POP_BLOCK' token at offset 264

