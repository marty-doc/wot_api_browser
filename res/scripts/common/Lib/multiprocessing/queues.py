# Embedded file name: scripts/common/Lib/multiprocessing/queues.py
__all__ = ['Queue', 'SimpleQueue', 'JoinableQueue']
import sys
import os
import threading
import collections
import time
import atexit
import weakref
from Queue import Empty, Full
import _multiprocessing
from . import Pipe
from .synchronize import Lock, BoundedSemaphore, Semaphore, Condition
from .util import debug, info, Finalize, register_after_fork, is_exiting
from .forking import assert_spawning

class Queue(object):

    def __init__(self, maxsize = 0):
        if maxsize <= 0:
            maxsize = _multiprocessing.SemLock.SEM_VALUE_MAX
        self._maxsize = maxsize
        self._reader, self._writer = Pipe(duplex=False)
        self._rlock = Lock()
        self._opid = os.getpid()
        if sys.platform == 'win32':
            self._wlock = None
        else:
            self._wlock = Lock()
        self._sem = BoundedSemaphore(maxsize)
        self._after_fork()
        if sys.platform != 'win32':
            register_after_fork(self, Queue._after_fork)
        return

    def __getstate__(self):
        assert_spawning(self)
        return (self._maxsize,
         self._reader,
         self._writer,
         self._rlock,
         self._wlock,
         self._sem,
         self._opid)

    def __setstate__(self, state):
        self._maxsize, self._reader, self._writer, self._rlock, self._wlock, self._sem, self._opid = state
        self._after_fork()

    def _after_fork(self):
        debug('Queue._after_fork()')
        self._notempty = threading.Condition(threading.Lock())
        self._buffer = collections.deque()
        self._thread = None
        self._jointhread = None
        self._joincancelled = False
        self._closed = False
        self._close = None
        self._send = self._writer.send
        self._recv = self._reader.recv
        self._poll = self._reader.poll
        return

    def put(self, obj, block = True, timeout = None):
        if not self._sem.acquire(block, timeout):
            raise Full
        self._notempty.acquire()
        try:
            if self._thread is None:
                self._start_thread()
            self._buffer.append(obj)
            self._notempty.notify()
        finally:
            self._notempty.release()

        return

    def get(self, block = True, timeout = None):
        if block and timeout is None:
            self._rlock.acquire()
            try:
                res = self._recv()
                self._sem.release()
                return res
            finally:
                self._rlock.release()

        else:
            if block:
                deadline = time.time() + timeout
            if not self._rlock.acquire(block, timeout):
                raise Empty
            try:
                if block:
                    timeout = deadline - time.time()
                    if not self._poll(timeout):
                        raise Empty
                elif not self._poll():
                    raise Empty
                res = self._recv()
                self._sem.release()
                return res
            finally:
                self._rlock.release()

        return

    def qsize(self):
        return self._maxsize - self._sem._semlock._get_value()

    def empty(self):
        return not self._poll()

    def full(self):
        return self._sem._semlock._is_zero()

    def get_nowait(self):
        return self.get(False)

    def put_nowait(self, obj):
        return self.put(obj, False)

    def close(self):
        self._closed = True
        try:
            self._reader.close()
        finally:
            close = self._close
            if close:
                self._close = None
                close()

        return

    def join_thread(self):
        debug('Queue.join_thread()')
        if self._jointhread:
            self._jointhread()

    def cancel_join_thread(self):
        debug('Queue.cancel_join_thread()')
        self._joincancelled = True
        try:
            self._jointhread.cancel()
        except AttributeError:
            pass

    def _start_thread(self):
        debug('Queue._start_thread()')
        self._buffer.clear()
        self._thread = threading.Thread(target=Queue._feed, args=(self._buffer,
         self._notempty,
         self._send,
         self._wlock,
         self._writer.close), name='QueueFeederThread')
        self._thread.daemon = True
        debug('doing self._thread.start()')
        self._thread.start()
        debug('... done self._thread.start()')
        if not self._joincancelled:
            self._jointhread = Finalize(self._thread, Queue._finalize_join, [weakref.ref(self._thread)], exitpriority=-5)
        self._close = Finalize(self, Queue._finalize_close, [self._buffer, self._notempty], exitpriority=10)

    @staticmethod
    def _finalize_join(twr):
        debug('joining queue thread')
        thread = twr()
        if thread is not None:
            thread.join()
            debug('... queue thread joined')
        else:
            debug('... queue thread already dead')
        return

    @staticmethod
    def _finalize_close(buffer, notempty):
        debug('telling queue thread to quit')
        notempty.acquire()
        try:
            buffer.append(_sentinel)
            notempty.notify()
        finally:
            notempty.release()

    @staticmethod
    def _feed--- This code section failed: ---

