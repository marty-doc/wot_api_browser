# Embedded file name: scripts/common/Lib/multiprocessing/pool.py
__all__ = ['Pool']
import threading
import Queue
import itertools
import collections
import time
from multiprocessing import Process, cpu_count, TimeoutError
from multiprocessing.util import Finalize, debug
RUN = 0
CLOSE = 1
TERMINATE = 2
job_counter = itertools.count()

def mapstar(args):
    return map(*args)


class MaybeEncodingError(Exception):

    def __init__(self, exc, value):
        self.exc = repr(exc)
        self.value = repr(value)
        super(MaybeEncodingError, self).__init__(self.exc, self.value)

    def __str__(self):
        return "Error sending result: '%s'. Reason: '%s'" % (self.value, self.exc)

    def __repr__(self):
        return '<MaybeEncodingError: %s>' % str(self)


def worker(inqueue, outqueue, initializer = None, initargs = (), maxtasks = None):
    put = outqueue.put
    get = inqueue.get
    if hasattr(inqueue, '_writer'):
        inqueue._writer.close()
        outqueue._reader.close()
    if initializer is not None:
        initializer(*initargs)
    completed = 0
    while maxtasks is None or maxtasks and completed < maxtasks:
        try:
            task = get()
        except (EOFError, IOError):
            debug('worker got EOFError or IOError -- exiting')
            break

        if task is None:
            debug('worker got sentinel -- exiting')
            break
        job, i, func, args, kwds = task
        try:
            result = (True, func(*args, **kwds))
        except Exception as e:
            result = (False, e)

        try:
            put((job, i, result))
        except Exception as e:
            wrapped = MaybeEncodingError(e, result[1])
            debug('Possible encoding error while sending result: %s' % wrapped)
            put((job, i, (False, wrapped)))

        task = job = result = func = args = kwds = None
        completed += 1

    debug('worker exiting after %d tasks' % completed)
    return


