# Embedded file name: scripts/common/Lib/imaplib.py
__version__ = '2.58'
import binascii, errno, random, re, socket, subprocess, sys, time
__all__ = ['IMAP4',
 'IMAP4_stream',
 'Internaldate2tuple',
 'Int2AP',
 'ParseFlags',
 'Time2Internaldate']
CRLF = '\r\n'
Debug = 0
IMAP4_PORT = 143
IMAP4_SSL_PORT = 993
AllowedVersions = ('IMAP4REV1', 'IMAP4')
_MAXLINE = 1000000
Commands = {'APPEND': ('AUTH', 'SELECTED'),
 'AUTHENTICATE': ('NONAUTH',),
 'CAPABILITY': ('NONAUTH',
                'AUTH',
                'SELECTED',
                'LOGOUT'),
 'CHECK': ('SELECTED',),
 'CLOSE': ('SELECTED',),
 'COPY': ('SELECTED',),
 'CREATE': ('AUTH', 'SELECTED'),
 'DELETE': ('AUTH', 'SELECTED'),
 'DELETEACL': ('AUTH', 'SELECTED'),
 'EXAMINE': ('AUTH', 'SELECTED'),
 'EXPUNGE': ('SELECTED',),
 'FETCH': ('SELECTED',),
 'GETACL': ('AUTH', 'SELECTED'),
 'GETANNOTATION': ('AUTH', 'SELECTED'),
 'GETQUOTA': ('AUTH', 'SELECTED'),
 'GETQUOTAROOT': ('AUTH', 'SELECTED'),
 'MYRIGHTS': ('AUTH', 'SELECTED'),
 'LIST': ('AUTH', 'SELECTED'),
 'LOGIN': ('NONAUTH',),
 'LOGOUT': ('NONAUTH',
            'AUTH',
            'SELECTED',
            'LOGOUT'),
 'LSUB': ('AUTH', 'SELECTED'),
 'MOVE': ('SELECTED',),
 'NAMESPACE': ('AUTH', 'SELECTED'),
 'NOOP': ('NONAUTH',
          'AUTH',
          'SELECTED',
          'LOGOUT'),
 'PARTIAL': ('SELECTED',),
 'PROXYAUTH': ('AUTH',),
 'RENAME': ('AUTH', 'SELECTED'),
 'SEARCH': ('SELECTED',),
 'SELECT': ('AUTH', 'SELECTED'),
 'SETACL': ('AUTH', 'SELECTED'),
 'SETANNOTATION': ('AUTH', 'SELECTED'),
 'SETQUOTA': ('AUTH', 'SELECTED'),
 'SORT': ('SELECTED',),
 'STATUS': ('AUTH', 'SELECTED'),
 'STORE': ('SELECTED',),
 'SUBSCRIBE': ('AUTH', 'SELECTED'),
 'THREAD': ('SELECTED',),
 'UID': ('SELECTED',),
 'UNSUBSCRIBE': ('AUTH', 'SELECTED')}
Continuation = re.compile('\\+( (?P<data>.*))?')
Flags = re.compile('.*FLAGS \\((?P<flags>[^\\)]*)\\)')
InternalDate = re.compile('.*INTERNALDATE "(?P<day>[ 0123][0-9])-(?P<mon>[A-Z][a-z][a-z])-(?P<year>[0-9][0-9][0-9][0-9]) (?P<hour>[0-9][0-9]):(?P<min>[0-9][0-9]):(?P<sec>[0-9][0-9]) (?P<zonen>[-+])(?P<zoneh>[0-9][0-9])(?P<zonem>[0-9][0-9])"')
Literal = re.compile('.*{(?P<size>\\d+)}$')
MapCRLF = re.compile('\\r\\n|\\r|\\n')
Response_code = re.compile('\\[(?P<type>[A-Z-]+)( (?P<data>[^\\]]*))?\\]')
Untagged_response = re.compile('\\* (?P<type>[A-Z-]+)( (?P<data>.*))?')
Untagged_status = re.compile('\\* (?P<data>\\d+) (?P<type>[A-Z-]+)( (?P<data2>.*))?')