0	LOAD_GLOBAL       'debug'
3	LOAD_CONST        'starting thread to feed data to pipe'
6	CALL_FUNCTION_1   None
9	POP_TOP           None

10	LOAD_FAST         'notempty'
13	LOAD_ATTR         'acquire'
16	STORE_FAST        'nacquire'

19	LOAD_FAST         'notempty'
22	LOAD_ATTR         'release'
25	STORE_FAST        'nrelease'

28	LOAD_FAST         'notempty'
31	LOAD_ATTR         'wait'
34	STORE_FAST        'nwait'

37	LOAD_FAST         'buffer'
40	LOAD_ATTR         'popleft'
43	STORE_FAST        'bpopleft'

46	LOAD_GLOBAL       '_sentinel'
49	STORE_FAST        'sentinel'

52	LOAD_GLOBAL       'sys'
55	LOAD_ATTR         'platform'
58	LOAD_CONST        'win32'
61	COMPARE_OP        '!='
64	POP_JUMP_IF_FALSE '88'

67	LOAD_FAST         'writelock'
70	LOAD_ATTR         'acquire'
73	STORE_FAST        'wacquire'

76	LOAD_FAST         'writelock'
79	LOAD_ATTR         'release'
82	STORE_FAST        'wrelease'
85	JUMP_FORWARD      '94'

88	LOAD_CONST        None
91	STORE_FAST        'wacquire'
94_0	COME_FROM         '85'

94	SETUP_LOOP        '343'

97	SETUP_EXCEPT      '272'

100	LOAD_FAST         'nacquire'
103	CALL_FUNCTION_0   None
106	POP_TOP           None

107	SETUP_FINALLY     '130'

110	LOAD_FAST         'buffer'
113	POP_JUMP_IF_TRUE  '126'

116	LOAD_FAST         'nwait'
119	CALL_FUNCTION_0   None
122	POP_TOP           None
123	JUMP_FORWARD      '126'
126_0	COME_FROM         '123'
126	POP_BLOCK         None
127	LOAD_CONST        None
130_0	COME_FROM         '107'

130	LOAD_FAST         'nrelease'
133	CALL_FUNCTION_0   None
136	POP_TOP           None
137	END_FINALLY       None

138	SETUP_EXCEPT      '251'

141	SETUP_LOOP        '247'

144	LOAD_FAST         'bpopleft'
147	CALL_FUNCTION_0   None
150	STORE_FAST        'obj'

153	LOAD_FAST         'obj'
156	LOAD_FAST         'sentinel'
159	COMPARE_OP        'is'
162	POP_JUMP_IF_FALSE '186'

165	LOAD_GLOBAL       'debug'
168	LOAD_CONST        'feeder thread got sentinel -- exiting'
171	CALL_FUNCTION_1   None
174	POP_TOP           None

175	LOAD_FAST         'close'
178	CALL_FUNCTION_0   None
181	POP_TOP           None

182	LOAD_CONST        None
185	RETURN_END_IF     None

186	LOAD_FAST         'wacquire'
189	LOAD_CONST        None
192	COMPARE_OP        'is'
195	POP_JUMP_IF_FALSE '211'

198	LOAD_FAST         'send'
201	LOAD_FAST         'obj'
204	CALL_FUNCTION_1   None
207	POP_TOP           None
208	JUMP_BACK         '144'

211	LOAD_FAST         'wacquire'
214	CALL_FUNCTION_0   None
217	POP_TOP           None

218	SETUP_FINALLY     '235'

221	LOAD_FAST         'send'
224	LOAD_FAST         'obj'
227	CALL_FUNCTION_1   None
230	POP_TOP           None
231	POP_BLOCK         None
232	LOAD_CONST        None
235_0	COME_FROM         '218'

235	LOAD_FAST         'wrelease'
238	CALL_FUNCTION_0   None
241	POP_TOP           None
242	END_FINALLY       None
243	JUMP_BACK         '144'
246	POP_BLOCK         None
247_0	COME_FROM         '141'
247	POP_BLOCK         None
248	JUMP_FORWARD      '268'
251_0	COME_FROM         '138'

