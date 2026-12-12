# Embedded file name: scripts/common/Lib/distutils/spawn.py
__revision__ = '$Id$'
import sys
import os
from distutils.errors import DistutilsPlatformError, DistutilsExecError
from distutils.debug import DEBUG
from distutils import log

def spawn(cmd, search_path = 1, verbose = 0, dry_run = 0):
    cmd = list(cmd)
    if os.name == 'posix':
        _spawn_posix(cmd, search_path, dry_run=dry_run)
    elif os.name == 'nt':
        _spawn_nt(cmd, search_path, dry_run=dry_run)
    elif os.name == 'os2':
        _spawn_os2(cmd, search_path, dry_run=dry_run)
    else:
        raise DistutilsPlatformError, "don't know how to spawn programs on platform '%s'" % os.name


def _nt_quote_args(args):
    for i, arg in enumerate(args):
        if ' ' in arg:
            args[i] = '"%s"' % arg

    return args


def _spawn_nt(cmd, search_path = 1, verbose = 0, dry_run = 0):
    executable = cmd[0]
    cmd = _nt_quote_args(cmd)
    if search_path:
        executable = find_executable(executable) or executable
    log.info(' '.join([executable] + cmd[1:]))
    if not dry_run:
        try:
            rc = os.spawnv(os.P_WAIT, executable, cmd)
        except OSError as exc:
            if not DEBUG:
                cmd = executable
            raise DistutilsExecError, 'command %r failed: %s' % (cmd, exc[-1])

        if rc != 0:
            if not DEBUG:
                cmd = executable
            raise DistutilsExecError, 'command %r failed with exit status %d' % (cmd, rc)


def _spawn_os2(cmd, search_path = 1, verbose = 0, dry_run = 0):
    executable = cmd[0]
    if search_path:
        executable = find_executable(executable) or executable
    log.info(' '.join([executable] + cmd[1:]))
    if not dry_run:
        try:
            rc = os.spawnv(os.P_WAIT, executable, cmd)
        except OSError as exc:
            if not DEBUG:
                cmd = executable
            raise DistutilsExecError, 'command %r failed: %s' % (cmd, exc[-1])

        if rc != 0:
            if not DEBUG:
                cmd = executable
            log.debug('command %r failed with exit status %d' % (cmd, rc))
            raise DistutilsExecError, 'command %r failed with exit status %d' % (cmd, rc)


if sys.platform == 'darwin':
    from distutils import sysconfig
    _cfg_target = None
    _cfg_target_split = None

def _spawn_posix--- This code section failed: ---

0	LOAD_GLOBAL       'log'
3	LOAD_ATTR         'info'
6	LOAD_CONST        ' '
9	LOAD_ATTR         'join'
12	LOAD_FAST         'cmd'
15	CALL_FUNCTION_1   None
18	CALL_FUNCTION_1   None
21	POP_TOP           None

22	LOAD_FAST         'dry_run'
25	POP_JUMP_IF_FALSE '32'

28	LOAD_CONST        None
31	RETURN_END_IF     None

32	LOAD_FAST         'cmd'
35	LOAD_CONST        0
38	BINARY_SUBSCR     None
39	STORE_FAST        'executable'

42	LOAD_FAST         'search_path'
45	POP_JUMP_IF_FALSE '57'
48	LOAD_GLOBAL       'os'
51	LOAD_ATTR         'execvp'
54_0	COME_FROM         '45'
54	JUMP_IF_TRUE_OR_POP '63'
57	LOAD_GLOBAL       'os'
60	LOAD_ATTR         'execv'
63_0	COME_FROM         '54'
63	STORE_FAST        'exec_fn'

66	LOAD_CONST        None
69	STORE_FAST        'env'

72	LOAD_GLOBAL       'sys'
75	LOAD_ATTR         'platform'
78	LOAD_CONST        'darwin'
81	COMPARE_OP        '=='
84	POP_JUMP_IF_FALSE '327'

87	LOAD_GLOBAL       '_cfg_target'
90	LOAD_CONST        None
93	COMPARE_OP        'is'
96	POP_JUMP_IF_FALSE '172'

99	LOAD_GLOBAL       'sysconfig'
102	LOAD_ATTR         'get_config_var'

105	LOAD_CONST        'MACOSX_DEPLOYMENT_TARGET'
108	CALL_FUNCTION_1   None
111	JUMP_IF_TRUE_OR_POP '117'
114	LOAD_CONST        ''
117_0	COME_FROM         '111'
117	STORE_GLOBAL      '_cfg_target'

