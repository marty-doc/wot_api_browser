# Embedded file name: scripts/common/Lib/idlelib/run.py
import sys
import linecache
import time
import socket
import traceback
import thread
import threading
import Queue
from idlelib import CallTips
from idlelib import AutoComplete
from idlelib import RemoteDebugger
from idlelib import RemoteObjectBrowser
from idlelib import StackViewer
from idlelib import rpc
from idlelib import PyShell
from idlelib import IOBinding
import __main__
LOCALHOST = '127.0.0.1'
import warnings

def idle_showwarning_subproc(message, category, filename, lineno, file = None, line = None):
    if file is None:
        file = sys.stderr
    try:
        file.write(PyShell.idle_formatwarning(message, category, filename, lineno, line))
    except IOError:
        pass

    return


_warnings_showwarning = None

def capture_warnings(capture):
    global _warnings_showwarning
    if capture:
        if _warnings_showwarning is None:
            _warnings_showwarning = warnings.showwarning
            warnings.showwarning = idle_showwarning_subproc
    elif _warnings_showwarning is not None:
        warnings.showwarning = _warnings_showwarning
        _warnings_showwarning = None
    return


capture_warnings(True)
exit_now = False
quitting = False
interruptable = False

def main--- This code section failed: ---

0	LOAD_FAST         'del_exitfunc'
3	STORE_GLOBAL      'no_exitfunc'

6	SETUP_EXCEPT      '32'

9	LOAD_GLOBAL       'int'
12	LOAD_GLOBAL       'sys'
15	LOAD_ATTR         'argv'
18	LOAD_CONST        -1
21	BINARY_SUBSCR     None
22	CALL_FUNCTION_1   None
25	STORE_FAST        'port'
28	POP_BLOCK         None
29	JUMP_FORWARD      '53'
32_0	COME_FROM         '6'

32	POP_TOP           None
33	POP_TOP           None
34	POP_TOP           None

35	LOAD_GLOBAL       'sys'
38	LOAD_ATTR         'stderr'
41	DUP_TOP           None
42	LOAD_CONST        'IDLE Subprocess: no IP port passed in sys.argv.'
45	ROT_TWO           None
46	PRINT_ITEM_TO     None
47	PRINT_NEWLINE_TO  None

48	LOAD_CONST        None
51	RETURN_VALUE      None
52	END_FINALLY       None
53_0	COME_FROM         '29'
53_1	COME_FROM         '52'

53	LOAD_GLOBAL       'capture_warnings'
56	LOAD_GLOBAL       'True'
59	CALL_FUNCTION_1   None
62	POP_TOP           None

63	LOAD_CONST        ''
66	BUILD_LIST_1      None
69	LOAD_GLOBAL       'sys'
72	LOAD_ATTR         'argv'
75	STORE_SLICE+0     None

76	LOAD_GLOBAL       'threading'
79	LOAD_ATTR         'Thread'
82	LOAD_CONST        'target'
85	LOAD_GLOBAL       'manage_socket'
88	LOAD_CONST        'name'

91	LOAD_CONST        'SockThread'
94	LOAD_CONST        'args'

97	LOAD_GLOBAL       'LOCALHOST'
100	LOAD_FAST         'port'
103	BUILD_TUPLE_2     None
106	BUILD_TUPLE_1     None
109	CALL_FUNCTION_768 None
112	STORE_FAST        'sockthread'

115	LOAD_FAST         'sockthread'
118	LOAD_ATTR         'setDaemon'
121	LOAD_GLOBAL       'True'
124	CALL_FUNCTION_1   None
127	POP_TOP           None

128	LOAD_FAST         'sockthread'
131	LOAD_ATTR         'start'
134	CALL_FUNCTION_0   None
137	POP_TOP           None

138	SETUP_LOOP        '482'

141	SETUP_EXCEPT      '306'

144	LOAD_GLOBAL       'exit_now'
147	POP_JUMP_IF_FALSE '187'

150	SETUP_EXCEPT      '164'

153	LOAD_GLOBAL       'exit'
156	CALL_FUNCTION_0   None
159	POP_TOP           None
160	POP_BLOCK         None
161	JUMP_ABSOLUTE     '187'
164_0	COME_FROM         '150'