class IMAP4():

    class error(Exception):
        pass

    class abort(error):
        pass

    class readonly(abort):
        pass

    mustquote = re.compile("[^\\w!#$%&'*+,.:;<=>?^`|~-]")

    def __init__(self, host = '', port = IMAP4_PORT):
        self.debug = Debug
        self.state = 'LOGOUT'
        self.literal = None
        self.tagged_commands = {}
        self.untagged_responses = {}
        self.continuation_response = ''
        self.is_readonly = False
        self.tagnum = 0
        self.open(host, port)
        self.tagpre = Int2AP(random.randint(4096, 65535))
        self.tagre = re.compile('(?P<tag>' + self.tagpre + '\\d+) (?P<type>[A-Z]+) (?P<data>.*)')
        self.welcome = self._get_response()
        if 'PREAUTH' in self.untagged_responses:
            self.state = 'AUTH'
        elif 'OK' in self.untagged_responses:
            self.state = 'NONAUTH'
        else:
            raise self.error(self.welcome)
        typ, dat = self.capability()
        if dat == [None]:
            raise self.error('no CAPABILITY response from server')
        self.capabilities = tuple(dat[-1].upper().split())
        for version in AllowedVersions:
            if version not in self.capabilities:
                continue
            self.PROTOCOL_VERSION = version
            return

        raise self.error('server not IMAP4 compliant')
        return

    def __getattr__(self, attr):
        if attr in Commands:
            return getattr(self, attr.lower())
        raise AttributeError("Unknown IMAP4 command: '%s'" % attr)

    def open(self, host = '', port = IMAP4_PORT):
        self.host = host
        self.port = port
        self.sock = socket.create_connection((host, port))
        self.file = self.sock.makefile('rb')

    def read(self, size):
        return self.file.read(size)

    def readline(self):
        line = self.file.readline(_MAXLINE + 1)
        if len(line) > _MAXLINE:
            raise self.error('got more than %d bytes' % _MAXLINE)
        return line

    def send(self, data):
        self.sock.sendall(data)

    def shutdown(self):
        self.file.close()
        try:
            self.sock.shutdown(socket.SHUT_RDWR)
        except socket.error as e:
            if e.errno not in (errno.ENOTCONN, 10022):
                raise
        finally:
            self.sock.close()

    def socket(self):
        return self.sock

    def recent(self):
        name = 'RECENT'
        typ, dat = self._untagged_response('OK', [None], name)
        if dat[-1]:
            return (typ, dat)
        else:
            typ, dat = self.noop()
            return self._untagged_response(typ, dat, name)

    def response(self, code):
        return self._untagged_response(code, [None], code.upper())

    def append(self, mailbox, flags, date_time, message):
        name = 'APPEND'
        if not mailbox:
            mailbox = 'INBOX'
        if flags:
            if (flags[0], flags[-1]) != ('(', ')'):
                flags = '(%s)' % flags
        else:
            flags = None
        if date_time:
            date_time = Time2Internaldate(date_time)
        else:
            date_time = None
        self.literal = MapCRLF.sub(CRLF, message)
        return self._simple_command(name, mailbox, flags, date_time)

    def authenticate(self, mechanism, authobject):
        mech = mechanism.upper()
        self.literal = _Authenticator(authobject).process
        typ, dat = self._simple_command('AUTHENTICATE', mech)
        if typ != 'OK':
            raise self.error(dat[-1])
        self.state = 'AUTH'
        return (typ, dat)

    def capability(self):
        name = 'CAPABILITY'
        typ, dat = self._simple_command(name)
        return self._untagged_response(typ, dat, name)

    def check(self):
        return self._simple_command('CHECK')

    def close(self):
        try:
            typ, dat = self._simple_command('CLOSE')
        finally:
            self.state = 'AUTH'

        return (typ, dat)

    def copy(self, message_set, new_mailbox):
        return self._simple_command('COPY', message_set, new_mailbox)

    def create(self, mailbox):
        return self._simple_command('CREATE', mailbox)

    def delete(self, mailbox):
        return self._simple_command('DELETE', mailbox)

    def deleteacl(self, mailbox, who):
        return self._simple_command('DELETEACL', mailbox, who)

    def expunge(self):
        name = 'EXPUNGE'
        typ, dat = self._simple_command(name)
        return self._untagged_response(typ, dat, name)

    def fetch(self, message_set, message_parts):
        name = 'FETCH'
        typ, dat = self._simple_command(name, message_set, message_parts)
        return self._untagged_response(typ, dat, name)

    def getacl(self, mailbox):
        typ, dat = self._simple_command('GETACL', mailbox)
        return self._untagged_response(typ, dat, 'ACL')

    def getannotation(self, mailbox, entry, attribute):
        typ, dat = self._simple_command('GETANNOTATION', mailbox, entry, attribute)
        return self._untagged_response(typ, dat, 'ANNOTATION')

    def getquota(self, root):
        typ, dat = self._simple_command('GETQUOTA', root)
        return self._untagged_response(typ, dat, 'QUOTA')

    def getquotaroot(self, mailbox):
        typ, dat = self._simple_command('GETQUOTAROOT', mailbox)
        typ, quota = self._untagged_response(typ, dat, 'QUOTA')
        typ, quotaroot = self._untagged_response(typ, dat, 'QUOTAROOT')
        return (typ, [quotaroot, quota])

    def list(self, directory = '""', pattern = '*'):
        name = 'LIST'
        typ, dat = self._simple_command(name, directory, pattern)
        return self._untagged_response(typ, dat, name)

    def login(self, user, password):
        typ, dat = self._simple_command('LOGIN', user, self._quote(password))
        if typ != 'OK':
            raise self.error(dat[-1])
        self.state = 'AUTH'
        return (typ, dat)

    def login_cram_md5(self, user, password):
        self.user, self.password = user, password
        return self.authenticate('CRAM-MD5', self._CRAM_MD5_AUTH)

    def _CRAM_MD5_AUTH(self, challenge):
        import hmac
        return self.user + ' ' + hmac.HMAC(self.password, challenge).hexdigest()

    def logout(self):
        self.state = 'LOGOUT'
        try:
            typ, dat = self._simple_command('LOGOUT')
        except:
            typ, dat = 'NO', ['%s: %s' % sys.exc_info()[:2]]

        self.shutdown()
        if 'BYE' in self.untagged_responses:
            return ('BYE', self.untagged_responses['BYE'])
        return (typ, dat)

    def lsub(self, directory = '""', pattern = '*'):
        name = 'LSUB'
        typ, dat = self._simple_command(name, directory, pattern)
        return self._untagged_response(typ, dat, name)

    def myrights(self, mailbox):
        typ, dat = self._simple_command('MYRIGHTS', mailbox)
        return self._untagged_response(typ, dat, 'MYRIGHTS')

    def namespace(self):
        name = 'NAMESPACE'
        typ, dat = self._simple_command(name)
        return self._untagged_response(typ, dat, name)

    def noop(self):
        return self._simple_command('NOOP')

    def partial(self, message_num, message_part, start, length):
        name = 'PARTIAL'
        typ, dat = self._simple_command(name, message_num, message_part, start, length)
        return self._untagged_response(typ, dat, 'FETCH')

    def proxyauth(self, user):
        name = 'PROXYAUTH'
        return self._simple_command('PROXYAUTH', user)

    def rename(self, oldmailbox, newmailbox):
        return self._simple_command('RENAME', oldmailbox, newmailbox)

    def search(self, charset, *criteria):
        name = 'SEARCH'
        if charset:
            typ, dat = self._simple_command(name, 'CHARSET', charset, *criteria)
        else:
            typ, dat = self._simple_command(name, *criteria)
        return self._untagged_response(typ, dat, name)

    def select(self, mailbox = 'INBOX', readonly = False):
        self.untagged_responses = {}
        self.is_readonly = readonly
        if readonly:
            name = 'EXAMINE'
        else:
            name = 'SELECT'
        typ, dat = self._simple_command(name, mailbox)
        if typ != 'OK':
            self.state = 'AUTH'
            return (typ, dat)
        else:
            self.state = 'SELECTED'
            if 'READ-ONLY' in self.untagged_responses and not readonly:
                raise self.readonly('%s is not writable' % mailbox)
            return (typ, self.untagged_responses.get('EXISTS', [None]))

    def setacl(self, mailbox, who, what):
        return self._simple_command('SETACL', mailbox, who, what)

    def setannotation(self, *args):
        typ, dat = self._simple_command('SETANNOTATION', *args)
        return self._untagged_response(typ, dat, 'ANNOTATION')

    def setquota(self, root, limits):
        typ, dat = self._simple_command('SETQUOTA', root, limits)
        return self._untagged_response(typ, dat, 'QUOTA')

    def sort(self, sort_criteria, charset, *search_criteria):
        name = 'SORT'
        if (sort_criteria[0], sort_criteria[-1]) != ('(', ')'):
            sort_criteria = '(%s)' % sort_criteria
        typ, dat = self._simple_command(name, sort_criteria, charset, *search_criteria)
        return self._untagged_response(typ, dat, name)

    def status(self, mailbox, names):
        name = 'STATUS'
        typ, dat = self._simple_command(name, mailbox, names)
        return self._untagged_response(typ, dat, name)

    def store(self, message_set, command, flags):
        if (flags[0], flags[-1]) != ('(', ')'):
            flags = '(%s)' % flags
        typ, dat = self._simple_command('STORE', message_set, command, flags)
        return self._untagged_response(typ, dat, 'FETCH')

    def subscribe(self, mailbox):
        return self._simple_command('SUBSCRIBE', mailbox)

    def thread(self, threading_algorithm, charset, *search_criteria):
        name = 'THREAD'
        typ, dat = self._simple_command(name, threading_algorithm, charset, *search_criteria)
        return self._untagged_response(typ, dat, name)

    def uid(self, command, *args):
        command = command.upper()
        if command not in Commands:
            raise self.error('Unknown IMAP4 UID command: %s' % command)
        if self.state not in Commands[command]:
            raise self.error('command %s illegal in state %s, only allowed in states %s' % (command, self.state, ', '.join(Commands[command])))
        name = 'UID'
        typ, dat = self._simple_command(name, command, *args)
        if command in ('SEARCH', 'SORT', 'THREAD'):
            name = command
        else:
            name = 'FETCH'
        return self._untagged_response(typ, dat, name)

    def unsubscribe(self, mailbox):
        return self._simple_command('UNSUBSCRIBE', mailbox)

    def xatom(self, name, *args):
        name = name.upper()
        if name not in Commands:
            Commands[name] = (self.state,)
        return self._simple_command(name, *args)

    def _append_untagged(self, typ, dat):
        if dat is None:
            dat = ''
        ur = self.untagged_responses
        if typ in ur:
            ur[typ].append(dat)
        else:
            ur[typ] = [dat]
        return

    def _check_bye(self):
        bye = self.untagged_responses.get('BYE')
        if bye:
            raise self.abort(bye[-1])

    def _command--- This code section failed: ---

