# Embedded file name: scripts/common/Lib/ftplib.py
import os
import sys
try:
    import SOCKS
    socket = SOCKS
    del SOCKS
    from socket import getfqdn
    socket.getfqdn = getfqdn
    del getfqdn
except ImportError:
    import socket

from socket import _GLOBAL_DEFAULT_TIMEOUT
__all__ = ['FTP', 'Netrc']
MSG_OOB = 1
FTP_PORT = 21
MAXLINE = 8192

class Error(Exception):
    pass


class error_reply(Error):
    pass


class error_temp(Error):
    pass


class error_perm(Error):
    pass


class error_proto(Error):
    pass


all_errors = (Error, IOError, EOFError)
CRLF = '\r\n'

class FTP():
    debugging = 0
    host = ''
    port = FTP_PORT
    maxline = MAXLINE
    sock = None
    file = None
    welcome = None
    passiveserver = 1

    def __init__(self, host = '', user = '', passwd = '', acct = '', timeout = _GLOBAL_DEFAULT_TIMEOUT):
        self.timeout = timeout
        if host:
            self.connect(host)
            if user:
                self.login(user, passwd, acct)

    def connect(self, host = '', port = 0, timeout = -999):
        if host != '':
            self.host = host
        if port > 0:
            self.port = port
        if timeout != -999:
            self.timeout = timeout
        self.sock = socket.create_connection((self.host, self.port), self.timeout)
        self.af = self.sock.family
        self.file = self.sock.makefile('rb')
        self.welcome = self.getresp()
        return self.welcome

    def getwelcome(self):
        if self.debugging:
            print '*welcome*', self.sanitize(self.welcome)
        return self.welcome

    def set_debuglevel(self, level):
        self.debugging = level

    debug = set_debuglevel

    def set_pasv(self, val):
        self.passiveserver = val

    def sanitize(self, s):
        if s[:5] == 'pass ' or s[:5] == 'PASS ':
            i = len(s)
            while i > 5 and s[i - 1] in '\r\n':
                i = i - 1

            s = s[:5] + '*' * (i - 5) + s[i:]
        return repr(s)

    def putline(self, line):
        if '\r' in line or '\n' in line:
            raise ValueError('an illegal newline character should not be contained')
        line = line + CRLF
        if self.debugging > 1:
            print '*put*', self.sanitize(line)
        self.sock.sendall(line)

    def putcmd(self, line):
        if self.debugging:
            print '*cmd*', self.sanitize(line)
        self.putline(line)

    def getline(self):
        line = self.file.readline(self.maxline + 1)
        if len(line) > self.maxline:
            raise Error('got more than %d bytes' % self.maxline)
        if self.debugging > 1:
            print '*get*', self.sanitize(line)
        if not line:
            raise EOFError
        if line[-2:] == CRLF:
            line = line[:-2]
        elif line[-1:] in CRLF:
            line = line[:-1]
        return line

    def getmultiline--- This code section failed: ---

0	LOAD_FAST         'self'
3	LOAD_ATTR         'getline'
6	CALL_FUNCTION_0   None
9	STORE_FAST        'line'

12	LOAD_FAST         'line'
15	LOAD_CONST        3
18	LOAD_CONST        4
21	SLICE+3           None
22	LOAD_CONST        '-'
25	COMPARE_OP        '=='
28	POP_JUMP_IF_FALSE '116'

31	LOAD_FAST         'line'
34	LOAD_CONST        3
37	SLICE+2           None
38	STORE_FAST        'code'

41	SETUP_LOOP        '116'

44	LOAD_FAST         'self'
47	LOAD_ATTR         'getline'
50	CALL_FUNCTION_0   None
53	STORE_FAST        'nextline'

56	LOAD_FAST         'line'
59	LOAD_CONST        '\n'
62	LOAD_FAST         'nextline'
65	BINARY_ADD        None
66	BINARY_ADD        None
67	STORE_FAST        'line'

70	LOAD_FAST         'nextline'
73	LOAD_CONST        3
76	SLICE+2           None
77	LOAD_FAST         'code'
80	COMPARE_OP        '=='
83	POP_JUMP_IF_FALSE '44'

86	LOAD_FAST         'nextline'
89	LOAD_CONST        3
92	LOAD_CONST        4
95	SLICE+3           None
96	LOAD_CONST        '-'
99	COMPARE_OP        '!='
102_0	COME_FROM         '83'
102	POP_JUMP_IF_FALSE '44'

105	BREAK_LOOP        None
106	JUMP_BACK         '44'
109	JUMP_BACK         '44'
112	POP_BLOCK         None
113_0	COME_FROM         '41'
113	JUMP_FORWARD      '116'
116_0	COME_FROM         '113'

116	LOAD_FAST         'line'
119	RETURN_VALUE      None
-1	RETURN_LAST       None