class Pool(object):
    Process = Process

    def __init__(self, processes = None, initializer = None, initargs = (), maxtasksperchild = None):
        self._setup_queues()
        self._taskqueue = Queue.Queue()
        self._cache = {}
        self._state = RUN
        self._maxtasksperchild = maxtasksperchild
        self._initializer = initializer
        self._initargs = initargs
        if processes is None:
            try:
                processes = cpu_count()
            except NotImplementedError:
                processes = 1

        if processes < 1:
            raise ValueError('Number of processes must be at least 1')
        if initializer is not None and not hasattr(initializer, '__call__'):
            raise TypeError('initializer must be a callable')
        self._processes = processes
        self._pool = []
        self._repopulate_pool()
        self._worker_handler = threading.Thread(target=Pool._handle_workers, args=(self,))
        self._worker_handler.daemon = True
        self._worker_handler._state = RUN
        self._worker_handler.start()
        self._task_handler = threading.Thread(target=Pool._handle_tasks, args=(self._taskqueue,
         self._quick_put,
         self._outqueue,
         self._pool,
         self._cache))
        self._task_handler.daemon = True
        self._task_handler._state = RUN
        self._task_handler.start()
        self._result_handler = threading.Thread(target=Pool._handle_results, args=(self._outqueue, self._quick_get, self._cache))
        self._result_handler.daemon = True
        self._result_handler._state = RUN
        self._result_handler.start()
        self._terminate = Finalize(self, self._terminate_pool, args=(self._taskqueue,
         self._inqueue,
         self._outqueue,
         self._pool,
         self._worker_handler,
         self._task_handler,
         self._result_handler,
         self._cache), exitpriority=15)
        return

    def _join_exited_workers(self):
        cleaned = False
        for i in reversed(range(len(self._pool))):
            worker = self._pool[i]
            if worker.exitcode is not None:
                debug('cleaning up worker %d' % i)
                worker.join()
                cleaned = True
                del self._pool[i]

        return cleaned

    def _repopulate_pool(self):
        for i in range(self._processes - len(self._pool)):
            w = self.Process(target=worker, args=(self._inqueue,
             self._outqueue,
             self._initializer,
             self._initargs,
             self._maxtasksperchild))
            self._pool.append(w)
            w.name = w.name.replace('Process', 'PoolWorker')
            w.daemon = True
            w.start()
            debug('added worker')

    def _maintain_pool(self):
        if self._join_exited_workers():
            self._repopulate_pool()

    def _setup_queues(self):
        from .queues import SimpleQueue
        self._inqueue = SimpleQueue()
        self._outqueue = SimpleQueue()
        self._quick_put = self._inqueue._writer.send
        self._quick_get = self._outqueue._reader.recv

    def apply(self, func, args = (), kwds = {}):
        return self.apply_async(func, args, kwds).get()

    def map(self, func, iterable, chunksize = None):
        return self.map_async(func, iterable, chunksize).get()

    def imap(self, func, iterable, chunksize = 1):
        if chunksize == 1:
            result = IMapIterator(self._cache)
            self._taskqueue.put((((result._job,
              i,
              func,
              (x,),
              {}) for i, x in enumerate(iterable)), result._set_length))
            return result
        else:
            task_batches = Pool._get_tasks(func, iterable, chunksize)
            result = IMapIterator(self._cache)
            self._taskqueue.put((((result._job,
              i,
              mapstar,
              (x,),
              {}) for i, x in enumerate(task_batches)), result._set_length))
            return (item for chunk in result for item in chunk)

    def imap_unordered(self, func, iterable, chunksize = 1):
        if chunksize == 1:
            result = IMapUnorderedIterator(self._cache)
            self._taskqueue.put((((result._job,
              i,
              func,
              (x,),
              {}) for i, x in enumerate(iterable)), result._set_length))
            return result
        else:
            task_batches = Pool._get_tasks(func, iterable, chunksize)
            result = IMapUnorderedIterator(self._cache)
            self._taskqueue.put((((result._job,
              i,
              mapstar,
              (x,),
              {}) for i, x in enumerate(task_batches)), result._set_length))
            return (item for chunk in result for item in chunk)

    def apply_async(self, func, args = (), kwds = {}, callback = None):
        result = ApplyResult(self._cache, callback)
        self._taskqueue.put(([(result._job,
           None,
           func,
           args,
           kwds)], None))
        return result

    def map_async(self, func, iterable, chunksize = None, callback = None):
        if not hasattr(iterable, '__len__'):
            iterable = list(iterable)
        if chunksize is None:
            chunksize, extra = divmod(len(iterable), len(self._pool) * 4)
            if extra:
                chunksize += 1
        if len(iterable) == 0:
            chunksize = 0
        task_batches = Pool._get_tasks(func, iterable, chunksize)
        result = MapResult(self._cache, chunksize, len(iterable), callback)
        self._taskqueue.put((((result._job,
          i,
          mapstar,
          (x,),
          {}) for i, x in enumerate(task_batches)), None))
        return result

    @staticmethod
    def _handle_workers(pool):
        thread = threading.current_thread()
        while thread._state == RUN or pool._cache and thread._state != TERMINATE:
            pool._maintain_pool()
            time.sleep(0.1)

        pool._taskqueue.put(None)
        debug('worker handler exiting')
        return

    @staticmethod
    def _handle_tasks(taskqueue, put, outqueue, pool, cache):
        thread = threading.current_thread()
        for taskseq, set_length in iter(taskqueue.get, None):
            task = None
            i = -1
            try:
                for i, task in enumerate(taskseq):
                    if thread._state:
                        debug('task handler found thread._state != RUN')
                        break
                    try:
                        put(task)
                    except Exception as e:
                        job, ind = task[:2]
                        try:
                            cache[job]._set(ind, (False, e))
                        except KeyError:
                            pass

                else:
                    if set_length:
                        debug('doing set_length()')
                        set_length(i + 1)
                    continue

                break
            except Exception as ex:
                job, ind = task[:2] if task else (0, 0)
                if job in cache:
                    cache[job]._set(ind + 1, (False, ex))
                if set_length:
                    debug('doing set_length()')
                    set_length(i + 1)
            finally:
                task = taskseq = job = None

        else:
            debug('task handler got sentinel')

        try:
            debug('task handler sending sentinel to result handler')
            outqueue.put(None)
            debug('task handler sending sentinel to workers')
            for p in pool:
                put(None)

        except IOError:
            debug('task handler got IOError when sending sentinels')

        debug('task handler exiting')
        return

    @staticmethod
    def _handle_results--- This code section failed: ---