0	LOAD_FAST         'self'
3	LOAD_ATTR         'state'
6	LOAD_GLOBAL       'Commands'
9	LOAD_FAST         'name'
12	BINARY_SUBSCR     None
13	COMPARE_OP        'not in'
16	POP_JUMP_IF_FALSE '75'

19	LOAD_CONST        None
22	LOAD_FAST         'self'
25	STORE_ATTR        'literal'

28	LOAD_FAST         'self'
31	LOAD_ATTR         'error'
34	LOAD_CONST        'command %s illegal in state %s, only allowed in states %s'

37	LOAD_FAST         'name'
40	LOAD_FAST         'self'
43	LOAD_ATTR         'state'

46	LOAD_CONST        ', '
49	LOAD_ATTR         'join'
52	LOAD_GLOBAL       'Commands'
55	LOAD_FAST         'name'
58	BINARY_SUBSCR     None
59	CALL_FUNCTION_1   None
62	BUILD_TUPLE_3     None
65	BINARY_MODULO     None
66	CALL_FUNCTION_1   None
69	RAISE_VARARGS_1   None
72	JUMP_FORWARD      '75'
75_0	COME_FROM         '72'

75	SETUP_LOOP        '120'
78	LOAD_CONST        ('OK', 'NO', 'BAD')
81	GET_ITER          None
82	FOR_ITER          '119'
85	STORE_FAST        'typ'