251	DUP_TOP           None
252	LOAD_GLOBAL       'IndexError'
255	COMPARE_OP        'exception match'
258	POP_JUMP_IF_FALSE '267'
261	POP_TOP           None
262	POP_TOP           None
263	POP_TOP           None

264	JUMP_FORWARD      '268'
267	END_FINALLY       None
268_0	COME_FROM         '248'
268_1	COME_FROM         '267'
268	POP_BLOCK         None
269	JUMP_BACK         '97'
272_0	COME_FROM         '97'

272	DUP_TOP           None
273	LOAD_GLOBAL       'Exception'
276	COMPARE_OP        'exception match'
279	POP_JUMP_IF_FALSE '338'
282	POP_TOP           None
283	STORE_FAST        'e'
286	POP_TOP           None

287	LOAD_GLOBAL       'is_exiting'
290	CALL_FUNCTION_0   None
293	POP_JUMP_IF_FALSE '313'

296	LOAD_GLOBAL       'info'
299	LOAD_CONST        'error in queue thread: %s'
302	LOAD_FAST         'e'
305	CALL_FUNCTION_2   None
308	POP_TOP           None

309	LOAD_CONST        None
312	RETURN_END_IF     None

313	LOAD_CONST        -1
316	LOAD_CONST        None
319	IMPORT_NAME       'traceback'
322	STORE_FAST        'traceback'

325	LOAD_FAST         'traceback'
328	LOAD_ATTR         'print_exc'
331	CALL_FUNCTION_0   None
334	POP_TOP           None
335	JUMP_BACK         '97'
338	END_FINALLY       None
339_0	COME_FROM         '338'
339	JUMP_BACK         '97'
342	POP_BLOCK         None
343_0	COME_FROM         '94'
343	LOAD_CONST        None
346	RETURN_VALUE      None

Syntax error at or near `POP_BLOCK' token at offset 246


_sentinel = object()

class JoinableQueue(Queue):

    def __init__(self, maxsize = 0):
        Queue.__init__(self, maxsize)
        self._unfinished_tasks = Semaphore(0)
        self._cond = Condition()

    def __getstate__(self):
        return Queue.__getstate__(self) + (self._cond, self._unfinished_tasks)

    def __setstate__(self, state):
        Queue.__setstate__(self, state[:-2])
        self._cond, self._unfinished_tasks = state[-2:]

    def put(self, obj, block = True, timeout = None):
        if not self._sem.acquire(block, timeout):
            raise Full
        self._notempty.acquire()
        self._cond.acquire()
        try:
            if self._thread is None:
                self._start_thread()
            self._buffer.append(obj)
            self._unfinished_tasks.release()
            self._notempty.notify()
        finally:
            self._cond.release()
            self._notempty.release()

        return

    def task_done(self):
        self._cond.acquire()
        try:
            if not self._unfinished_tasks.acquire(False):
                raise ValueError('task_done() called too many times')
            if self._unfinished_tasks._semlock._is_zero():
                self._cond.notify_all()
        finally:
            self._cond.release()

    def join(self):
        self._cond.acquire()
        try:
            if not self._unfinished_tasks._semlock._is_zero():
                self._cond.wait()
        finally:
            self._cond.release()


class SimpleQueue(object):

    def __init__(self):
        self._reader, self._writer = Pipe(duplex=False)
        self._rlock = Lock()
        if sys.platform == 'win32':
            self._wlock = None
        else:
            self._wlock = Lock()
        self._make_methods()
        return

    def empty(self):
        return not self._reader.poll()

    def __getstate__(self):
        assert_spawning(self)
        return (self._reader,
         self._writer,
         self._rlock,
         self._wlock)

    def __setstate__(self, state):
        self._reader, self._writer, self._rlock, self._wlock = state
        self._make_methods()

    def _make_methods(self):
        recv = self._reader.recv
        racquire, rrelease = self._rlock.acquire, self._rlock.release

        def get():
            racquire()
            try:
                return recv()
            finally:
                rrelease()

        self.get = get
        if self._wlock is None:
            self.put = self._writer.send
        else:
            send = self._writer.send
            wacquire, wrelease = self._wlock.acquire, self._wlock.release

            def put(obj):
                wacquire()
                try:
                    return send(obj)
                finally:
                    wrelease()

            self.put = put
        return