0	LOAD_GLOBAL       'threading'
3	LOAD_ATTR         'current_thread'
6	CALL_FUNCTION_0   None
9	STORE_FAST        'thread'

12	SETUP_LOOP        '191'

15	SETUP_EXCEPT      '31'

18	LOAD_FAST         'get'
21	CALL_FUNCTION_0   None
24	STORE_FAST        'task'
27	POP_BLOCK         None
28	JUMP_FORWARD      '65'
31_0	COME_FROM         '15'

31	DUP_TOP           None
32	LOAD_GLOBAL       'IOError'
35	LOAD_GLOBAL       'EOFError'
38	BUILD_TUPLE_2     None
41	COMPARE_OP        'exception match'
44	POP_JUMP_IF_FALSE '64'
47	POP_TOP           None
48	POP_TOP           None
49	POP_TOP           None

50	LOAD_GLOBAL       'debug'
53	LOAD_CONST        'result handler got EOFError/IOError -- exiting'
56	CALL_FUNCTION_1   None
59	POP_TOP           None

60	LOAD_CONST        None
63	RETURN_VALUE      None
64	END_FINALLY       None
65_0	COME_FROM         '28'
65_1	COME_FROM         '64'

65	LOAD_FAST         'thread'
68	LOAD_ATTR         '_state'
71	POP_JUMP_IF_FALSE '88'

74	LOAD_GLOBAL       'debug'
77	LOAD_CONST        'result handler found thread._state=TERMINATE'
80	CALL_FUNCTION_1   None
83	POP_TOP           None

84	BREAK_LOOP        None
85	JUMP_FORWARD      '88'
88_0	COME_FROM         '85'

88	LOAD_FAST         'task'
91	LOAD_CONST        None
94	COMPARE_OP        'is'
97	POP_JUMP_IF_FALSE '114'

100	LOAD_GLOBAL       'debug'
103	LOAD_CONST        'result handler got sentinel'
106	CALL_FUNCTION_1   None
109	POP_TOP           None

110	BREAK_LOOP        None
111	JUMP_FORWARD      '114'
114_0	COME_FROM         '111'

114	LOAD_FAST         'task'
117	UNPACK_SEQUENCE_3 None
120	STORE_FAST        'job'
123	STORE_FAST        'i'
126	STORE_FAST        'obj'

129	SETUP_EXCEPT      '156'

132	LOAD_FAST         'cache'
135	LOAD_FAST         'job'
138	BINARY_SUBSCR     None
139	LOAD_ATTR         '_set'
142	LOAD_FAST         'i'
145	LOAD_FAST         'obj'
148	CALL_FUNCTION_2   None
151	POP_TOP           None
152	POP_BLOCK         None
153	JUMP_FORWARD      '173'
156_0	COME_FROM         '129'

156	DUP_TOP           None
157	LOAD_GLOBAL       'KeyError'
160	COMPARE_OP        'exception match'
163	POP_JUMP_IF_FALSE '172'
166	POP_TOP           None
167	POP_TOP           None
168	POP_TOP           None

169	JUMP_FORWARD      '173'
172	END_FINALLY       None
173_0	COME_FROM         '153'
173_1	COME_FROM         '172'

173	LOAD_CONST        None
176	DUP_TOP           None
177	STORE_FAST        'task'
180	DUP_TOP           None
181	STORE_FAST        'job'
184	STORE_FAST        'obj'
187	JUMP_BACK         '15'
190	POP_BLOCK         None
191_0	COME_FROM         '12'

191	SETUP_LOOP        '370'
194	LOAD_FAST         'cache'
197	POP_JUMP_IF_FALSE '369'
200	LOAD_FAST         'thread'
203	LOAD_ATTR         '_state'
206	LOAD_GLOBAL       'TERMINATE'
209	COMPARE_OP        '!='
212_0	COME_FROM         '197'
212	POP_JUMP_IF_FALSE '369'

215	SETUP_EXCEPT      '231'

218	LOAD_FAST         'get'
221	CALL_FUNCTION_0   None
224	STORE_FAST        'task'
227	POP_BLOCK         None
228	JUMP_FORWARD      '265'
231_0	COME_FROM         '215'

