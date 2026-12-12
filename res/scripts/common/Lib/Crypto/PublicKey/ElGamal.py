# Embedded file name: scripts/common/Lib/Crypto/PublicKey/ElGamal.py
__revision__ = '$Id$'
__all__ = ['generate',
 'construct',
 'error',
 'ElGamalobj']
from Crypto.PublicKey.pubkey import *
from Crypto.Util import number
from Crypto import Random

class error(Exception):
    pass


def generate--- This code section failed: ---

0	LOAD_GLOBAL       'ElGamalobj'
3	CALL_FUNCTION_0   None
6	STORE_FAST        'obj'

9	LOAD_FAST         'progress_func'
12	POP_JUMP_IF_FALSE '28'

15	LOAD_FAST         'progress_func'
18	LOAD_CONST        'p\n'
21	CALL_FUNCTION_1   None
24	POP_TOP           None
25	JUMP_FORWARD      '28'
28_0	COME_FROM         '25'

28	SETUP_LOOP        '105'

31	LOAD_GLOBAL       'bignum'
34	LOAD_GLOBAL       'getPrime'
37	LOAD_FAST         'bits'
40	LOAD_CONST        1
43	BINARY_SUBTRACT   None
44	LOAD_FAST         'randfunc'
47	CALL_FUNCTION_2   None
50	CALL_FUNCTION_1   None
53	STORE_FAST        'q'

56	LOAD_CONST        2
59	LOAD_FAST         'q'
62	BINARY_MULTIPLY   None
63	LOAD_CONST        1
66	BINARY_ADD        None
67	LOAD_FAST         'obj'
70	STORE_ATTR        'p'

73	LOAD_GLOBAL       'number'
76	LOAD_ATTR         'isPrime'
79	LOAD_FAST         'obj'
82	LOAD_ATTR         'p'
85	LOAD_CONST        'randfunc'
88	LOAD_FAST         'randfunc'
91	CALL_FUNCTION_257 None
94	POP_JUMP_IF_FALSE '31'

97	BREAK_LOOP        None
98	JUMP_BACK         '31'
101	JUMP_BACK         '31'
104	POP_BLOCK         None
105_0	COME_FROM         '28'

105	LOAD_FAST         'progress_func'
108	POP_JUMP_IF_FALSE '124'

111	LOAD_FAST         'progress_func'
114	LOAD_CONST        'g\n'
117	CALL_FUNCTION_1   None
120	POP_TOP           None
121	JUMP_FORWARD      '124'
124_0	COME_FROM         '121'

124	SETUP_LOOP        '379'

127	LOAD_GLOBAL       'number'
130	LOAD_ATTR         'getRandomRange'
133	LOAD_CONST        3
136	LOAD_FAST         'obj'
139	LOAD_ATTR         'p'
142	LOAD_FAST         'randfunc'
145	CALL_FUNCTION_3   None
148	LOAD_FAST         'obj'
151	STORE_ATTR        'g'

154	LOAD_CONST        1
157	STORE_FAST        'safe'

160	LOAD_GLOBAL       'pow'
163	LOAD_FAST         'obj'
166	LOAD_ATTR         'g'
169	LOAD_CONST        2
172	LOAD_FAST         'obj'
175	LOAD_ATTR         'p'
178	CALL_FUNCTION_3   None
181	LOAD_CONST        1
184	COMPARE_OP        '=='
187	POP_JUMP_IF_FALSE '199'

190	LOAD_CONST        0
193	STORE_FAST        'safe'
196	JUMP_FORWARD      '199'
199_0	COME_FROM         '196'

199	LOAD_FAST         'safe'
202	POP_JUMP_IF_FALSE '244'
205	LOAD_GLOBAL       'pow'
208	LOAD_FAST         'obj'
211	LOAD_ATTR         'g'
214	LOAD_FAST         'q'
217	LOAD_FAST         'obj'
220	LOAD_ATTR         'p'
223	CALL_FUNCTION_3   None
226	LOAD_CONST        1
229	COMPARE_OP        '=='
232_0	COME_FROM         '202'
232	POP_JUMP_IF_FALSE '244'

235	LOAD_CONST        0
238	STORE_FAST        'safe'
241	JUMP_FORWARD      '244'
244_0	COME_FROM         '241'

244	LOAD_FAST         'safe'
247	POP_JUMP_IF_FALSE '294'
250	LOAD_GLOBAL       'divmod'
253	LOAD_FAST         'obj'
256	LOAD_ATTR         'p'
259	LOAD_CONST        1
262	BINARY_SUBTRACT   None
263	LOAD_FAST         'obj'
266	LOAD_ATTR         'g'
269	CALL_FUNCTION_2   None
272	LOAD_CONST        1
275	BINARY_SUBSCR     None
276	LOAD_CONST        0
279	COMPARE_OP        '=='
282_0	COME_FROM         '247'
282	POP_JUMP_IF_FALSE '294'

285	LOAD_CONST        0
288	STORE_FAST        'safe'
291	JUMP_FORWARD      '294'
294_0	COME_FROM         '291'

294	LOAD_GLOBAL       'number'
297	LOAD_ATTR         'inverse'
300	LOAD_FAST         'obj'
303	LOAD_ATTR         'g'
306	LOAD_FAST         'obj'
309	LOAD_ATTR         'p'
312	CALL_FUNCTION_2   None
315	STORE_FAST        'ginv'