120	LOAD_GLOBAL       '_cfg_target'
123	POP_JUMP_IF_FALSE '172'

126	BUILD_LIST_0      None
129	LOAD_GLOBAL       '_cfg_target'
132	LOAD_ATTR         'split'
135	LOAD_CONST        '.'
138	CALL_FUNCTION_1   None
141	GET_ITER          None
142	FOR_ITER          '163'
145	STORE_FAST        'x'
148	LOAD_GLOBAL       'int'
151	LOAD_FAST         'x'
154	CALL_FUNCTION_1   None
157	LIST_APPEND       None
160	JUMP_BACK         '142'
163	STORE_GLOBAL      '_cfg_target_split'
166	JUMP_ABSOLUTE     '172'
169	JUMP_FORWARD      '172'
172_0	COME_FROM         '169'

172	LOAD_GLOBAL       '_cfg_target'
175	POP_JUMP_IF_FALSE '327'

178	LOAD_GLOBAL       'os'
181	LOAD_ATTR         'environ'
184	LOAD_ATTR         'get'
187	LOAD_CONST        'MACOSX_DEPLOYMENT_TARGET'
190	LOAD_GLOBAL       '_cfg_target'
193	CALL_FUNCTION_2   None
196	STORE_FAST        'cur_target'

199	LOAD_GLOBAL       '_cfg_target_split'
202	BUILD_LIST_0      None
205	LOAD_FAST         'cur_target'
208	LOAD_ATTR         'split'
211	LOAD_CONST        '.'
214	CALL_FUNCTION_1   None
217	GET_ITER          None
218	FOR_ITER          '239'
221	STORE_FAST        'x'
224	LOAD_GLOBAL       'int'
227	LOAD_FAST         'x'
230	CALL_FUNCTION_1   None
233	LIST_APPEND       None
236	JUMP_BACK         '218'
239	COMPARE_OP        '>'
242	POP_JUMP_IF_FALSE '276'

245	LOAD_CONST        '$MACOSX_DEPLOYMENT_TARGET mismatch: now "%s" but "%s" during configure'

248	LOAD_FAST         'cur_target'
251	LOAD_GLOBAL       '_cfg_target'
254	BUILD_TUPLE_2     None
257	BINARY_MODULO     None
258	STORE_FAST        'my_msg'

261	LOAD_GLOBAL       'DistutilsPlatformError'
264	LOAD_FAST         'my_msg'
267	CALL_FUNCTION_1   None
270	RAISE_VARARGS_1   None
273	JUMP_FORWARD      '276'
276_0	COME_FROM         '273'

276	LOAD_GLOBAL       'dict'
279	LOAD_GLOBAL       'os'
282	LOAD_ATTR         'environ'
285	LOAD_CONST        'MACOSX_DEPLOYMENT_TARGET'

288	LOAD_FAST         'cur_target'
291	CALL_FUNCTION_257 None
294	STORE_FAST        'env'

297	LOAD_FAST         'search_path'
300	POP_JUMP_IF_FALSE '312'
303	LOAD_GLOBAL       'os'
306	LOAD_ATTR         'execvpe'
309_0	COME_FROM         '300'
309	JUMP_IF_TRUE_OR_POP '318'
312	LOAD_GLOBAL       'os'
315	LOAD_ATTR         'execve'
318_0	COME_FROM         '309'
318	STORE_FAST        'exec_fn'
321	JUMP_ABSOLUTE     '327'
324	JUMP_FORWARD      '327'
327_0	COME_FROM         '324'

327	LOAD_GLOBAL       'os'
330	LOAD_ATTR         'fork'
333	CALL_FUNCTION_0   None
336	STORE_FAST        'pid'

339	LOAD_FAST         'pid'
342	LOAD_CONST        0
345	COMPARE_OP        '=='
348	POP_JUMP_IF_FALSE '529'

351	SETUP_EXCEPT      '402'

354	LOAD_FAST         'env'
357	LOAD_CONST        None
360	COMPARE_OP        'is'
363	POP_JUMP_IF_FALSE '382'

366	LOAD_FAST         'exec_fn'
369	LOAD_FAST         'executable'
372	LOAD_FAST         'cmd'
375	CALL_FUNCTION_2   None
378	POP_TOP           None
379	JUMP_FORWARD      '398'