231	DUP_TOP           None
232	LOAD_GLOBAL       'IOError'
235	LOAD_GLOBAL       'EOFError'
238	BUILD_TUPLE_2     None
241	COMPARE_OP        'exception match'
244	POP_JUMP_IF_FALSE '264'
247	POP_TOP           None
248	POP_TOP           None
249	POP_TOP           None

250	LOAD_GLOBAL       'debug'
253	LOAD_CONST        'result handler got EOFError/IOError -- exiting'
256	CALL_FUNCTION_1   None
259	POP_TOP           None

260	LOAD_CONST        None
263	RETURN_VALUE      None
264	END_FINALLY       None
265_0	COME_FROM         '228'
265_1	COME_FROM         '264'

265	LOAD_FAST         'task'
268	LOAD_CONST        None
271	COMPARE_OP        'is'
274	POP_JUMP_IF_FALSE '293'

277	LOAD_GLOBAL       'debug'
280	LOAD_CONST        'result handler ignoring extra sentinel'
283	CALL_FUNCTION_1   None
286	POP_TOP           None

287	CONTINUE          '194'
290	JUMP_FORWARD      '293'
293_0	COME_FROM         '290'

293	LOAD_FAST         'task'
296	UNPACK_SEQUENCE_3 None
299	STORE_FAST        'job'
302	STORE_FAST        'i'
305	STORE_FAST        'obj'

308	SETUP_EXCEPT      '335'

311	LOAD_FAST         'cache'
314	LOAD_FAST         'job'
317	BINARY_SUBSCR     None
318	LOAD_ATTR         '_set'
321	LOAD_FAST         'i'
324	LOAD_FAST         'obj'
327	CALL_FUNCTION_2   None
330	POP_TOP           None
331	POP_BLOCK         None
332	JUMP_FORWARD      '352'
335_0	COME_FROM         '308'

335	DUP_TOP           None
336	LOAD_GLOBAL       'KeyError'
339	COMPARE_OP        'exception match'
342	POP_JUMP_IF_FALSE '351'
345	POP_TOP           None
346	POP_TOP           None
347	POP_TOP           None

348	JUMP_FORWARD      '352'
351	END_FINALLY       None
352_0	COME_FROM         '332'
352_1	COME_FROM         '351'

352	LOAD_CONST        None
355	DUP_TOP           None
356	STORE_FAST        'task'
359	DUP_TOP           None
360	STORE_FAST        'job'
363	STORE_FAST        'obj'
366	JUMP_BACK         '194'
369	POP_BLOCK         None
370_0	COME_FROM         '191'

370	LOAD_GLOBAL       'hasattr'
373	LOAD_FAST         'outqueue'
376	LOAD_CONST        '_reader'
379	CALL_FUNCTION_2   None
382	POP_JUMP_IF_FALSE '477'

385	LOAD_GLOBAL       'debug'
388	LOAD_CONST        'ensuring that outqueue is not full'
391	CALL_FUNCTION_1   None
394	POP_TOP           None

395	SETUP_EXCEPT      '451'

398	SETUP_LOOP        '447'
401	LOAD_GLOBAL       'range'
404	LOAD_CONST        10
407	CALL_FUNCTION_1   None
410	GET_ITER          None
411	FOR_ITER          '446'
414	STORE_FAST        'i'

417	LOAD_FAST         'outqueue'
420	LOAD_ATTR         '_reader'
423	LOAD_ATTR         'poll'
426	CALL_FUNCTION_0   None
429	POP_JUMP_IF_TRUE  '436'

432	BREAK_LOOP        None
433	JUMP_FORWARD      '436'
436_0	COME_FROM         '433'

436	LOAD_FAST         'get'
439	CALL_FUNCTION_0   None
442	POP_TOP           None
443	JUMP_BACK         '411'
446	POP_BLOCK         None
447_0	COME_FROM         '398'
447	POP_BLOCK         None
448	JUMP_ABSOLUTE     '477'
451_0	COME_FROM         '395'