Syntax error at or near `POP_BLOCK' token at offset 112

    def getresp(self):
        resp = self.getmultiline()
        if self.debugging:
            print '*resp*', self.sanitize(resp)
        self.lastresp = resp[:3]
        c = resp[:1]
        if c in ('1', '2', '3'):
            return resp
        if c == '4':
            raise error_temp, resp
        if c == '5':
            raise error_perm, resp
        raise error_proto, resp

    def voidresp(self):
        resp = self.getresp()
        if resp[:1] != '2':
            raise error_reply, resp
        return resp

    def abort(self):
        line = 'ABOR' + CRLF
        if self.debugging > 1:
            print '*put urgent*', self.sanitize(line)
        self.sock.sendall(line, MSG_OOB)
        resp = self.getmultiline()
        if resp[:3] not in ('426', '225', '226'):
            raise error_proto, resp

    def sendcmd(self, cmd):
        self.putcmd(cmd)
        return self.getresp()

    def voidcmd(self, cmd):
        self.putcmd(cmd)
        return self.voidresp()

    def sendport(self, host, port):
        hbytes = host.split('.')
        pbytes = [repr(port // 256), repr(port % 256)]
        bytes = hbytes + pbytes
        cmd = 'PORT ' + ','.join(bytes)
        return self.voidcmd(cmd)

    def sendeprt(self, host, port):
        af = 0
        if self.af == socket.AF_INET:
            af = 1
        if self.af == socket.AF_INET6:
            af = 2
        if af == 0:
            raise error_proto, 'unsupported address family'
        fields = ['',
         repr(af),
         host,
         repr(port),
         '']
        cmd = 'EPRT ' + '|'.join(fields)
        return self.voidcmd(cmd)

    def makeport(self):
        err = None
        sock = None
        for res in socket.getaddrinfo(None, 0, self.af, socket.SOCK_STREAM, 0, socket.AI_PASSIVE):
            af, socktype, proto, canonname, sa = res
            try:
                sock = socket.socket(af, socktype, proto)
                sock.bind(sa)
            except socket.error as err:
                if sock:
                    sock.close()
                sock = None
                continue

            break

        if sock is None:
            if err is not None:
                raise err
            else:
                raise socket.error('getaddrinfo returns an empty list')
        sock.listen(1)
        port = sock.getsockname()[1]
        host = self.sock.getsockname()[0]
        if self.af == socket.AF_INET:
            resp = self.sendport(host, port)
        else:
            resp = self.sendeprt(host, port)
        if self.timeout is not _GLOBAL_DEFAULT_TIMEOUT:
            sock.settimeout(self.timeout)
        return sock

    def makepasv(self):
        if self.af == socket.AF_INET:
            host, port = parse227(self.sendcmd('PASV'))
        else:
            host, port = parse229(self.sendcmd('EPSV'), self.sock.getpeername())
        return (host, port)

    def ntransfercmd(self, cmd, rest = None):
        size = None
        if self.passiveserver:
            host, port = self.makepasv()
            conn = socket.create_connection((host, port), self.timeout)
            try:
                if rest is not None:
                    self.sendcmd('REST %s' % rest)
                resp = self.sendcmd(cmd)
                if resp[0] == '2':
                    resp = self.getresp()
                if resp[0] != '1':
                    raise error_reply, resp
            except:
                conn.close()
                raise

        else:
            sock = self.makeport()
            try:
                if rest is not None:
                    self.sendcmd('REST %s' % rest)
                resp = self.sendcmd(cmd)
                if resp[0] == '2':
                    resp = self.getresp()
                if resp[0] != '1':
                    raise error_reply, resp
                conn, sockaddr = sock.accept()
                if self.timeout is not _GLOBAL_DEFAULT_TIMEOUT:
                    conn.settimeout(self.timeout)
            finally:
                sock.close()

        if resp[:3] == '150':
            size = parse150(resp)
        return (conn, size)

    def transfercmd(self, cmd, rest = None):
        return self.ntransfercmd(cmd, rest)[0]

    def login(self, user = '', passwd = '', acct = ''):
        if not user:
            user = 'anonymous'
        if not passwd:
            passwd = ''
        if not acct:
            acct = ''
        if user == 'anonymous' and passwd in ('', '-'):
            passwd = passwd + 'anonymous@'
        resp = self.sendcmd('USER ' + user)
        if resp[0] == '3':
            resp = self.sendcmd('PASS ' + passwd)
        if resp[0] == '3':
            resp = self.sendcmd('ACCT ' + acct)
        if resp[0] != '2':
            raise error_reply, resp
        return resp

    def retrbinary--- This code section failed: ---

0	LOAD_FAST         'self'
3	LOAD_ATTR         'voidcmd'
6	LOAD_CONST        'TYPE I'
9	CALL_FUNCTION_1   None
12	POP_TOP           None

13	LOAD_FAST         'self'
16	LOAD_ATTR         'transfercmd'
19	LOAD_FAST         'cmd'
22	LOAD_FAST         'rest'
25	CALL_FUNCTION_2   None
28	STORE_FAST        'conn'

31	SETUP_FINALLY     '80'

34	SETUP_LOOP        '76'

37	LOAD_FAST         'conn'
40	LOAD_ATTR         'recv'
43	LOAD_FAST         'blocksize'
46	CALL_FUNCTION_1   None
49	STORE_FAST        'data'

52	LOAD_FAST         'data'
55	POP_JUMP_IF_TRUE  '62'

58	BREAK_LOOP        None
59	JUMP_FORWARD      '62'
62_0	COME_FROM         '59'

62	LOAD_FAST         'callback'
65	LOAD_FAST         'data'
68	CALL_FUNCTION_1   None
71	POP_TOP           None
72	JUMP_BACK         '37'
75	POP_BLOCK         None
76_0	COME_FROM         '34'
76	POP_BLOCK         None
77	LOAD_CONST        None
80_0	COME_FROM         '31'

80	LOAD_FAST         'conn'
83	LOAD_ATTR         'close'
86	CALL_FUNCTION_0   None
89	POP_TOP           None
90	END_FINALLY       None

91	LOAD_FAST         'self'
94	LOAD_ATTR         'voidresp'
97	CALL_FUNCTION_0   None
100	RETURN_VALUE      None
-1	RETURN_LAST       None

Syntax error at or near `POP_BLOCK' token at offset 75

    def retrlines--- This code section failed: ---

0	LOAD_FAST         'callback'
3	LOAD_CONST        None
6	COMPARE_OP        'is'
9	POP_JUMP_IF_FALSE '21'
12	LOAD_GLOBAL       'print_line'
15	STORE_FAST        'callback'
18	JUMP_FORWARD      '21'
21_0	COME_FROM         '18'

21	LOAD_FAST         'self'
24	LOAD_ATTR         'sendcmd'
27	LOAD_CONST        'TYPE A'
30	CALL_FUNCTION_1   None
33	STORE_FAST        'resp'

36	LOAD_FAST         'self'
39	LOAD_ATTR         'transfercmd'
42	LOAD_FAST         'cmd'
45	CALL_FUNCTION_1   None
48	STORE_FAST        'conn'

51	LOAD_CONST        None
54	STORE_FAST        'fp'

57	SETUP_FINALLY     '262'

60	LOAD_FAST         'conn'
63	LOAD_ATTR         'makefile'
66	LOAD_CONST        'rb'
69	CALL_FUNCTION_1   None
72	STORE_FAST        'fp'

75	SETUP_LOOP        '258'

78	LOAD_FAST         'fp'
81	LOAD_ATTR         'readline'
84	LOAD_FAST         'self'
87	LOAD_ATTR         'maxline'
90	LOAD_CONST        1
93	BINARY_ADD        None
94	CALL_FUNCTION_1   None
97	STORE_FAST        'line'

100	LOAD_GLOBAL       'len'
103	LOAD_FAST         'line'
106	CALL_FUNCTION_1   None
109	LOAD_FAST         'self'
112	LOAD_ATTR         'maxline'
115	COMPARE_OP        '>'
118	POP_JUMP_IF_FALSE '143'

121	LOAD_GLOBAL       'Error'
124	LOAD_CONST        'got more than %d bytes'
127	LOAD_FAST         'self'
130	LOAD_ATTR         'maxline'
133	BINARY_MODULO     None
134	CALL_FUNCTION_1   None
137	RAISE_VARARGS_1   None
140	JUMP_FORWARD      '143'
143_0	COME_FROM         '140'

143	LOAD_FAST         'self'
146	LOAD_ATTR         'debugging'
149	LOAD_CONST        2
152	COMPARE_OP        '>'
155	POP_JUMP_IF_FALSE '176'
158	LOAD_CONST        '*retr*'
161	PRINT_ITEM        None
162	LOAD_GLOBAL       'repr'
165	LOAD_FAST         'line'
168	CALL_FUNCTION_1   None
171	PRINT_ITEM_CONT   None
172	PRINT_NEWLINE_CONT None
173	JUMP_FORWARD      '176'
176_0	COME_FROM         '173'

176	LOAD_FAST         'line'
179	POP_JUMP_IF_TRUE  '186'

182	BREAK_LOOP        None
183	JUMP_FORWARD      '186'
186_0	COME_FROM         '183'

186	LOAD_FAST         'line'
189	LOAD_CONST        -2
192	SLICE+1           None
193	LOAD_GLOBAL       'CRLF'
196	COMPARE_OP        '=='
199	POP_JUMP_IF_FALSE '215'

202	LOAD_FAST         'line'
205	LOAD_CONST        -2
208	SLICE+2           None
209	STORE_FAST        'line'
212	JUMP_FORWARD      '244'