88	LOAD_FAST         'typ'
91	LOAD_FAST         'self'
94	LOAD_ATTR         'untagged_responses'
97	COMPARE_OP        'in'
100	POP_JUMP_IF_FALSE '82'

103	LOAD_FAST         'self'
106	LOAD_ATTR         'untagged_responses'
109	LOAD_FAST         'typ'
112	DELETE_SUBSCR     None
113	JUMP_BACK         '82'
116	JUMP_BACK         '82'
119	POP_BLOCK         None
120_0	COME_FROM         '75'

120	LOAD_CONST        'READ-ONLY'
123	LOAD_FAST         'self'
126	LOAD_ATTR         'untagged_responses'
129	COMPARE_OP        'in'
132	POP_JUMP_IF_FALSE '163'

135	LOAD_FAST         'self'
138	LOAD_ATTR         'is_readonly'
141	UNARY_NOT         None
142_0	COME_FROM         '132'
142	POP_JUMP_IF_FALSE '163'

145	LOAD_FAST         'self'
148	LOAD_ATTR         'readonly'
151	LOAD_CONST        'mailbox status changed to READ-ONLY'
154	CALL_FUNCTION_1   None
157	RAISE_VARARGS_1   None
160	JUMP_FORWARD      '163'
163_0	COME_FROM         '160'

163	LOAD_FAST         'self'
166	LOAD_ATTR         '_new_tag'
169	CALL_FUNCTION_0   None
172	STORE_FAST        'tag'

175	LOAD_CONST        '%s %s'
178	LOAD_FAST         'tag'
181	LOAD_FAST         'name'
184	BUILD_TUPLE_2     None
187	BINARY_MODULO     None
188	STORE_FAST        'data'

191	SETUP_LOOP        '251'
194	LOAD_FAST         'args'
197	GET_ITER          None
198	FOR_ITER          '250'
201	STORE_FAST        'arg'

204	LOAD_FAST         'arg'
207	LOAD_CONST        None
210	COMPARE_OP        'is'
213	POP_JUMP_IF_FALSE '222'
216	CONTINUE          '198'
219	JUMP_FORWARD      '222'
222_0	COME_FROM         '219'

222	LOAD_CONST        '%s %s'
225	LOAD_FAST         'data'
228	LOAD_FAST         'self'
231	LOAD_ATTR         '_checkquote'
234	LOAD_FAST         'arg'
237	CALL_FUNCTION_1   None
240	BUILD_TUPLE_2     None
243	BINARY_MODULO     None
244	STORE_FAST        'data'
247	JUMP_BACK         '198'
250	POP_BLOCK         None
251_0	COME_FROM         '191'