164	DUP_TOP           None
165	LOAD_GLOBAL       'KeyboardInterrupt'
168	COMPARE_OP        'exception match'
171	POP_JUMP_IF_FALSE '183'
174	POP_TOP           None
175	POP_TOP           None
176	POP_TOP           None

177	CONTINUE_LOOP     '141'
180	JUMP_ABSOLUTE     '187'
183	END_FINALLY       None
184_0	COME_FROM         '183'
184	JUMP_FORWARD      '187'
187_0	COME_FROM         '184'

187	SETUP_EXCEPT      '227'

190	LOAD_GLOBAL       'rpc'
193	LOAD_ATTR         'request_queue'
196	LOAD_ATTR         'get'
199	LOAD_CONST        'block'
202	LOAD_GLOBAL       'True'
205	LOAD_CONST        'timeout'
208	LOAD_CONST        0.05
211	CALL_FUNCTION_512 None
214	UNPACK_SEQUENCE_2 None
217	STORE_FAST        'seq'
220	STORE_FAST        'request'
223	POP_BLOCK         None
224	JUMP_FORWARD      '250'
227_0	COME_FROM         '187'

227	DUP_TOP           None
228	LOAD_GLOBAL       'Queue'
231	LOAD_ATTR         'Empty'
234	COMPARE_OP        'exception match'
237	POP_JUMP_IF_FALSE '249'
240	POP_TOP           None
241	POP_TOP           None
242	POP_TOP           None

243	CONTINUE_LOOP     '141'
246	JUMP_FORWARD      '250'
249	END_FINALLY       None
250_0	COME_FROM         '224'
250_1	COME_FROM         '249'

250	LOAD_FAST         'request'
253	UNPACK_SEQUENCE_3 None
256	STORE_FAST        'method'
259	STORE_FAST        'args'
262	STORE_FAST        'kwargs'

265	LOAD_FAST         'method'
268	LOAD_FAST         'args'
271	LOAD_FAST         'kwargs'
274	CALL_FUNCTION_VAR_KW_0 None
277	STORE_FAST        'ret'

280	LOAD_GLOBAL       'rpc'
283	LOAD_ATTR         'response_queue'
286	LOAD_ATTR         'put'
289	LOAD_FAST         'seq'
292	LOAD_FAST         'ret'
295	BUILD_TUPLE_2     None
298	CALL_FUNCTION_1   None
301	POP_TOP           None
302	POP_BLOCK         None
303	JUMP_BACK         '141'
306_0	COME_FROM         '141'

306	DUP_TOP           None
307	LOAD_GLOBAL       'KeyboardInterrupt'
310	COMPARE_OP        'exception match'
313	POP_JUMP_IF_FALSE '340'
316	POP_TOP           None
317	POP_TOP           None
318	POP_TOP           None

319	LOAD_GLOBAL       'quitting'
322	POP_JUMP_IF_FALSE '141'

325	LOAD_GLOBAL       'True'
328	STORE_GLOBAL      'exit_now'
331	JUMP_BACK         '141'

334	CONTINUE          '141'
337	JUMP_BACK         '141'

340	DUP_TOP           None
341	LOAD_GLOBAL       'SystemExit'
344	COMPARE_OP        'exception match'
347	POP_JUMP_IF_FALSE '369'
350	POP_TOP           None
351	POP_TOP           None
352	POP_TOP           None

353	LOAD_GLOBAL       'capture_warnings'
356	LOAD_GLOBAL       'False'
359	CALL_FUNCTION_1   None
362	POP_TOP           None

363	RAISE_VARARGS_0   None
366	JUMP_BACK         '141'

369	POP_TOP           None
370	POP_TOP           None
371	POP_TOP           None

372	LOAD_GLOBAL       'sys'
375	LOAD_ATTR         'exc_info'
378	CALL_FUNCTION_0   None
381	UNPACK_SEQUENCE_3 None
384	STORE_FAST        'type'
387	STORE_FAST        'value'
390	STORE_FAST        'tb'

393	SETUP_EXCEPT      '429'

396	LOAD_GLOBAL       'print_exception'
399	CALL_FUNCTION_0   None
402	POP_TOP           None