382	LOAD_FAST         'exec_fn'
385	LOAD_FAST         'executable'
388	LOAD_FAST         'cmd'
391	LOAD_FAST         'env'
394	CALL_FUNCTION_3   None
397	POP_TOP           None
398_0	COME_FROM         '379'
398	POP_BLOCK         None
399	JUMP_FORWARD      '478'
402_0	COME_FROM         '351'

402	DUP_TOP           None
403	LOAD_GLOBAL       'OSError'
406	COMPARE_OP        'exception match'
409	POP_JUMP_IF_FALSE '477'
412	POP_TOP           None
413	STORE_FAST        'e'
416	POP_TOP           None

417	LOAD_GLOBAL       'DEBUG'
420	POP_JUMP_IF_TRUE  '432'

423	LOAD_FAST         'executable'
426	STORE_FAST        'cmd'
429	JUMP_FORWARD      '432'
432_0	COME_FROM         '429'

432	LOAD_GLOBAL       'sys'
435	LOAD_ATTR         'stderr'
438	LOAD_ATTR         'write'
441	LOAD_CONST        'unable to execute %r: %s\n'

444	LOAD_FAST         'cmd'
447	LOAD_FAST         'e'
450	LOAD_ATTR         'strerror'
453	BUILD_TUPLE_2     None
456	BINARY_MODULO     None
457	CALL_FUNCTION_1   None
460	POP_TOP           None

461	LOAD_GLOBAL       'os'
464	LOAD_ATTR         '_exit'
467	LOAD_CONST        1
470	CALL_FUNCTION_1   None
473	POP_TOP           None
474	JUMP_FORWARD      '478'
477	END_FINALLY       None
478_0	COME_FROM         '399'
478_1	COME_FROM         '477'

478	LOAD_GLOBAL       'DEBUG'
481	POP_JUMP_IF_TRUE  '493'

484	LOAD_FAST         'executable'
487	STORE_FAST        'cmd'
490	JUMP_FORWARD      '493'
493_0	COME_FROM         '490'

493	LOAD_GLOBAL       'sys'
496	LOAD_ATTR         'stderr'
499	LOAD_ATTR         'write'
502	LOAD_CONST        'unable to execute %r for unknown reasons'
505	LOAD_FAST         'cmd'
508	BINARY_MODULO     None
509	CALL_FUNCTION_1   None
512	POP_TOP           None

513	LOAD_GLOBAL       'os'
516	LOAD_ATTR         '_exit'
519	LOAD_CONST        1
522	CALL_FUNCTION_1   None
525	POP_TOP           None
526	JUMP_FORWARD      '859'

529	SETUP_LOOP        '859'

532	SETUP_EXCEPT      '563'

535	LOAD_GLOBAL       'os'
538	LOAD_ATTR         'waitpid'
541	LOAD_FAST         'pid'
544	LOAD_CONST        0
547	CALL_FUNCTION_2   None
550	UNPACK_SEQUENCE_2 None
553	STORE_FAST        'pid'
556	STORE_FAST        'status'
559	POP_BLOCK         None
560	JUMP_FORWARD      '656'
563_0	COME_FROM         '532'

563	DUP_TOP           None
564	LOAD_GLOBAL       'OSError'
567	COMPARE_OP        'exception match'
570	POP_JUMP_IF_FALSE '655'
573	POP_TOP           None
574	STORE_FAST        'exc'
577	POP_TOP           None

578	LOAD_CONST        -1
581	LOAD_CONST        None
584	IMPORT_NAME       'errno'
587	STORE_FAST        'errno'

590	LOAD_FAST         'exc'
593	LOAD_ATTR         'errno'
596	LOAD_FAST         'errno'
599	LOAD_ATTR         'EINTR'
602	COMPARE_OP        '=='
605	POP_JUMP_IF_FALSE '614'

608	CONTINUE          '532'
611	JUMP_FORWARD      '614'
614_0	COME_FROM         '611'

614	LOAD_GLOBAL       'DEBUG'
617	POP_JUMP_IF_TRUE  '629'

620	LOAD_FAST         'executable'
623	STORE_FAST        'cmd'
626	JUMP_FORWARD      '629'
629_0	COME_FROM         '626'

629	LOAD_GLOBAL       'DistutilsExecError'