251	LOAD_FAST         'self'
254	LOAD_ATTR         'literal'
257	STORE_FAST        'literal'

260	LOAD_FAST         'literal'
263	LOAD_CONST        None
266	COMPARE_OP        'is not'
269	POP_JUMP_IF_FALSE '348'

272	LOAD_CONST        None
275	LOAD_FAST         'self'
278	STORE_ATTR        'literal'

281	LOAD_GLOBAL       'type'
284	LOAD_FAST         'literal'
287	CALL_FUNCTION_1   None
290	LOAD_GLOBAL       'type'
293	LOAD_FAST         'self'
296	LOAD_ATTR         '_command'
299	CALL_FUNCTION_1   None
302	COMPARE_OP        'is'
305	POP_JUMP_IF_FALSE '317'

308	LOAD_FAST         'literal'
311	STORE_FAST        'literator'
314	JUMP_ABSOLUTE     '348'

317	LOAD_CONST        None
320	STORE_FAST        'literator'

323	LOAD_CONST        '%s {%s}'
326	LOAD_FAST         'data'
329	LOAD_GLOBAL       'len'
332	LOAD_FAST         'literal'
335	CALL_FUNCTION_1   None
338	BUILD_TUPLE_2     None
341	BINARY_MODULO     None
342	STORE_FAST        'data'
345	JUMP_FORWARD      '348'
348_0	COME_FROM         '345'

348	SETUP_EXCEPT      '378'

351	LOAD_FAST         'self'
354	LOAD_ATTR         'send'
357	LOAD_CONST        '%s%s'
360	LOAD_FAST         'data'
363	LOAD_GLOBAL       'CRLF'
366	BUILD_TUPLE_2     None
369	BINARY_MODULO     None
370	CALL_FUNCTION_1   None
373	POP_TOP           None
374	POP_BLOCK         None
375	JUMP_FORWARD      '425'
378_0	COME_FROM         '348'

378	DUP_TOP           None
379	LOAD_GLOBAL       'socket'
382	LOAD_ATTR         'error'
385	LOAD_GLOBAL       'OSError'
388	BUILD_TUPLE_2     None
391	COMPARE_OP        'exception match'
394	POP_JUMP_IF_FALSE '424'
397	POP_TOP           None
398	STORE_FAST        'val'
401	POP_TOP           None

402	LOAD_FAST         'self'
405	LOAD_ATTR         'abort'
408	LOAD_CONST        'socket error: %s'
411	LOAD_FAST         'val'
414	BINARY_MODULO     None
415	CALL_FUNCTION_1   None
418	RAISE_VARARGS_1   None
421	JUMP_FORWARD      '425'
424	END_FINALLY       None
425_0	COME_FROM         '375'
425_1	COME_FROM         '424'

425	LOAD_FAST         'literal'
428	LOAD_CONST        None
431	COMPARE_OP        'is'
434	POP_JUMP_IF_FALSE '441'

437	LOAD_FAST         'tag'
440	RETURN_END_IF     None

441	SETUP_LOOP        '598'

444	SETUP_LOOP        '480'
447	LOAD_FAST         'self'
450	LOAD_ATTR         '_get_response'
453	CALL_FUNCTION_0   None
456	POP_JUMP_IF_FALSE '479'

459	LOAD_FAST         'self'
462	LOAD_ATTR         'tagged_commands'
465	LOAD_FAST         'tag'
468	BINARY_SUBSCR     None
469	POP_JUMP_IF_FALSE '447'

472	LOAD_FAST         'tag'
475	RETURN_END_IF     None
476	JUMP_BACK         '447'
479	POP_BLOCK         None
480_0	COME_FROM         '444'

480	LOAD_FAST         'literator'
483	POP_JUMP_IF_FALSE '504'

486	LOAD_FAST         'literator'
489	LOAD_FAST         'self'
492	LOAD_ATTR         'continuation_response'
495	CALL_FUNCTION_1   None
498	STORE_FAST        'literal'
501	JUMP_FORWARD      '504'
504_0	COME_FROM         '501'

504	SETUP_EXCEPT      '537'

507	LOAD_FAST         'self'
510	LOAD_ATTR         'send'
513	LOAD_FAST         'literal'
516	CALL_FUNCTION_1   None
519	POP_TOP           None

520	LOAD_FAST         'self'
523	LOAD_ATTR         'send'
526	LOAD_GLOBAL       'CRLF'
529	CALL_FUNCTION_1   None
532	POP_TOP           None
533	POP_BLOCK         None
534	JUMP_FORWARD      '584'
537_0	COME_FROM         '504'