215	LOAD_FAST         'line'
218	LOAD_CONST        -1
221	SLICE+1           None
222	LOAD_CONST        '\n'
225	COMPARE_OP        '=='
228	POP_JUMP_IF_FALSE '244'

231	LOAD_FAST         'line'
234	LOAD_CONST        -1
237	SLICE+2           None
238	STORE_FAST        'line'
241	JUMP_FORWARD      '244'
244_0	COME_FROM         '212'
244_1	COME_FROM         '241'

244	LOAD_FAST         'callback'
247	LOAD_FAST         'line'
250	CALL_FUNCTION_1   None
253	POP_TOP           None
254	JUMP_BACK         '78'
257	POP_BLOCK         None
258_0	COME_FROM         '75'
258	POP_BLOCK         None
259	LOAD_CONST        None
262_0	COME_FROM         '57'

262	LOAD_FAST         'fp'
265	POP_JUMP_IF_FALSE '281'

268	LOAD_FAST         'fp'
271	LOAD_ATTR         'close'
274	CALL_FUNCTION_0   None
277	POP_TOP           None
278	JUMP_FORWARD      '281'
281_0	COME_FROM         '278'

281	LOAD_FAST         'conn'
284	LOAD_ATTR         'close'
287	CALL_FUNCTION_0   None
290	POP_TOP           None
291	END_FINALLY       None

292	LOAD_FAST         'self'
295	LOAD_ATTR         'voidresp'
298	CALL_FUNCTION_0   None
301	RETURN_VALUE      None

Syntax error at or near `POP_BLOCK' token at offset 257

    def storbinary--- This code section failed: ---

0	LOAD_FAST         'self'
3	LOAD_ATTR         'voidcmd'
6	LOAD_CONST        'TYPE I'
9	CALL_FUNCTION_1   None
12	POP_TOP           None

13	LOAD_FAST         'self'
16	LOAD_ATTR         'transfercmd'
19	LOAD_FAST         'cmd'
22	LOAD_FAST         'rest'
25	CALL_FUNCTION_2   None
28	STORE_FAST        'conn'

31	SETUP_FINALLY     '102'

34	SETUP_LOOP        '98'

37	LOAD_FAST         'fp'
40	LOAD_ATTR         'read'
43	LOAD_FAST         'blocksize'
46	CALL_FUNCTION_1   None
49	STORE_FAST        'buf'

52	LOAD_FAST         'buf'
55	POP_JUMP_IF_TRUE  '62'
58	BREAK_LOOP        None
59	JUMP_FORWARD      '62'
62_0	COME_FROM         '59'

62	LOAD_FAST         'conn'
65	LOAD_ATTR         'sendall'
68	LOAD_FAST         'buf'
71	CALL_FUNCTION_1   None
74	POP_TOP           None

75	LOAD_FAST         'callback'
78	POP_JUMP_IF_FALSE '37'
81	LOAD_FAST         'callback'
84	LOAD_FAST         'buf'
87	CALL_FUNCTION_1   None
90	POP_TOP           None
91	JUMP_BACK         '37'
94	JUMP_BACK         '37'
97	POP_BLOCK         None
98_0	COME_FROM         '34'
98	POP_BLOCK         None
99	LOAD_CONST        None
102_0	COME_FROM         '31'

102	LOAD_FAST         'conn'
105	LOAD_ATTR         'close'
108	CALL_FUNCTION_0   None
111	POP_TOP           None
112	END_FINALLY       None

113	LOAD_FAST         'self'
116	LOAD_ATTR         'voidresp'
119	CALL_FUNCTION_0   None
122	RETURN_VALUE      None
-1	RETURN_LAST       None

Syntax error at or near `POP_BLOCK' token at offset 97

    def storlines--- This code section failed: ---

0	LOAD_FAST         'self'
3	LOAD_ATTR         'voidcmd'
6	LOAD_CONST        'TYPE A'
9	CALL_FUNCTION_1   None
12	POP_TOP           None

13	LOAD_FAST         'self'
16	LOAD_ATTR         'transfercmd'
19	LOAD_FAST         'cmd'
22	CALL_FUNCTION_1   None
25	STORE_FAST        'conn'

28	SETUP_FINALLY     '207'

31	SETUP_LOOP        '203'

34	LOAD_FAST         'fp'
37	LOAD_ATTR         'readline'
40	LOAD_FAST         'self'
43	LOAD_ATTR         'maxline'
46	LOAD_CONST        1
49	BINARY_ADD        None
50	CALL_FUNCTION_1   None
53	STORE_FAST        'buf'

56	LOAD_GLOBAL       'len'
59	LOAD_FAST         'buf'
62	CALL_FUNCTION_1   None
65	LOAD_FAST         'self'
68	LOAD_ATTR         'maxline'
71	COMPARE_OP        '>'
74	POP_JUMP_IF_FALSE '99'

77	LOAD_GLOBAL       'Error'
80	LOAD_CONST        'got more than %d bytes'
83	LOAD_FAST         'self'
86	LOAD_ATTR         'maxline'
89	BINARY_MODULO     None
90	CALL_FUNCTION_1   None
93	RAISE_VARARGS_1   None
96	JUMP_FORWARD      '99'
99_0	COME_FROM         '96'

99	LOAD_FAST         'buf'
102	POP_JUMP_IF_TRUE  '109'
105	BREAK_LOOP        None
106	JUMP_FORWARD      '109'
109_0	COME_FROM         '106'

109	LOAD_FAST         'buf'
112	LOAD_CONST        -2
115	SLICE+1           None
116	LOAD_GLOBAL       'CRLF'
119	COMPARE_OP        '!='
122	POP_JUMP_IF_FALSE '167'

125	LOAD_FAST         'buf'
128	LOAD_CONST        -1
131	BINARY_SUBSCR     None
132	LOAD_GLOBAL       'CRLF'
135	COMPARE_OP        'in'
138	POP_JUMP_IF_FALSE '154'
141	LOAD_FAST         'buf'
144	LOAD_CONST        -1
147	SLICE+2           None
148	STORE_FAST        'buf'
151	JUMP_FORWARD      '154'
154_0	COME_FROM         '151'

154	LOAD_FAST         'buf'
157	LOAD_GLOBAL       'CRLF'
160	BINARY_ADD        None
161	STORE_FAST        'buf'
164	JUMP_FORWARD      '167'
167_0	COME_FROM         '164'

167	LOAD_FAST         'conn'
170	LOAD_ATTR         'sendall'
173	LOAD_FAST         'buf'
176	CALL_FUNCTION_1   None
179	POP_TOP           None

180	LOAD_FAST         'callback'
183	POP_JUMP_IF_FALSE '34'
186	LOAD_FAST         'callback'
189	LOAD_FAST         'buf'
192	CALL_FUNCTION_1   None
195	POP_TOP           None
196	JUMP_BACK         '34'
199	JUMP_BACK         '34'
202	POP_BLOCK         None
203_0	COME_FROM         '31'
203	POP_BLOCK         None
204	LOAD_CONST        None
207_0	COME_FROM         '28'

207	LOAD_FAST         'conn'
210	LOAD_ATTR         'close'
213	CALL_FUNCTION_0   None
216	POP_TOP           None
217	END_FINALLY       None