632	LOAD_CONST        'command %r failed: %s'
635	LOAD_FAST         'cmd'
638	LOAD_FAST         'exc'
641	LOAD_CONST        -1
644	BINARY_SUBSCR     None
645	BUILD_TUPLE_2     None
648	BINARY_MODULO     None
649	RAISE_VARARGS_2   None
652	JUMP_FORWARD      '656'
655	END_FINALLY       None
656_0	COME_FROM         '560'
656_1	COME_FROM         '655'

656	LOAD_GLOBAL       'os'
659	LOAD_ATTR         'WIFSIGNALED'
662	LOAD_FAST         'status'
665	CALL_FUNCTION_1   None
668	POP_JUMP_IF_FALSE '717'

671	LOAD_GLOBAL       'DEBUG'
674	POP_JUMP_IF_TRUE  '686'

677	LOAD_FAST         'executable'
680	STORE_FAST        'cmd'
683	JUMP_FORWARD      '686'
686_0	COME_FROM         '683'

686	LOAD_GLOBAL       'DistutilsExecError'

689	LOAD_CONST        'command %r terminated by signal %d'

692	LOAD_FAST         'cmd'
695	LOAD_GLOBAL       'os'
698	LOAD_ATTR         'WTERMSIG'
701	LOAD_FAST         'status'
704	CALL_FUNCTION_1   None
707	BUILD_TUPLE_2     None
710	BINARY_MODULO     None
711	RAISE_VARARGS_2   None
714	JUMP_BACK         '532'

717	LOAD_GLOBAL       'os'
720	LOAD_ATTR         'WIFEXITED'
723	LOAD_FAST         'status'
726	CALL_FUNCTION_1   None
729	POP_JUMP_IF_FALSE '800'

732	LOAD_GLOBAL       'os'
735	LOAD_ATTR         'WEXITSTATUS'
738	LOAD_FAST         'status'
741	CALL_FUNCTION_1   None
744	STORE_FAST        'exit_status'

747	LOAD_FAST         'exit_status'
750	LOAD_CONST        0
753	COMPARE_OP        '=='
756	POP_JUMP_IF_FALSE '763'

759	LOAD_CONST        None
762	RETURN_END_IF     None

763	LOAD_GLOBAL       'DEBUG'
766	POP_JUMP_IF_TRUE  '778'

769	LOAD_FAST         'executable'
772	STORE_FAST        'cmd'
775	JUMP_FORWARD      '778'
778_0	COME_FROM         '775'

778	LOAD_GLOBAL       'DistutilsExecError'

781	LOAD_CONST        'command %r failed with exit status %d'

784	LOAD_FAST         'cmd'
787	LOAD_FAST         'exit_status'
790	BUILD_TUPLE_2     None
793	BINARY_MODULO     None
794	RAISE_VARARGS_2   None
797	JUMP_BACK         '532'

800	LOAD_GLOBAL       'os'
803	LOAD_ATTR         'WIFSTOPPED'
806	LOAD_FAST         'status'
809	CALL_FUNCTION_1   None
812	POP_JUMP_IF_FALSE '821'

815	CONTINUE          '532'
818	JUMP_BACK         '532'

821	LOAD_GLOBAL       'DEBUG'
824	POP_JUMP_IF_TRUE  '836'

827	LOAD_FAST         'executable'
830	STORE_FAST        'cmd'
833	JUMP_FORWARD      '836'
836_0	COME_FROM         '833'

836	LOAD_GLOBAL       'DistutilsExecError'

839	LOAD_CONST        'unknown error executing %r: termination status %d'

842	LOAD_FAST         'cmd'
845	LOAD_FAST         'status'
848	BUILD_TUPLE_2     None
851	BINARY_MODULO     None
852	RAISE_VARARGS_2   None
855	JUMP_BACK         '532'
858	POP_BLOCK         None
859_0	COME_FROM         '526'
859_1	COME_FROM         '529'
859	LOAD_CONST        None
862	RETURN_VALUE      None

Syntax error at or near `POP_BLOCK' token at offset 858


def find_executable(executable, path = None):
    if path is None:
        path = os.environ.get('PATH', os.defpath)
    paths = path.split(os.pathsep)
    base, ext = os.path.splitext(executable)
    if (sys.platform == 'win32' or os.name == 'os2') and ext != '.exe':
        executable = executable + '.exe'
    if not os.path.isfile(executable):
        for p in paths:
            f = os.path.join(p, executable)
            if os.path.isfile(f):
                return f

        return
    else:
        return executable
        return


global _cfg_target ## Warning: Unused globalglobal _cfg_target_split ## Warning: Unused global