537	DUP_TOP           None
538	LOAD_GLOBAL       'socket'
541	LOAD_ATTR         'error'
544	LOAD_GLOBAL       'OSError'
547	BUILD_TUPLE_2     None
550	COMPARE_OP        'exception match'
553	POP_JUMP_IF_FALSE '583'
556	POP_TOP           None
557	STORE_FAST        'val'
560	POP_TOP           None

561	LOAD_FAST         'self'
564	LOAD_ATTR         'abort'
567	LOAD_CONST        'socket error: %s'
570	LOAD_FAST         'val'
573	BINARY_MODULO     None
574	CALL_FUNCTION_1   None
577	RAISE_VARARGS_1   None
580	JUMP_FORWARD      '584'
583	END_FINALLY       None
584_0	COME_FROM         '534'
584_1	COME_FROM         '583'

584	LOAD_FAST         'literator'
587	POP_JUMP_IF_TRUE  '444'

590	BREAK_LOOP        None
591	JUMP_BACK         '444'
594	JUMP_BACK         '444'
597	POP_BLOCK         None
598_0	COME_FROM         '441'

598	LOAD_FAST         'tag'
601	RETURN_VALUE      None

Syntax error at or near `POP_BLOCK' token at offset 597

    def _command_complete(self, name, tag):
        if name != 'LOGOUT':
            self._check_bye()
        try:
            typ, data = self._get_tagged_response(tag)
        except self.abort as val:
            raise self.abort('command: %s => %s' % (name, val))
        except self.error as val:
            raise self.error('command: %s => %s' % (name, val))

        if name != 'LOGOUT':
            self._check_bye()
        if typ == 'BAD':
            raise self.error('%s command error: %s %s' % (name, typ, data))
        return (typ, data)

    def _get_response(self):
        resp = self._get_line()
        if self._match(self.tagre, resp):
            tag = self.mo.group('tag')
            if tag not in self.tagged_commands:
                raise self.abort('unexpected tagged response: %s' % resp)
            typ = self.mo.group('type')
            dat = self.mo.group('data')
            self.tagged_commands[tag] = (typ, [dat])
        else:
            dat2 = None
            if not self._match(Untagged_response, resp):
                if self._match(Untagged_status, resp):
                    dat2 = self.mo.group('data2')
            if self.mo is None:
                if self._match(Continuation, resp):
                    self.continuation_response = self.mo.group('data')
                    return
                raise self.abort("unexpected response: '%s'" % resp)
            typ = self.mo.group('type')
            dat = self.mo.group('data')
            if dat is None:
                dat = ''
            if dat2:
                dat = dat + ' ' + dat2
            while self._match(Literal, dat):
                size = int(self.mo.group('size'))
                data = self.read(size)
                self._append_untagged(typ, (dat, data))
                dat = self._get_line()

            self._append_untagged(typ, dat)
        if typ in ('OK', 'NO', 'BAD') and self._match(Response_code, dat):
            self._append_untagged(self.mo.group('type'), self.mo.group('data'))
        return resp

    def _get_tagged_response--- This code section failed: ---

0	SETUP_LOOP        '98'

3	LOAD_FAST         'self'
6	LOAD_ATTR         'tagged_commands'
9	LOAD_FAST         'tag'
12	BINARY_SUBSCR     None
13	STORE_FAST        'result'

16	LOAD_FAST         'result'
19	LOAD_CONST        None
22	COMPARE_OP        'is not'
25	POP_JUMP_IF_FALSE '42'

28	LOAD_FAST         'self'
31	LOAD_ATTR         'tagged_commands'
34	LOAD_FAST         'tag'
37	DELETE_SUBSCR     None

38	LOAD_FAST         'result'
41	RETURN_END_IF     None

42	LOAD_FAST         'self'
45	LOAD_ATTR         '_check_bye'
48	CALL_FUNCTION_0   None
51	POP_TOP           None

52	SETUP_EXCEPT      '69'

55	LOAD_FAST         'self'
58	LOAD_ATTR         '_get_response'
61	CALL_FUNCTION_0   None
64	POP_TOP           None
65	POP_BLOCK         None
66	JUMP_BACK         '3'
69_0	COME_FROM         '52'

69	DUP_TOP           None
70	LOAD_FAST         'self'
73	LOAD_ATTR         'abort'
76	COMPARE_OP        'exception match'
79	POP_JUMP_IF_FALSE '93'
82	POP_TOP           None
83	STORE_FAST        'val'
86	POP_TOP           None

87	RAISE_VARARGS_0   None
90	JUMP_BACK         '3'
93	END_FINALLY       None
94_0	COME_FROM         '93'
94	JUMP_BACK         '3'
97	POP_BLOCK         None
98_0	COME_FROM         '0'
98	LOAD_CONST        None
101	RETURN_VALUE      None

Syntax error at or near `POP_BLOCK' token at offset 97

    def _get_line(self):
        line = self.readline()
        if not line:
            raise self.abort('socket error: EOF')
        if not line.endswith('\r\n'):
            raise self.abort('socket error: unterminated line')
        line = line[:-2]
        return line

    def _match(self, cre, s):
        self.mo = cre.match(s)
        return self.mo is not None

    def _new_tag(self):
        tag = '%s%s' % (self.tagpre, self.tagnum)
        self.tagnum = self.tagnum + 1
        self.tagged_commands[tag] = None
        return tag

    def _checkquote(self, arg):
        if type(arg) is not type(''):
            return arg
        elif len(arg) >= 2 and (arg[0], arg[-1]) in (('(', ')'), ('"', '"')):
            return arg
        elif arg and self.mustquote.search(arg) is None:
            return arg
        else:
            return self._quote(arg)

    def _quote(self, arg):
        arg = arg.replace('\\', '\\\\')
        arg = arg.replace('"', '\\"')
        return '"%s"' % arg

    def _simple_command(self, name, *args):
        return self._command_complete(name, self._command(name, *args))

    def _untagged_response(self, typ, dat, name):
        if typ == 'NO':
            return (typ, dat)
        elif name not in self.untagged_responses:
            return (typ, [None])
        else:
            data = self.untagged_responses.pop(name)
            return (typ, data)