218	LOAD_FAST         'self'
221	LOAD_ATTR         'voidresp'
224	CALL_FUNCTION_0   None
227	RETURN_VALUE      None
-1	RETURN_LAST       None

Syntax error at or near `POP_BLOCK' token at offset 202

    def acct(self, password):
        cmd = 'ACCT ' + password
        return self.voidcmd(cmd)

    def nlst(self, *args):
        cmd = 'NLST'
        for arg in args:
            cmd = cmd + (' ' + arg)

        files = []
        self.retrlines(cmd, files.append)
        return files

    def dir(self, *args):
        cmd = 'LIST'
        func = None
        if args[-1:] and type(args[-1]) != type(''):
            args, func = args[:-1], args[-1]
        for arg in args:
            if arg:
                cmd = cmd + (' ' + arg)

        self.retrlines(cmd, func)
        return

    def rename(self, fromname, toname):
        resp = self.sendcmd('RNFR ' + fromname)
        if resp[0] != '3':
            raise error_reply, resp
        return self.voidcmd('RNTO ' + toname)

    def delete(self, filename):
        resp = self.sendcmd('DELE ' + filename)
        if resp[:3] in ('250', '200'):
            return resp
        raise error_reply, resp

    def cwd(self, dirname):
        if dirname == '..':
            try:
                return self.voidcmd('CDUP')
            except error_perm as msg:
                if msg.args[0][:3] != '500':
                    raise

        elif dirname == '':
            dirname = '.'
        cmd = 'CWD ' + dirname
        return self.voidcmd(cmd)

    def size(self, filename):
        resp = self.sendcmd('SIZE ' + filename)
        if resp[:3] == '213':
            s = resp[3:].strip()
            try:
                return int(s)
            except (OverflowError, ValueError):
                return long(s)

    def mkd(self, dirname):
        resp = self.sendcmd('MKD ' + dirname)
        return parse257(resp)

    def rmd(self, dirname):
        return self.voidcmd('RMD ' + dirname)

    def pwd(self):
        resp = self.sendcmd('PWD')
        return parse257(resp)

    def quit(self):
        resp = self.voidcmd('QUIT')
        self.close()
        return resp

    def close(self):
        try:
            file = self.file
            self.file = None
            if file is not None:
                file.close()
        finally:
            sock = self.sock
            self.sock = None
            if sock is not None:
                sock.close()

        return


try:
    import ssl
except ImportError:
    pass
else:

    class FTP_TLS(FTP):
        ssl_version = ssl.PROTOCOL_SSLv23

        def __init__(self, host = '', user = '', passwd = '', acct = '', keyfile = None, certfile = None, context = None, timeout = _GLOBAL_DEFAULT_TIMEOUT, source_address = None):
            if context is not None and keyfile is not None:
                raise ValueError('context and keyfile arguments are mutually exclusive')
            if context is not None and certfile is not None:
                raise ValueError('context and certfile arguments are mutually exclusive')
            self.keyfile = keyfile
            self.certfile = certfile
            if context is None:
                context = ssl._create_stdlib_context(self.ssl_version, certfile=certfile, keyfile=keyfile)
            self.context = context
            self._prot_p = False
            FTP.__init__(self, host, user, passwd, acct, timeout)
            return

        def login(self, user = '', passwd = '', acct = '', secure = True):
            if secure and not isinstance(self.sock, ssl.SSLSocket):
                self.auth()
            return FTP.login(self, user, passwd, acct)

        def auth(self):
            if isinstance(self.sock, ssl.SSLSocket):
                raise ValueError('Already using TLS')
            if self.ssl_version >= ssl.PROTOCOL_SSLv23:
                resp = self.voidcmd('AUTH TLS')
            else:
                resp = self.voidcmd('AUTH SSL')
            self.sock = self.context.wrap_socket(self.sock, server_hostname=self.host)
            self.file = self.sock.makefile(mode='rb')
            return resp

        def prot_p(self):
            self.voidcmd('PBSZ 0')
            resp = self.voidcmd('PROT P')
            self._prot_p = True
            return resp

        def prot_c(self):
            resp = self.voidcmd('PROT C')
            self._prot_p = False
            return resp

        def ntransfercmd(self, cmd, rest = None):
            conn, size = FTP.ntransfercmd(self, cmd, rest)
            if self._prot_p:
                conn = self.context.wrap_socket(conn, server_hostname=self.host)
            return (conn, size)

        def retrbinary--- This code section failed: ---

0	LOAD_FAST         'self'
3	LOAD_ATTR         'voidcmd'
6	LOAD_CONST        'TYPE I'
9	CALL_FUNCTION_1   None
12	POP_TOP           None

13	LOAD_FAST         'self'
16	LOAD_ATTR         'transfercmd'
19	LOAD_FAST         'cmd'
22	LOAD_FAST         'rest'
25	CALL_FUNCTION_2   None
28	STORE_FAST        'conn'

31	SETUP_FINALLY     '111'

34	SETUP_LOOP        '76'

37	LOAD_FAST         'conn'
40	LOAD_ATTR         'recv'
43	LOAD_FAST         'blocksize'
46	CALL_FUNCTION_1   None
49	STORE_FAST        'data'

52	LOAD_FAST         'data'
55	POP_JUMP_IF_TRUE  '62'

58	BREAK_LOOP        None
59	JUMP_FORWARD      '62'
62_0	COME_FROM         '59'

62	LOAD_FAST         'callback'
65	LOAD_FAST         'data'
68	CALL_FUNCTION_1   None
71	POP_TOP           None
72	JUMP_BACK         '37'
75	POP_BLOCK         None
76_0	COME_FROM         '34'

76	LOAD_GLOBAL       'isinstance'
79	LOAD_FAST         'conn'
82	LOAD_GLOBAL       'ssl'
85	LOAD_ATTR         'SSLSocket'
88	CALL_FUNCTION_2   None
91	POP_JUMP_IF_FALSE '107'

94	LOAD_FAST         'conn'
97	LOAD_ATTR         'unwrap'
100	CALL_FUNCTION_0   None
103	POP_TOP           None
104	JUMP_FORWARD      '107'
107_0	COME_FROM         '104'
107	POP_BLOCK         None
108	LOAD_CONST        None
111_0	COME_FROM         '31'

111	LOAD_FAST         'conn'
114	LOAD_ATTR         'close'
117	CALL_FUNCTION_0   None
120	POP_TOP           None
121	END_FINALLY       None

122	LOAD_FAST         'self'
125	LOAD_ATTR         'voidresp'
128	CALL_FUNCTION_0   None
131	RETURN_VALUE      None
-1	RETURN_LAST       None

Syntax error at or near `POP_BLOCK' token at offset 75

        def retrlines--- This code section failed: ---

0	LOAD_FAST         'callback'
3	LOAD_CONST        None
6	COMPARE_OP        'is'
9	POP_JUMP_IF_FALSE '21'
12	LOAD_GLOBAL       'print_line'
15	STORE_FAST        'callback'
18	JUMP_FORWARD      '21'
21_0	COME_FROM         '18'

21	LOAD_FAST         'self'
24	LOAD_ATTR         'sendcmd'
27	LOAD_CONST        'TYPE A'
30	CALL_FUNCTION_1   None
33	STORE_FAST        'resp'