451	DUP_TOP           None
452	LOAD_GLOBAL       'IOError'
455	LOAD_GLOBAL       'EOFError'
458	BUILD_TUPLE_2     None
461	COMPARE_OP        'exception match'
464	POP_JUMP_IF_FALSE '473'
467	POP_TOP           None
468	POP_TOP           None
469	POP_TOP           None

470	JUMP_ABSOLUTE     '477'
473	END_FINALLY       None
474_0	COME_FROM         '473'
474	JUMP_FORWARD      '477'
477_0	COME_FROM         '474'

477	LOAD_GLOBAL       'debug'
480	LOAD_CONST        'result handler exiting: len(cache)=%s, thread._state=%s'

483	LOAD_GLOBAL       'len'
486	LOAD_FAST         'cache'
489	CALL_FUNCTION_1   None
492	LOAD_FAST         'thread'
495	LOAD_ATTR         '_state'
498	CALL_FUNCTION_3   None
501	POP_TOP           None
502	LOAD_CONST        None
505	RETURN_VALUE      None

Syntax error at or near `POP_BLOCK' token at offset 190

    @staticmethod
    def _get_tasks--- This code section failed: ---

0	LOAD_GLOBAL       'iter'
3	LOAD_FAST         'it'
6	CALL_FUNCTION_1   None
9	STORE_FAST        'it'

12	SETUP_LOOP        '64'

15	LOAD_GLOBAL       'tuple'
18	LOAD_GLOBAL       'itertools'
21	LOAD_ATTR         'islice'
24	LOAD_FAST         'it'
27	LOAD_FAST         'size'
30	CALL_FUNCTION_2   None
33	CALL_FUNCTION_1   None
36	STORE_FAST        'x'

39	LOAD_FAST         'x'
42	POP_JUMP_IF_TRUE  '49'

45	LOAD_CONST        None
48	RETURN_END_IF     None

49	LOAD_FAST         'func'
52	LOAD_FAST         'x'
55	BUILD_TUPLE_2     None
58	YIELD_VALUE       None
59	POP_TOP           None
60	JUMP_BACK         '15'
63	POP_BLOCK         None
64_0	COME_FROM         '12'

Syntax error at or near `POP_BLOCK' token at offset 63

    def __reduce__(self):
        raise NotImplementedError('pool objects cannot be passed between processes or pickled')

    def close(self):
        debug('closing pool')
        if self._state == RUN:
            self._state = CLOSE
            self._worker_handler._state = CLOSE

    def terminate(self):
        debug('terminating pool')
        self._state = TERMINATE
        self._worker_handler._state = TERMINATE
        self._terminate()

    def join(self):
        debug('joining pool')
        self._worker_handler.join()
        self._task_handler.join()
        self._result_handler.join()
        for p in self._pool:
            p.join()

    @staticmethod
    def _help_stuff_finish(inqueue, task_handler, size):
        debug('removing tasks from inqueue until task handler finished')
        inqueue._rlock.acquire()
        while task_handler.is_alive() and inqueue._reader.poll():
            inqueue._reader.recv()
            time.sleep(0)

    @classmethod
    def _terminate_pool(cls, taskqueue, inqueue, outqueue, pool, worker_handler, task_handler, result_handler, cache):
        debug('finalizing pool')
        worker_handler._state = TERMINATE
        task_handler._state = TERMINATE
        debug('helping task handler/workers to finish')
        cls._help_stuff_finish(inqueue, task_handler, len(pool))
        result_handler._state = TERMINATE
        outqueue.put(None)
        debug('joining worker handler')
        if threading.current_thread() is not worker_handler:
            worker_handler.join(1e+100)
        if pool and hasattr(pool[0], 'terminate'):
            debug('terminating workers')
            for p in pool:
                if p.exitcode is None:
                    p.terminate()

        debug('joining task handler')
        if threading.current_thread() is not task_handler:
            task_handler.join(1e+100)
        debug('joining result handler')
        if threading.current_thread() is not result_handler:
            result_handler.join(1e+100)
        if pool and hasattr(pool[0], 'terminate'):
            debug('joining pool workers')
            for p in pool:
                if p.is_alive():
                    debug('cleaning up worker %d' % p.pid)
                    p.join()

        return