try:
    import ssl
except ImportError:
    pass
else:

    class IMAP4_SSL(IMAP4):

        def __init__(self, host = '', port = IMAP4_SSL_PORT, keyfile = None, certfile = None):
            self.keyfile = keyfile
            self.certfile = certfile
            IMAP4.__init__(self, host, port)

        def open(self, host = '', port = IMAP4_SSL_PORT):
            self.host = host
            self.port = port
            self.sock = socket.create_connection((host, port))
            self.sslobj = ssl.wrap_socket(self.sock, self.keyfile, self.certfile)
            self.file = self.sslobj.makefile('rb')

        def send(self, data):
            bytes = len(data)
            while bytes > 0:
                sent = self.sslobj.write(data)
                if sent == bytes:
                    break
                data = data[sent:]
                bytes = bytes - sent

        def shutdown(self):
            self.file.close()
            self.sock.close()

        def socket(self):
            return self.sock

        def ssl(self):
            return self.sslobj


    __all__.append('IMAP4_SSL')

class IMAP4_stream(IMAP4):

    def __init__(self, command):
        self.command = command
        IMAP4.__init__(self)

    def open(self, host = None, port = None):
        self.host = None
        self.port = None
        self.sock = None
        self.file = None
        self.process = subprocess.Popen(self.command, stdin=subprocess.PIPE, stdout=subprocess.PIPE, shell=True, close_fds=True)
        self.writefile = self.process.stdin
        self.readfile = self.process.stdout
        return

    def read(self, size):
        return self.readfile.read(size)

    def readline(self):
        return self.readfile.readline()

    def send(self, data):
        self.writefile.write(data)
        self.writefile.flush()

    def shutdown(self):
        self.readfile.close()
        self.writefile.close()
        self.process.wait()


class _Authenticator():

    def __init__(self, mechinst):
        self.mech = mechinst

    def process(self, data):
        ret = self.mech(self.decode(data))
        if ret is None:
            return '*'
        else:
            return self.encode(ret)

    def encode(self, inp):
        oup = ''
        while inp:
            if len(inp) > 48:
                t = inp[:48]
                inp = inp[48:]
            else:
                t = inp
                inp = ''
            e = binascii.b2a_base64(t)
            if e:
                oup = oup + e[:-1]

        return oup

    def decode(self, inp):
        if not inp:
            return ''
        return binascii.a2b_base64(inp)


Mon2num = {'Jan': 1,
 'Feb': 2,
 'Mar': 3,
 'Apr': 4,
 'May': 5,
 'Jun': 6,
 'Jul': 7,
 'Aug': 8,
 'Sep': 9,
 'Oct': 10,
 'Nov': 11,
 'Dec': 12}

def Internaldate2tuple(resp):
    mo = InternalDate.match(resp)
    if not mo:
        return None
    else:
        mon = Mon2num[mo.group('mon')]
        zonen = mo.group('zonen')
        day = int(mo.group('day'))
        year = int(mo.group('year'))
        hour = int(mo.group('hour'))
        min = int(mo.group('min'))
        sec = int(mo.group('sec'))
        zoneh = int(mo.group('zoneh'))
        zonem = int(mo.group('zonem'))
        zone = (zoneh * 60 + zonem) * 60
        if zonen == '-':
            zone = -zone
        tt = (year,
         mon,
         day,
         hour,
         min,
         sec,
         -1,
         -1,
         -1)
        utc = time.mktime(tt)
        lt = time.localtime(utc)
        if time.daylight and lt[-1]:
            zone = zone + time.altzone
        else:
            zone = zone + time.timezone
        return time.localtime(utc - zone)