36	LOAD_FAST         'self'
39	LOAD_ATTR         'transfercmd'
42	LOAD_FAST         'cmd'
45	CALL_FUNCTION_1   None
48	STORE_FAST        'conn'

51	LOAD_FAST         'conn'
54	LOAD_ATTR         'makefile'
57	LOAD_CONST        'rb'
60	CALL_FUNCTION_1   None
63	STORE_FAST        'fp'

66	SETUP_FINALLY     '287'

69	SETUP_LOOP        '252'

72	LOAD_FAST         'fp'
75	LOAD_ATTR         'readline'
78	LOAD_FAST         'self'
81	LOAD_ATTR         'maxline'
84	LOAD_CONST        1
87	BINARY_ADD        None
88	CALL_FUNCTION_1   None
91	STORE_FAST        'line'

94	LOAD_GLOBAL       'len'
97	LOAD_FAST         'line'
100	CALL_FUNCTION_1   None
103	LOAD_FAST         'self'
106	LOAD_ATTR         'maxline'
109	COMPARE_OP        '>'
112	POP_JUMP_IF_FALSE '137'

115	LOAD_GLOBAL       'Error'
118	LOAD_CONST        'got more than %d bytes'
121	LOAD_FAST         'self'
124	LOAD_ATTR         'maxline'
127	BINARY_MODULO     None
128	CALL_FUNCTION_1   None
131	RAISE_VARARGS_1   None
134	JUMP_FORWARD      '137'
137_0	COME_FROM         '134'

137	LOAD_FAST         'self'
140	LOAD_ATTR         'debugging'
143	LOAD_CONST        2
146	COMPARE_OP        '>'
149	POP_JUMP_IF_FALSE '170'
152	LOAD_CONST        '*retr*'
155	PRINT_ITEM        None
156	LOAD_GLOBAL       'repr'
159	LOAD_FAST         'line'
162	CALL_FUNCTION_1   None
165	PRINT_ITEM_CONT   None
166	PRINT_NEWLINE_CONT None
167	JUMP_FORWARD      '170'
170_0	COME_FROM         '167'

170	LOAD_FAST         'line'
173	POP_JUMP_IF_TRUE  '180'

176	BREAK_LOOP        None
177	JUMP_FORWARD      '180'
180_0	COME_FROM         '177'

180	LOAD_FAST         'line'
183	LOAD_CONST        -2
186	SLICE+1           None
187	LOAD_GLOBAL       'CRLF'
190	COMPARE_OP        '=='
193	POP_JUMP_IF_FALSE '209'

196	LOAD_FAST         'line'
199	LOAD_CONST        -2
202	SLICE+2           None
203	STORE_FAST        'line'
206	JUMP_FORWARD      '238'

209	LOAD_FAST         'line'
212	LOAD_CONST        -1
215	SLICE+1           None
216	LOAD_CONST        '\n'
219	COMPARE_OP        '=='
222	POP_JUMP_IF_FALSE '238'

225	LOAD_FAST         'line'
228	LOAD_CONST        -1
231	SLICE+2           None
232	STORE_FAST        'line'
235	JUMP_FORWARD      '238'
238_0	COME_FROM         '206'
238_1	COME_FROM         '235'

238	LOAD_FAST         'callback'
241	LOAD_FAST         'line'
244	CALL_FUNCTION_1   None
247	POP_TOP           None
248	JUMP_BACK         '72'
251	POP_BLOCK         None
252_0	COME_FROM         '69'

252	LOAD_GLOBAL       'isinstance'
255	LOAD_FAST         'conn'
258	LOAD_GLOBAL       'ssl'
261	LOAD_ATTR         'SSLSocket'
264	CALL_FUNCTION_2   None
267	POP_JUMP_IF_FALSE '283'

270	LOAD_FAST         'conn'
273	LOAD_ATTR         'unwrap'
276	CALL_FUNCTION_0   None
279	POP_TOP           None
280	JUMP_FORWARD      '283'
283_0	COME_FROM         '280'
283	POP_BLOCK         None
284	LOAD_CONST        None
287_0	COME_FROM         '66'

287	LOAD_FAST         'fp'
290	LOAD_ATTR         'close'
293	CALL_FUNCTION_0   None
296	POP_TOP           None

297	LOAD_FAST         'conn'
300	LOAD_ATTR         'close'
303	CALL_FUNCTION_0   None
306	POP_TOP           None
307	END_FINALLY       None

308	LOAD_FAST         'self'
311	LOAD_ATTR         'voidresp'
314	CALL_FUNCTION_0   None
317	RETURN_VALUE      None

Syntax error at or near `POP_BLOCK' token at offset 251

        def storbinary--- This code section failed: ---

0	LOAD_FAST         'self'
3	LOAD_ATTR         'voidcmd'
6	LOAD_CONST        'TYPE I'
9	CALL_FUNCTION_1   None
12	POP_TOP           None

13	LOAD_FAST         'self'
16	LOAD_ATTR         'transfercmd'
19	LOAD_FAST         'cmd'
22	LOAD_FAST         'rest'
25	CALL_FUNCTION_2   None
28	STORE_FAST        'conn'

31	SETUP_FINALLY     '133'

34	SETUP_LOOP        '98'

37	LOAD_FAST         'fp'
40	LOAD_ATTR         'read'
43	LOAD_FAST         'blocksize'
46	CALL_FUNCTION_1   None
49	STORE_FAST        'buf'

52	LOAD_FAST         'buf'
55	POP_JUMP_IF_TRUE  '62'
58	BREAK_LOOP        None
59	JUMP_FORWARD      '62'
62_0	COME_FROM         '59'

62	LOAD_FAST         'conn'
65	LOAD_ATTR         'sendall'
68	LOAD_FAST         'buf'
71	CALL_FUNCTION_1   None
74	POP_TOP           None

75	LOAD_FAST         'callback'
78	POP_JUMP_IF_FALSE '37'
81	LOAD_FAST         'callback'
84	LOAD_FAST         'buf'
87	CALL_FUNCTION_1   None
90	POP_TOP           None
91	JUMP_BACK         '37'
94	JUMP_BACK         '37'
97	POP_BLOCK         None
98_0	COME_FROM         '34'

98	LOAD_GLOBAL       'isinstance'
101	LOAD_FAST         'conn'
104	LOAD_GLOBAL       'ssl'
107	LOAD_ATTR         'SSLSocket'
110	CALL_FUNCTION_2   None
113	POP_JUMP_IF_FALSE '129'

116	LOAD_FAST         'conn'
119	LOAD_ATTR         'unwrap'
122	CALL_FUNCTION_0   None
125	POP_TOP           None
126	JUMP_FORWARD      '129'
129_0	COME_FROM         '126'
129	POP_BLOCK         None
130	LOAD_CONST        None
133_0	COME_FROM         '31'

133	LOAD_FAST         'conn'
136	LOAD_ATTR         'close'
139	CALL_FUNCTION_0   None
142	POP_TOP           None
143	END_FINALLY       None

144	LOAD_FAST         'self'
147	LOAD_ATTR         'voidresp'
150	CALL_FUNCTION_0   None
153	RETURN_VALUE      None
-1	RETURN_LAST       None

Syntax error at or near `POP_BLOCK' token at offset 97

        def storlines--- This code section failed: ---