318	LOAD_FAST         'safe'
321	POP_JUMP_IF_FALSE '365'
324	LOAD_GLOBAL       'divmod'
327	LOAD_FAST         'obj'
330	LOAD_ATTR         'p'
333	LOAD_CONST        1
336	BINARY_SUBTRACT   None
337	LOAD_FAST         'ginv'
340	CALL_FUNCTION_2   None
343	LOAD_CONST        1
346	BINARY_SUBSCR     None
347	LOAD_CONST        0
350	COMPARE_OP        '=='
353_0	COME_FROM         '321'
353	POP_JUMP_IF_FALSE '365'

356	LOAD_CONST        0
359	STORE_FAST        'safe'
362	JUMP_FORWARD      '365'
365_0	COME_FROM         '362'

365	LOAD_FAST         'safe'
368	POP_JUMP_IF_FALSE '127'

371	BREAK_LOOP        None
372	JUMP_BACK         '127'
375	JUMP_BACK         '127'
378	POP_BLOCK         None
379_0	COME_FROM         '124'

379	LOAD_FAST         'progress_func'
382	POP_JUMP_IF_FALSE '398'

385	LOAD_FAST         'progress_func'
388	LOAD_CONST        'x\n'
391	CALL_FUNCTION_1   None
394	POP_TOP           None
395	JUMP_FORWARD      '398'
398_0	COME_FROM         '395'

398	LOAD_GLOBAL       'number'
401	LOAD_ATTR         'getRandomRange'
404	LOAD_CONST        2
407	LOAD_FAST         'obj'
410	LOAD_ATTR         'p'
413	LOAD_CONST        1
416	BINARY_SUBTRACT   None
417	LOAD_FAST         'randfunc'
420	CALL_FUNCTION_3   None
423	LOAD_FAST         'obj'
426	STORE_ATTR        'x'

429	LOAD_FAST         'progress_func'
432	POP_JUMP_IF_FALSE '448'

435	LOAD_FAST         'progress_func'
438	LOAD_CONST        'y\n'
441	CALL_FUNCTION_1   None
444	POP_TOP           None
445	JUMP_FORWARD      '448'
448_0	COME_FROM         '445'

448	LOAD_GLOBAL       'pow'
451	LOAD_FAST         'obj'
454	LOAD_ATTR         'g'
457	LOAD_FAST         'obj'
460	LOAD_ATTR         'x'
463	LOAD_FAST         'obj'
466	LOAD_ATTR         'p'
469	CALL_FUNCTION_3   None
472	LOAD_FAST         'obj'
475	STORE_ATTR        'y'

478	LOAD_FAST         'obj'
481	RETURN_VALUE      None
-1	RETURN_LAST       None

Syntax error at or near `POP_BLOCK' token at offset 104


def construct(tup):
    obj = ElGamalobj()
    if len(tup) not in (3, 4):
        raise ValueError('argument for construct() wrong length')
    for i in range(len(tup)):
        field = obj.keydata[i]
        setattr(obj, field, tup[i])

    return obj


class ElGamalobj(pubkey):
    keydata = ['p',
     'g',
     'y',
     'x']

    def __init__(self, randfunc = None):
        if randfunc is None:
            randfunc = Random.new().read
        self._randfunc = randfunc
        return

    def encrypt(self, plaintext, K):
        return pubkey.encrypt(self, plaintext, K)

    def decrypt(self, ciphertext):
        return pubkey.decrypt(self, ciphertext)

    def sign(self, M, K):
        return pubkey.sign(self, M, K)

    def verify(self, M, signature):
        return pubkey.verify(self, M, signature)

    def _encrypt(self, M, K):
        a = pow(self.g, K, self.p)
        b = M * pow(self.y, K, self.p) % self.p
        return (a, b)

    def _decrypt(self, M):
        if not hasattr(self, 'x'):
            raise TypeError('Private key not available in this object')
        r = number.getRandomRange(2, self.p - 1, self._randfunc)
        a_blind = M[0] * pow(self.g, r, self.p) % self.p
        ax = pow(a_blind, self.x, self.p)
        plaintext_blind = M[1] * inverse(ax, self.p) % self.p
        plaintext = plaintext_blind * pow(self.y, r, self.p) % self.p
        return plaintext

    def _sign(self, M, K):
        if not hasattr(self, 'x'):
            raise TypeError('Private key not available in this object')
        p1 = self.p - 1
        if GCD(K, p1) != 1:
            raise ValueError('Bad K value: GCD(K,p-1)!=1')
        a = pow(self.g, K, self.p)
        t = (M - self.x * a) % p1
        while t < 0:
            t = t + p1

        b = t * inverse(K, p1) % p1
        return (a, b)

    def _verify(self, M, sig):
        if sig[0] < 1 or sig[0] > self.p - 1:
            return 0
        v1 = pow(self.y, sig[0], self.p)
        v1 = v1 * pow(sig[0], sig[1], self.p) % self.p
        v2 = pow(self.g, M, self.p)
        if v1 == v2:
            return 1
        return 0

    def size(self):
        return number.size(self.p) - 1

    def has_private(self):
        if hasattr(self, 'x'):
            return 1
        else:
            return 0

    def publickey(self):
        return construct((self.p, self.g, self.y))


object = ElGamalobj