def Int2AP(num):
    val = ''
    AP = 'ABCDEFGHIJKLMNOP'
    num = int(abs(num))
    while num:
        num, mod = divmod(num, 16)
        val = AP[mod] + val

    return val


def ParseFlags(resp):
    mo = Flags.match(resp)
    if not mo:
        return ()
    return tuple(mo.group('flags').split())


def Time2Internaldate(date_time):
    if isinstance(date_time, (int, long, float)):
        tt = time.localtime(date_time)
    elif isinstance(date_time, (tuple, time.struct_time)):
        tt = date_time
    else:
        if isinstance(date_time, str) and (date_time[0], date_time[-1]) == ('"', '"'):
            return date_time
        raise ValueError('date_time not of a known type')
    dt = time.strftime('%d-%b-%Y %H:%M:%S', tt)
    if dt[0] == '0':
        dt = ' ' + dt[1:]
    if time.daylight and tt[-1]:
        zone = -time.altzone
    else:
        zone = -time.timezone
    return '"' + dt + ' %+03d%02d' % divmod(zone // 60, 60) + '"'


if __name__ == '__main__':
    import getopt, getpass
    try:
        optlist, args = getopt.getopt(sys.argv[1:], 'd:s:')
    except getopt.error as val:
        optlist, args = ((), ())

    stream_command = None
    for opt, val in optlist:
        if opt == '-d':
            Debug = int(val)
        elif opt == '-s':
            stream_command = val
            if not args:
                args = (stream_command,)

    if not args:
        args = ('',)
    host = args[0]
    USER = getpass.getuser()
    PASSWD = getpass.getpass('IMAP password for %s on %s: ' % (USER, host or 'localhost'))
    test_mesg = 'From: %(user)s@localhost%(lf)sSubject: IMAP4 test%(lf)s%(lf)sdata...%(lf)s' % {'user': USER,
     'lf': '\n'}
    test_seq1 = (('login', (USER, PASSWD)),
     ('create', ('/tmp/xxx 1',)),
     ('rename', ('/tmp/xxx 1', '/tmp/yyy')),
     ('CREATE', ('/tmp/yyz 2',)),
     ('append', ('/tmp/yyz 2',
       None,
       None,
       test_mesg)),
     ('list', ('/tmp', 'yy*')),
     ('select', ('/tmp/yyz 2',)),
     ('search', (None, 'SUBJECT', 'test')),
     ('fetch', ('1', '(FLAGS INTERNALDATE RFC822)')),
     ('store', ('1', 'FLAGS', '(\\Deleted)')),
     ('namespace', ()),
     ('expunge', ()),
     ('recent', ()),
     ('close', ()))
    test_seq2 = (('select', ()),
     ('response', ('UIDVALIDITY',)),
     ('uid', ('SEARCH', 'ALL')),
     ('response', ('EXISTS',)),
     ('append', (None,
       None,
       None,
       test_mesg)),
     ('recent', ()),
     ('logout', ()))

    def run(cmd, args):
        M._mesg('%s %s' % (cmd, args))
        typ, dat = getattr(M, cmd)(*args)
        M._mesg('%s => %s %s' % (cmd, typ, dat))
        if typ == 'NO':
            raise dat[0]
        return dat


    try:
        if stream_command:
            M = IMAP4_stream(stream_command)
        else:
            M = IMAP4(host)
        if M.state == 'AUTH':
            test_seq1 = test_seq1[1:]
        M._mesg('PROTOCOL_VERSION = %s' % M.PROTOCOL_VERSION)
        M._mesg('CAPABILITIES = %r' % (M.capabilities,))
        for cmd, args in test_seq1:
            run(cmd, args)

        for ml in run('list', ('/tmp/', 'yy%')):
            mo = re.match('.*"([^"]+)"$', ml)
            if mo:
                path = mo.group(1)
            else:
                path = ml.split()[-1]
            run('delete', (path,))

        for cmd, args in test_seq2:
            dat = run(cmd, args)
            if (cmd, args) != ('uid', ('SEARCH', 'ALL')):
                continue
            uid = dat[-1].split()
            if not uid:
                continue
            run('uid', ('FETCH', '%s' % uid[-1], '(FLAGS INTERNALDATE RFC822.SIZE RFC822.HEADER RFC822.TEXT)'))

        print '\nAll tests OK.'
    except:
        print '\nTests failed.'
        if not Debug:
            print '\nIf you would like to see debugging output,\ntry: %s -d5\n' % sys.argv[0]
        raise