class ApplyResult(object):

    def __init__(self, cache, callback):
        self._cond = threading.Condition(threading.Lock())
        self._job = job_counter.next()
        self._cache = cache
        self._ready = False
        self._callback = callback
        cache[self._job] = self

    def ready(self):
        return self._ready

    def successful(self):
        return self._success

    def wait(self, timeout = None):
        self._cond.acquire()
        try:
            if not self._ready:
                self._cond.wait(timeout)
        finally:
            self._cond.release()

    def get(self, timeout = None):
        self.wait(timeout)
        if not self._ready:
            raise TimeoutError
        if self._success:
            return self._value
        raise self._value

    def _set(self, i, obj):
        self._success, self._value = obj
        if self._callback and self._success:
            self._callback(self._value)
        self._cond.acquire()
        try:
            self._ready = True
            self._cond.notify()
        finally:
            self._cond.release()

        del self._cache[self._job]


AsyncResult = ApplyResult

class MapResult(ApplyResult):

    def __init__(self, cache, chunksize, length, callback):
        ApplyResult.__init__(self, cache, callback)
        self._success = True
        self._value = [None] * length
        self._chunksize = chunksize
        if chunksize <= 0:
            self._number_left = 0
            self._ready = True
            del cache[self._job]
        else:
            self._number_left = length // chunksize + bool(length % chunksize)
        return

    def _set(self, i, success_result):
        success, result = success_result
        if success:
            self._value[i * self._chunksize:(i + 1) * self._chunksize] = result
            self._number_left -= 1
            if self._number_left == 0:
                if self._callback:
                    self._callback(self._value)
                del self._cache[self._job]
                self._cond.acquire()
                try:
                    self._ready = True
                    self._cond.notify()
                finally:
                    self._cond.release()

        else:
            self._success = False
            self._value = result
            del self._cache[self._job]
            self._cond.acquire()
            try:
                self._ready = True
                self._cond.notify()
            finally:
                self._cond.release()


class IMapIterator(object):

    def __init__(self, cache):
        self._cond = threading.Condition(threading.Lock())
        self._job = job_counter.next()
        self._cache = cache
        self._items = collections.deque()
        self._index = 0
        self._length = None
        self._unsorted = {}
        cache[self._job] = self
        return

    def __iter__(self):
        return self

    def next(self, timeout = None):
        self._cond.acquire()
        try:
            item = self._items.popleft()
        except IndexError:
            if self._index == self._length:
                raise StopIteration
            self._cond.wait(timeout)
            try:
                item = self._items.popleft()
            except IndexError:
                if self._index == self._length:
                    raise StopIteration
                raise TimeoutError

        finally:
            self._cond.release()

        success, value = item
        if success:
            return value
        raise value

    __next__ = next

    def _set(self, i, obj):
        self._cond.acquire()
        try:
            if self._index == i:
                self._items.append(obj)
                self._index += 1
                while self._index in self._unsorted:
                    obj = self._unsorted.pop(self._index)
                    self._items.append(obj)
                    self._index += 1

                self._cond.notify()
            else:
                self._unsorted[i] = obj
            if self._index == self._length:
                del self._cache[self._job]
        finally:
            self._cond.release()

    def _set_length(self, length):
        self._cond.acquire()
        try:
            self._length = length
            if self._index == self._length:
                self._cond.notify()
                del self._cache[self._job]
        finally:
            self._cond.release()


class IMapUnorderedIterator(IMapIterator):

    def _set(self, i, obj):
        self._cond.acquire()
        try:
            self._items.append(obj)
            self._index += 1
            self._cond.notify()
            if self._index == self._length:
                del self._cache[self._job]
        finally:
            self._cond.release()


class ThreadPool(Pool):
    from .dummy import Process

    def __init__(self, processes = None, initializer = None, initargs = ()):
        Pool.__init__(self, processes, initializer, initargs)

    def _setup_queues(self):
        self._inqueue = Queue.Queue()
        self._outqueue = Queue.Queue()
        self._quick_put = self._inqueue.put
        self._quick_get = self._outqueue.get

    @staticmethod
    def _help_stuff_finish(inqueue, task_handler, size):
        inqueue.not_empty.acquire()
        try:
            inqueue.queue.clear()
            inqueue.queue.extend([None] * size)
            inqueue.not_empty.notify_all()
        finally:
            inqueue.not_empty.release()

        return