0	LOAD_FAST         'self'
3	LOAD_ATTR         'voidcmd'
6	LOAD_CONST        'TYPE A'
9	CALL_FUNCTION_1   None
12	POP_TOP           None

13	LOAD_FAST         'self'
16	LOAD_ATTR         'transfercmd'
19	LOAD_FAST         'cmd'
22	CALL_FUNCTION_1   None
25	STORE_FAST        'conn'

28	SETUP_FINALLY     '238'

31	SETUP_LOOP        '203'

34	LOAD_FAST         'fp'
37	LOAD_ATTR         'readline'
40	LOAD_FAST         'self'
43	LOAD_ATTR         'maxline'
46	LOAD_CONST        1
49	BINARY_ADD        None
50	CALL_FUNCTION_1   None
53	STORE_FAST        'buf'

56	LOAD_GLOBAL       'len'
59	LOAD_FAST         'buf'
62	CALL_FUNCTION_1   None
65	LOAD_FAST         'self'
68	LOAD_ATTR         'maxline'
71	COMPARE_OP        '>'
74	POP_JUMP_IF_FALSE '99'

77	LOAD_GLOBAL       'Error'
80	LOAD_CONST        'got more than %d bytes'
83	LOAD_FAST         'self'
86	LOAD_ATTR         'maxline'
89	BINARY_MODULO     None
90	CALL_FUNCTION_1   None
93	RAISE_VARARGS_1   None
96	JUMP_FORWARD      '99'
99_0	COME_FROM         '96'

99	LOAD_FAST         'buf'
102	POP_JUMP_IF_TRUE  '109'
105	BREAK_LOOP        None
106	JUMP_FORWARD      '109'
109_0	COME_FROM         '106'

109	LOAD_FAST         'buf'
112	LOAD_CONST        -2
115	SLICE+1           None
116	LOAD_GLOBAL       'CRLF'
119	COMPARE_OP        '!='
122	POP_JUMP_IF_FALSE '167'

125	LOAD_FAST         'buf'
128	LOAD_CONST        -1
131	BINARY_SUBSCR     None
132	LOAD_GLOBAL       'CRLF'
135	COMPARE_OP        'in'
138	POP_JUMP_IF_FALSE '154'
141	LOAD_FAST         'buf'
144	LOAD_CONST        -1
147	SLICE+2           None
148	STORE_FAST        'buf'
151	JUMP_FORWARD      '154'
154_0	COME_FROM         '151'

154	LOAD_FAST         'buf'
157	LOAD_GLOBAL       'CRLF'
160	BINARY_ADD        None
161	STORE_FAST        'buf'
164	JUMP_FORWARD      '167'
167_0	COME_FROM         '164'

167	LOAD_FAST         'conn'
170	LOAD_ATTR         'sendall'
173	LOAD_FAST         'buf'
176	CALL_FUNCTION_1   None
179	POP_TOP           None

180	LOAD_FAST         'callback'
183	POP_JUMP_IF_FALSE '34'
186	LOAD_FAST         'callback'
189	LOAD_FAST         'buf'
192	CALL_FUNCTION_1   None
195	POP_TOP           None
196	JUMP_BACK         '34'
199	JUMP_BACK         '34'
202	POP_BLOCK         None
203_0	COME_FROM         '31'

203	LOAD_GLOBAL       'isinstance'
206	LOAD_FAST         'conn'
209	LOAD_GLOBAL       'ssl'
212	LOAD_ATTR         'SSLSocket'
215	CALL_FUNCTION_2   None
218	POP_JUMP_IF_FALSE '234'

221	LOAD_FAST         'conn'
224	LOAD_ATTR         'unwrap'
227	CALL_FUNCTION_0   None
230	POP_TOP           None
231	JUMP_FORWARD      '234'
234_0	COME_FROM         '231'
234	POP_BLOCK         None
235	LOAD_CONST        None
238_0	COME_FROM         '28'

238	LOAD_FAST         'conn'
241	LOAD_ATTR         'close'
244	CALL_FUNCTION_0   None
247	POP_TOP           None
248	END_FINALLY       None

249	LOAD_FAST         'self'
252	LOAD_ATTR         'voidresp'
255	CALL_FUNCTION_0   None
258	RETURN_VALUE      None
-1	RETURN_LAST       None