403	LOAD_GLOBAL       'rpc'
406	LOAD_ATTR         'response_queue'
409	LOAD_ATTR         'put'
412	LOAD_FAST         'seq'
415	LOAD_CONST        None
418	BUILD_TUPLE_2     None
421	CALL_FUNCTION_1   None
424	POP_TOP           None
425	POP_BLOCK         None
426	JUMP_BACK         '141'
429_0	COME_FROM         '393'

429	POP_TOP           None
430	POP_TOP           None
431	POP_TOP           None

432	LOAD_GLOBAL       'traceback'
435	LOAD_ATTR         'print_exception'
438	LOAD_FAST         'type'
441	LOAD_FAST         'value'
444	LOAD_FAST         'tb'
447	LOAD_CONST        'file'
450	LOAD_GLOBAL       'sys'
453	LOAD_ATTR         '__stderr__'
456	CALL_FUNCTION_259 None
459	POP_TOP           None

460	LOAD_GLOBAL       'exit'
463	CALL_FUNCTION_0   None
466	POP_TOP           None
467	JUMP_ABSOLUTE     '478'
470	END_FINALLY       None

471	CONTINUE          '141'
474_0	COME_FROM         '470'
474	JUMP_BACK         '141'
477	END_FINALLY       None
478_0	COME_FROM         '477'
478	JUMP_BACK         '141'
481	POP_BLOCK         None
482_0	COME_FROM         '138'
482	LOAD_CONST        None
485	RETURN_VALUE      None