Syntax error at or near `POP_BLOCK' token at offset 202


    __all__.append('FTP_TLS')
    all_errors = (Error,
     IOError,
     EOFError,
     ssl.SSLError)

_150_re = None

def parse150(resp):
    global _150_re
    if resp[:3] != '150':
        raise error_reply, resp
    if _150_re is None:
        import re
        _150_re = re.compile('150 .* \\((\\d+) bytes\\)', re.IGNORECASE)
    m = _150_re.match(resp)
    if not m:
        return
    else:
        s = m.group(1)
        try:
            return int(s)
        except (OverflowError, ValueError):
            return long(s)

        return


_227_re = None

def parse227(resp):
    global _227_re
    if resp[:3] != '227':
        raise error_reply, resp
    if _227_re is None:
        import re
        _227_re = re.compile('(\\d+),(\\d+),(\\d+),(\\d+),(\\d+),(\\d+)')
    m = _227_re.search(resp)
    if not m:
        raise error_proto, resp
    numbers = m.groups()
    host = '.'.join(numbers[:4])
    port = (int(numbers[4]) << 8) + int(numbers[5])
    return (host, port)


def parse229(resp, peer):
    if resp[:3] != '229':
        raise error_reply, resp
    left = resp.find('(')
    if left < 0:
        raise error_proto, resp
    right = resp.find(')', left + 1)
    if right < 0:
        raise error_proto, resp
    if resp[left + 1] != resp[right - 1]:
        raise error_proto, resp
    parts = resp[left + 1:right].split(resp[left + 1])
    if len(parts) != 5:
        raise error_proto, resp
    host = peer[0]
    port = int(parts[3])
    return (host, port)


def parse257(resp):
    if resp[:3] != '257':
        raise error_reply, resp
    if resp[3:5] != ' "':
        return ''
    dirname = ''
    i = 5
    n = len(resp)
    while i < n:
        c = resp[i]
        i = i + 1
        if c == '"':
            if i >= n or resp[i] != '"':
                break
            i = i + 1
        dirname = dirname + c

    return dirname


def print_line(line):
    print line


def ftpcp(source, sourcename, target, targetname = '', type = 'I'):
    if not targetname:
        targetname = sourcename
    type = 'TYPE ' + type
    source.voidcmd(type)
    target.voidcmd(type)
    sourcehost, sourceport = parse227(source.sendcmd('PASV'))
    target.sendport(sourcehost, sourceport)
    treply = target.sendcmd('STOR ' + targetname)
    if treply[:3] not in ('125', '150'):
        raise error_proto
    sreply = source.sendcmd('RETR ' + sourcename)
    if sreply[:3] not in ('125', '150'):
        raise error_proto
    source.voidresp()
    target.voidresp()


class Netrc():
    __defuser = None
    __defpasswd = None
    __defacct = None

    def __init__--- This code section failed: ---

0	LOAD_FAST         'filename'
3	LOAD_CONST        None
6	COMPARE_OP        'is'
9	POP_JUMP_IF_FALSE '70'

12	LOAD_CONST        'HOME'
15	LOAD_GLOBAL       'os'
18	LOAD_ATTR         'environ'
21	COMPARE_OP        'in'
24	POP_JUMP_IF_FALSE '58'

27	LOAD_GLOBAL       'os'
30	LOAD_ATTR         'path'
33	LOAD_ATTR         'join'
36	LOAD_GLOBAL       'os'
39	LOAD_ATTR         'environ'
42	LOAD_CONST        'HOME'
45	BINARY_SUBSCR     None

46	LOAD_CONST        '.netrc'
49	CALL_FUNCTION_2   None
52	STORE_FAST        'filename'
55	JUMP_ABSOLUTE     '70'

58	LOAD_GLOBAL       'IOError'

61	LOAD_CONST        'specify file to load or set $HOME'
64	RAISE_VARARGS_2   None
67	JUMP_FORWARD      '70'
70_0	COME_FROM         '67'

70	BUILD_MAP         None
73	LOAD_FAST         'self'
76	STORE_ATTR        '__hosts'

79	BUILD_MAP         None
82	LOAD_FAST         'self'
85	STORE_ATTR        '__macros'

88	LOAD_GLOBAL       'open'
91	LOAD_FAST         'filename'
94	LOAD_CONST        'r'
97	CALL_FUNCTION_2   None
100	STORE_FAST        'fp'

103	LOAD_CONST        0
106	STORE_FAST        'in_macro'

109	SETUP_LOOP        '779'

112	LOAD_FAST         'fp'
115	LOAD_ATTR         'readline'
118	LOAD_FAST         'self'
121	LOAD_ATTR         'maxline'
124	LOAD_CONST        1
127	BINARY_ADD        None
128	CALL_FUNCTION_1   None
131	STORE_FAST        'line'

134	LOAD_GLOBAL       'len'
137	LOAD_FAST         'line'
140	CALL_FUNCTION_1   None
143	LOAD_FAST         'self'
146	LOAD_ATTR         'maxline'
149	COMPARE_OP        '>'
152	POP_JUMP_IF_FALSE '177'

155	LOAD_GLOBAL       'Error'
158	LOAD_CONST        'got more than %d bytes'
161	LOAD_FAST         'self'
164	LOAD_ATTR         'maxline'
167	BINARY_MODULO     None
168	CALL_FUNCTION_1   None
171	RAISE_VARARGS_1   None
174	JUMP_FORWARD      '177'
177_0	COME_FROM         '174'

177	LOAD_FAST         'line'
180	POP_JUMP_IF_TRUE  '187'
183	BREAK_LOOP        None
184	JUMP_FORWARD      '187'
187_0	COME_FROM         '184'

187	LOAD_FAST         'in_macro'
190	POP_JUMP_IF_FALSE '224'
193	LOAD_FAST         'line'
196	LOAD_ATTR         'strip'
199	CALL_FUNCTION_0   None
202_0	COME_FROM         '190'
202	POP_JUMP_IF_FALSE '224'

205	LOAD_FAST         'macro_lines'
208	LOAD_ATTR         'append'
211	LOAD_FAST         'line'
214	CALL_FUNCTION_1   None
217	POP_TOP           None

218	CONTINUE          '112'
221	JUMP_FORWARD      '258'

224	LOAD_FAST         'in_macro'
227	POP_JUMP_IF_FALSE '258'

230	LOAD_GLOBAL       'tuple'
233	LOAD_FAST         'macro_lines'
236	CALL_FUNCTION_1   None
239	LOAD_FAST         'self'
242	LOAD_ATTR         '__macros'
245	LOAD_FAST         'macro_name'
248	STORE_SUBSCR      None

249	LOAD_CONST        0
252	STORE_FAST        'in_macro'
255	JUMP_FORWARD      '258'
258_0	COME_FROM         '221'
258_1	COME_FROM         '255'

258	LOAD_FAST         'line'
261	LOAD_ATTR         'split'
264	CALL_FUNCTION_0   None
267	STORE_FAST        'words'

270	LOAD_CONST        None
273	DUP_TOP           None
274	STORE_FAST        'host'
277	DUP_TOP           None
278	STORE_FAST        'user'
281	DUP_TOP           None
282	STORE_FAST        'passwd'
285	STORE_FAST        'acct'

288	LOAD_CONST        0
291	STORE_FAST        'default'

294	LOAD_CONST        0
297	STORE_FAST        'i'

300	SETUP_LOOP        '605'
303	LOAD_FAST         'i'
306	LOAD_GLOBAL       'len'
309	LOAD_FAST         'words'
312	CALL_FUNCTION_1   None
315	COMPARE_OP        '<'
318	POP_JUMP_IF_FALSE '604'

321	LOAD_FAST         'words'
324	LOAD_FAST         'i'
327	BINARY_SUBSCR     None
328	STORE_FAST        'w1'

331	LOAD_FAST         'i'
334	LOAD_CONST        1
337	BINARY_ADD        None
338	LOAD_GLOBAL       'len'
341	LOAD_FAST         'words'
344	CALL_FUNCTION_1   None
347	COMPARE_OP        '<'
350	POP_JUMP_IF_FALSE '370'

353	LOAD_FAST         'words'
356	LOAD_FAST         'i'
359	LOAD_CONST        1
362	BINARY_ADD        None
363	BINARY_SUBSCR     None
364	STORE_FAST        'w2'
367	JUMP_FORWARD      '376'

370	LOAD_CONST        None
373	STORE_FAST        'w2'
376_0	COME_FROM         '367'

376	LOAD_FAST         'w1'
379	LOAD_CONST        'default'
382	COMPARE_OP        '=='
385	POP_JUMP_IF_FALSE '397'

388	LOAD_CONST        1
391	STORE_FAST        'default'
394	JUMP_FORWARD      '591'

397	LOAD_FAST         'w1'
400	LOAD_CONST        'machine'
403	COMPARE_OP        '=='
406	POP_JUMP_IF_FALSE '440'
409	LOAD_FAST         'w2'
412_0	COME_FROM         '406'
412	POP_JUMP_IF_FALSE '440'

415	LOAD_FAST         'w2'
418	LOAD_ATTR         'lower'
421	CALL_FUNCTION_0   None
424	STORE_FAST        'host'

427	LOAD_FAST         'i'
430	LOAD_CONST        1
433	BINARY_ADD        None
434	STORE_FAST        'i'
437	JUMP_FORWARD      '591'

440	LOAD_FAST         'w1'
443	LOAD_CONST        'login'
446	COMPARE_OP        '=='
449	POP_JUMP_IF_FALSE '477'
452	LOAD_FAST         'w2'
455_0	COME_FROM         '449'
455	POP_JUMP_IF_FALSE '477'

458	LOAD_FAST         'w2'
461	STORE_FAST        'user'

464	LOAD_FAST         'i'
467	LOAD_CONST        1
470	BINARY_ADD        None
471	STORE_FAST        'i'
474	JUMP_FORWARD      '591'

477	LOAD_FAST         'w1'
480	LOAD_CONST        'password'
483	COMPARE_OP        '=='
486	POP_JUMP_IF_FALSE '514'
489	LOAD_FAST         'w2'
492_0	COME_FROM         '486'
492	POP_JUMP_IF_FALSE '514'

495	LOAD_FAST         'w2'
498	STORE_FAST        'passwd'

501	LOAD_FAST         'i'
504	LOAD_CONST        1
507	BINARY_ADD        None
508	STORE_FAST        'i'
511	JUMP_FORWARD      '591'

514	LOAD_FAST         'w1'
517	LOAD_CONST        'account'
520	COMPARE_OP        '=='
523	POP_JUMP_IF_FALSE '551'
526	LOAD_FAST         'w2'
529_0	COME_FROM         '523'
529	POP_JUMP_IF_FALSE '551'

532	LOAD_FAST         'w2'
535	STORE_FAST        'acct'

538	LOAD_FAST         'i'
541	LOAD_CONST        1
544	BINARY_ADD        None
545	STORE_FAST        'i'
548	JUMP_FORWARD      '591'

551	LOAD_FAST         'w1'
554	LOAD_CONST        'macdef'
557	COMPARE_OP        '=='
560	POP_JUMP_IF_FALSE '591'
563	LOAD_FAST         'w2'
566_0	COME_FROM         '560'
566	POP_JUMP_IF_FALSE '591'

569	LOAD_FAST         'w2'
572	STORE_FAST        'macro_name'

575	BUILD_LIST_0      None
578	STORE_FAST        'macro_lines'

581	LOAD_CONST        1
584	STORE_FAST        'in_macro'

587	BREAK_LOOP        None
588	JUMP_FORWARD      '591'
591_0	COME_FROM         '394'
591_1	COME_FROM         '437'
591_2	COME_FROM         '474'
591_3	COME_FROM         '511'
591_4	COME_FROM         '548'
591_5	COME_FROM         '588'

591	LOAD_FAST         'i'
594	LOAD_CONST        1
597	BINARY_ADD        None
598	STORE_FAST        'i'
601	JUMP_BACK         '303'
604	POP_BLOCK         None
605_0	COME_FROM         '300'

605	LOAD_FAST         'default'
608	POP_JUMP_IF_FALSE '668'

611	LOAD_FAST         'user'
614	JUMP_IF_TRUE_OR_POP '623'
617	LOAD_FAST         'self'
620	LOAD_ATTR         '__defuser'
623_0	COME_FROM         '614'
623	LOAD_FAST         'self'
626	STORE_ATTR        '__defuser'

629	LOAD_FAST         'passwd'
632	JUMP_IF_TRUE_OR_POP '641'
635	LOAD_FAST         'self'
638	LOAD_ATTR         '__defpasswd'
641_0	COME_FROM         '632'
641	LOAD_FAST         'self'
644	STORE_ATTR        '__defpasswd'

647	LOAD_FAST         'acct'
650	JUMP_IF_TRUE_OR_POP '659'
653	LOAD_FAST         'self'
656	LOAD_ATTR         '__defacct'
659_0	COME_FROM         '650'
659	LOAD_FAST         'self'
662	STORE_ATTR        '__defacct'
665	JUMP_FORWARD      '668'
668_0	COME_FROM         '665'

668	LOAD_FAST         'host'
671	POP_JUMP_IF_FALSE '112'

674	LOAD_FAST         'host'
677	LOAD_FAST         'self'
680	LOAD_ATTR         '__hosts'
683	COMPARE_OP        'in'
686	POP_JUMP_IF_FALSE '750'

689	LOAD_FAST         'self'
692	LOAD_ATTR         '__hosts'
695	LOAD_FAST         'host'
698	BINARY_SUBSCR     None
699	UNPACK_SEQUENCE_3 None
702	STORE_FAST        'ouser'
705	STORE_FAST        'opasswd'
708	STORE_FAST        'oacct'

711	LOAD_FAST         'user'
714	JUMP_IF_TRUE_OR_POP '720'
717	LOAD_FAST         'ouser'
720_0	COME_FROM         '714'
720	STORE_FAST        'user'

723	LOAD_FAST         'passwd'
726	JUMP_IF_TRUE_OR_POP '732'
729	LOAD_FAST         'opasswd'
732_0	COME_FROM         '726'
732	STORE_FAST        'passwd'

735	LOAD_FAST         'acct'
738	JUMP_IF_TRUE_OR_POP '744'
741	LOAD_FAST         'oacct'
744_0	COME_FROM         '738'
744	STORE_FAST        'acct'
747	JUMP_FORWARD      '750'
750_0	COME_FROM         '747'

750	LOAD_FAST         'user'
753	LOAD_FAST         'passwd'
756	LOAD_FAST         'acct'
759	BUILD_TUPLE_3     None
762	LOAD_FAST         'self'
765	LOAD_ATTR         '__hosts'
768	LOAD_FAST         'host'
771	STORE_SUBSCR      None
772	JUMP_BACK         '112'
775	JUMP_BACK         '112'
778	POP_BLOCK         None
779_0	COME_FROM         '109'

779	LOAD_FAST         'fp'
782	LOAD_ATTR         'close'
785	CALL_FUNCTION_0   None
788	POP_TOP           None
789	LOAD_CONST        None
792	RETURN_VALUE      None

Syntax error at or near `POP_BLOCK' token at offset 778

    def get_hosts(self):
        return self.__hosts.keys()

    def get_account(self, host):
        host = host.lower()
        user = passwd = acct = None
        if host in self.__hosts:
            user, passwd, acct = self.__hosts[host]
        user = user or self.__defuser
        passwd = passwd or self.__defpasswd
        acct = acct or self.__defacct
        return (user, passwd, acct)

    def get_macros(self):
        return self.__macros.keys()

    def get_macro(self, macro):
        return self.__macros[macro]