Syntax error at or near `POP_BLOCK' token at offset 481


def manage_socket(address):
    global exit_now
    for i in range(3):
        time.sleep(i)
        try:
            server = MyRPCServer(address, MyHandler)
            break
        except socket.error as err:
            print >> sys.__stderr__, 'IDLE Subprocess: socket error: ' + err.args[1] + ', retrying....'

    else:
        print >> sys.__stderr__, 'IDLE Subprocess: Connection to IDLE GUI failed, exiting.'
        show_socket_error(err, address)
        exit_now = True
        return

    server.handle_request()


def show_socket_error(err, address):
    import Tkinter
    import tkMessageBox
    root = Tkinter.Tk()
    fix_scaling(root)
    root.withdraw()
    if err.args[0] == 61:
        msg = "IDLE's subprocess can't connect to %s:%d.  This may be due to your personal firewall configuration.  It is safe to allow this internal connection because no data is visible on external ports." % address
        tkMessageBox.showerror('IDLE Subprocess Error', msg, parent=root)
    else:
        tkMessageBox.showerror('IDLE Subprocess Error', 'Socket Error: %s' % err.args[1], parent=root)
    root.destroy()


def print_exception():
    import linecache
    linecache.checkcache()
    flush_stdout()
    efile = sys.stderr
    typ, val, tb = excinfo = sys.exc_info()
    sys.last_type, sys.last_value, sys.last_traceback = excinfo
    tbe = traceback.extract_tb(tb)
    print >> efile, '\nTraceback (most recent call last):'
    exclude = ('run.py', 'rpc.py', 'threading.py', 'Queue.py', 'RemoteDebugger.py', 'bdb.py')
    cleanup_traceback(tbe, exclude)
    traceback.print_list(tbe, file=efile)
    lines = traceback.format_exception_only(typ, val)
    for line in lines:
        print >> efile, line,


def cleanup_traceback(tb, exclude):
    orig_tb = tb[:]
    while tb:
        for rpcfile in exclude:
            if tb[0][0].count(rpcfile):
                break
        else:
            break

        del tb[0]

    while tb:
        for rpcfile in exclude:
            if tb[-1][0].count(rpcfile):
                break
        else:
            break

        del tb[-1]

    if len(tb) == 0:
        tb[:] = orig_tb[:]
        print >> sys.stderr, '** IDLE Internal Exception: '
    rpchandler = rpc.objecttable['exec'].rpchandler
    for i in range(len(tb)):
        fn, ln, nm, line = tb[i]
        if nm == '?':
            nm = '-toplevel-'
        if fn.startswith('<pyshell#') and IOBinding.encoding != 'utf-8':
            ln -= 1
        if not line and fn.startswith('<pyshell#'):
            line = rpchandler.remotecall('linecache', 'getline', (fn, ln), {})
        tb[i] = (fn,
         ln,
         nm,
         line)


def flush_stdout():
    try:
        if sys.stdout.softspace:
            sys.stdout.softspace = 0
            sys.stdout.write('\n')
    except (AttributeError, EOFError):
        pass


def exit():
    if no_exitfunc:
        try:
            del sys.exitfunc
        except AttributeError:
            pass

    capture_warnings(False)
    sys.exit(0)


def fix_scaling(root):
    import tkFont
    scaling = float(root.tk.call('tk', 'scaling'))
    if scaling > 1.4:
        for name in tkFont.names(root):
            font = tkFont.Font(root=root, name=name, exists=True)
            size = int(font['size'])
            if size < 0:
                font['size'] = int(round(-0.75 * size))


class MyRPCServer(rpc.RPCServer):

    def handle_error(self, request, client_address):
        global quitting
        global exit_now
        try:
            raise
        except SystemExit:
            raise
        except EOFError:
            exit_now = True
            thread.interrupt_main()
        except:
            erf = sys.__stderr__
            print >> erf, '\n' + '-' * 40
            print >> erf, 'Unhandled server exception!'
            print >> erf, 'Thread: %s' % threading.currentThread().getName()
            print >> erf, 'Client Address: ', client_address
            print >> erf, 'Request: ', repr(request)
            traceback.print_exc(file=erf)
            print >> erf, '\n*** Unrecoverable, server exiting!'
            print >> erf, '-' * 40
            quitting = True
            thread.interrupt_main()


class MyHandler(rpc.RPCHandler):

    def handle(self):
        executive = Executive(self)
        self.register('exec', executive)
        self.console = self.get_remote_proxy('console')
        sys.stdin = PyShell.PseudoInputFile(self.console, 'stdin', IOBinding.encoding)
        sys.stdout = PyShell.PseudoOutputFile(self.console, 'stdout', IOBinding.encoding)
        sys.stderr = PyShell.PseudoOutputFile(self.console, 'stderr', IOBinding.encoding)
        self._keep_stdin = sys.stdin
        self.interp = self.get_remote_proxy('interp')
        rpc.RPCHandler.getresponse(self, myseq=None, wait=0.05)
        return

    def exithook(self):
        time.sleep(10)

    def EOFhook(self):
        global quitting
        quitting = True
        thread.interrupt_main()

    def decode_interrupthook(self):
        global quitting
        quitting = True
        thread.interrupt_main()


class Executive(object):

    def __init__(self, rpchandler):
        self.rpchandler = rpchandler
        self.locals = __main__.__dict__
        self.calltip = CallTips.CallTips()
        self.autocomplete = AutoComplete.AutoComplete()

    def runcode(self, code):
        global interruptable
        try:
            self.usr_exc_info = None
            interruptable = True
            try:
                exec code in self.locals
            finally:
                interruptable = False

        except SystemExit:
            pass
        except:
            self.usr_exc_info = sys.exc_info()
            if quitting:
                exit()
            print_exception()
            jit = self.rpchandler.console.getvar('<<toggle-jit-stack-viewer>>')
            if jit:
                self.rpchandler.interp.open_remote_stack_viewer()
        else:
            flush_stdout()

        return

    def interrupt_the_server(self):
        if interruptable:
            thread.interrupt_main()

    def start_the_debugger(self, gui_adap_oid):
        return RemoteDebugger.start_debugger(self.rpchandler, gui_adap_oid)

    def stop_the_debugger(self, idb_adap_oid):
        self.rpchandler.unregister(idb_adap_oid)

    def get_the_calltip(self, name):
        return self.calltip.fetch_tip(name)

    def get_the_completion_list(self, what, mode):
        return self.autocomplete.fetch_completions(what, mode)

    def stackviewer(self, flist_oid = None):
        if self.usr_exc_info:
            typ, val, tb = self.usr_exc_info
        else:
            return
        flist = None
        if flist_oid is not None:
            flist = self.rpchandler.get_remote_proxy(flist_oid)
        while tb and tb.tb_frame.f_globals['__name__'] in ('rpc', 'run'):
            tb = tb.tb_next

        sys.last_type = typ
        sys.last_value = val
        item = StackViewer.StackTreeItem(flist, tb)
        return RemoteObjectBrowser.remote_object_tree_item(item)


capture_warnings(False)