def test():
    if len(sys.argv) < 2:
        print test.__doc__
        sys.exit(0)
    debugging = 0
    rcfile = None
    while sys.argv[1] == '-d':
        debugging = debugging + 1
        del sys.argv[1]

    if sys.argv[1][:2] == '-r':
        rcfile = sys.argv[1][2:]
        del sys.argv[1]
    host = sys.argv[1]
    ftp = FTP(host)
    ftp.set_debuglevel(debugging)
    userid = passwd = acct = ''
    try:
        netrc = Netrc(rcfile)
    except IOError:
        if rcfile is not None:
            sys.stderr.write('Could not open account file -- using anonymous login.')
    else:
        try:
            userid, passwd, acct = netrc.get_account(host)
        except KeyError:
            sys.stderr.write('No account -- using anonymous login.')

    ftp.login(userid, passwd, acct)
    for file in sys.argv[2:]:
        if file[:2] == '-l':
            ftp.dir(file[2:])
        elif file[:2] == '-d':
            cmd = 'CWD'
            if file[2:]:
                cmd = cmd + ' ' + file[2:]
            resp = ftp.sendcmd(cmd)
        elif file == '-p':
            ftp.set_pasv(not ftp.passiveserver)
        else:
            ftp.retrbinary('RETR ' + file, sys.stdout.write, 1024)

    ftp.quit()
    return


if __name__ == '__main__':
    test()