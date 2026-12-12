# Embedded file name: scripts/common/Lib/compiler/pyassem.py
import dis
import types
import sys
from compiler import misc
from compiler.consts import CO_OPTIMIZED, CO_NEWLOCALS, CO_VARARGS, CO_VARKEYWORDS

class FlowGraph():

    def __init__(self):
        self.current = self.entry = Block()
        self.exit = Block('exit')
        self.blocks = misc.Set()
        self.blocks.add(self.entry)
        self.blocks.add(self.exit)

    def startBlock(self, block):
        if self._debug:
            if self.current:
                print 'end', repr(self.current)
                print '    next', self.current.next
                print '    prev', self.current.prev
                print '   ', self.current.get_children()
            print repr(block)
        self.current = block

    def nextBlock(self, block = None):
        if block is None:
            block = self.newBlock()
        self.current.addNext(block)
        self.startBlock(block)
        return

    def newBlock(self):
        b = Block()
        self.blocks.add(b)
        return b

    def startExitBlock(self):
        self.startBlock(self.exit)

    _debug = 0

    def _enable_debug(self):
        self._debug = 1

    def _disable_debug(self):
        self._debug = 0

    def emit(self, *inst):
        if self._debug:
            print '\t', inst
        if len(inst) == 2 and isinstance(inst[1], Block):
            self.current.addOutEdge(inst[1])
        self.current.emit(inst)

    def getBlocksInOrder(self):
        order = order_blocks(self.entry, self.exit)
        return order

    def getBlocks(self):
        return self.blocks.elements()

    def getRoot(self):
        return self.entry

    def getContainedGraphs(self):
        l = []
        for b in self.getBlocks():
            l.extend(b.getContainedGraphs())

        return l


def order_blocks--- This code section failed: ---

0	BUILD_LIST_0      None
3	STORE_FAST        'order'

6	LOAD_GLOBAL       'set'
9	CALL_FUNCTION_0   None
12	STORE_DEREF       'remaining'

15	LOAD_FAST         'start_block'
18	BUILD_LIST_1      None
21	STORE_FAST        'todo'

24	SETUP_LOOP        '131'
27	LOAD_FAST         'todo'
30	POP_JUMP_IF_FALSE '130'

33	LOAD_FAST         'todo'
36	LOAD_ATTR         'pop'
39	CALL_FUNCTION_0   None
42	STORE_FAST        'b'

45	LOAD_FAST         'b'
48	LOAD_DEREF        'remaining'
51	COMPARE_OP        'in'
54	POP_JUMP_IF_FALSE '63'

57	CONTINUE          '27'
60	JUMP_FORWARD      '63'
63_0	COME_FROM         '60'

63	LOAD_DEREF        'remaining'
66	LOAD_ATTR         'add'
69	LOAD_FAST         'b'
72	CALL_FUNCTION_1   None
75	POP_TOP           None

76	SETUP_LOOP        '127'
79	LOAD_FAST         'b'
82	LOAD_ATTR         'get_children'
85	CALL_FUNCTION_0   None
88	GET_ITER          None
89	FOR_ITER          '126'
92	STORE_FAST        'c'

95	LOAD_FAST         'c'
98	LOAD_DEREF        'remaining'
101	COMPARE_OP        'not in'
104	POP_JUMP_IF_FALSE '89'

107	LOAD_FAST         'todo'
110	LOAD_ATTR         'append'
113	LOAD_FAST         'c'
116	CALL_FUNCTION_1   None
119	POP_TOP           None
120	JUMP_BACK         '89'
123	JUMP_BACK         '89'
126	POP_BLOCK         None
127_0	COME_FROM         '76'
127	JUMP_BACK         '27'
130	POP_BLOCK         None
131_0	COME_FROM         '24'

131	BUILD_MAP         None
134	STORE_DEREF       'dominators'

137	SETUP_LOOP        '294'
140	LOAD_DEREF        'remaining'
143	GET_ITER          None
144	FOR_ITER          '293'
147	STORE_FAST        'b'

150	LOAD_GLOBAL       '__debug__'
153	POP_JUMP_IF_FALSE '168'
156	LOAD_FAST         'b'
159	LOAD_ATTR         'next'
162_0	COME_FROM         '153'
162	POP_JUMP_IF_FALSE '168'

165	JUMP_FORWARD      '168'
168_0	COME_FROM         '165'

168	LOAD_DEREF        'dominators'
171	LOAD_ATTR         'setdefault'
174	LOAD_FAST         'b'
177	LOAD_GLOBAL       'set'
180	CALL_FUNCTION_0   None
183	CALL_FUNCTION_2   None
186	POP_TOP           None

187	SETUP_LOOP        '290'
190	LOAD_FAST         'b'
193	LOAD_ATTR         'get_followers'
196	CALL_FUNCTION_0   None
199	GET_ITER          None
200	FOR_ITER          '289'
203	STORE_FAST        'c'

206	SETUP_LOOP        '286'

209	LOAD_DEREF        'dominators'
212	LOAD_ATTR         'setdefault'
215	LOAD_FAST         'c'
218	LOAD_GLOBAL       'set'
221	CALL_FUNCTION_0   None
224	CALL_FUNCTION_2   None
227	LOAD_ATTR         'add'
230	LOAD_FAST         'b'
233	CALL_FUNCTION_1   None
236	POP_TOP           None

237	LOAD_FAST         'c'
240	LOAD_ATTR         'prev'
243	POP_JUMP_IF_FALSE '281'
246	LOAD_FAST         'c'
249	LOAD_ATTR         'prev'
252	LOAD_CONST        0
255	BINARY_SUBSCR     None
256	LOAD_FAST         'b'
259	COMPARE_OP        'is not'
262_0	COME_FROM         '243'
262	POP_JUMP_IF_FALSE '281'

265	LOAD_FAST         'c'
268	LOAD_ATTR         'prev'
271	LOAD_CONST        0
274	BINARY_SUBSCR     None
275	STORE_FAST        'c'
278	JUMP_BACK         '209'

281	BREAK_LOOP        None
282	JUMP_BACK         '209'
285	POP_BLOCK         None
286_0	COME_FROM         '206'
286	JUMP_BACK         '200'
289	POP_BLOCK         None
290_0	COME_FROM         '187'
290	JUMP_BACK         '144'
293	POP_BLOCK         None
294_0	COME_FROM         '137'

294	LOAD_CLOSURE      'dominators'
297	LOAD_CLOSURE      'remaining'
303	LOAD_CONST        '<code_object find_next>'
306	MAKE_CLOSURE_0    None
309	STORE_FAST        'find_next'

312	LOAD_FAST         'start_block'
315	STORE_FAST        'b'

318	SETUP_LOOP        '439'

321	LOAD_FAST         'order'
324	LOAD_ATTR         'append'
327	LOAD_FAST         'b'
330	CALL_FUNCTION_1   None
333	POP_TOP           None

334	LOAD_DEREF        'remaining'
337	LOAD_ATTR         'discard'
340	LOAD_FAST         'b'
343	CALL_FUNCTION_1   None
346	POP_TOP           None

347	LOAD_FAST         'b'
350	LOAD_ATTR         'next'
353	POP_JUMP_IF_FALSE '375'

356	LOAD_FAST         'b'
359	LOAD_ATTR         'next'
362	LOAD_CONST        0
365	BINARY_SUBSCR     None
366	STORE_FAST        'b'

369	CONTINUE          '321'
372	JUMP_FORWARD      '416'

375	LOAD_FAST         'b'
378	LOAD_FAST         'exit_block'
381	COMPARE_OP        'is not'
384	POP_JUMP_IF_FALSE '416'
387	LOAD_FAST         'b'
390	LOAD_ATTR         'has_unconditional_transfer'
393	CALL_FUNCTION_0   None
396	UNARY_NOT         None
397_0	COME_FROM         '384'
397	POP_JUMP_IF_FALSE '416'

400	LOAD_FAST         'order'
403	LOAD_ATTR         'append'
406	LOAD_FAST         'exit_block'
409	CALL_FUNCTION_1   None
412	POP_TOP           None
413	JUMP_FORWARD      '416'
416_0	COME_FROM         '372'
416_1	COME_FROM         '413'

416	LOAD_DEREF        'remaining'
419	POP_JUMP_IF_TRUE  '426'

422	BREAK_LOOP        None
423	JUMP_FORWARD      '426'
426_0	COME_FROM         '423'

426	LOAD_FAST         'find_next'
429	CALL_FUNCTION_0   None
432	STORE_FAST        'b'
435	JUMP_BACK         '321'
438	POP_BLOCK         None
439_0	COME_FROM         '318'

439	LOAD_FAST         'order'
442	RETURN_VALUE      None
-1	RETURN_LAST       None

Syntax error at or near `POP_BLOCK' token at offset 285


class Block():
    _count = 0

    def __init__(self, label = ''):
        self.insts = []
        self.outEdges = set()
        self.label = label
        self.bid = Block._count
        self.next = []
        self.prev = []
        Block._count = Block._count + 1

    def __repr__(self):
        if self.label:
            return '<block %s id=%d>' % (self.label, self.bid)
        else:
            return '<block id=%d>' % self.bid

    def __str__(self):
        insts = map(str, self.insts)
        return '<block %s %d:\n%s>' % (self.label, self.bid, '\n'.join(insts))

    def emit(self, inst):
        op = inst[0]
        self.insts.append(inst)

    def getInstructions(self):
        return self.insts

    def addOutEdge(self, block):
        self.outEdges.add(block)

    def addNext(self, block):
        self.next.append(block)
        block.prev.append(self)

    _uncond_transfer = ('RETURN_VALUE', 'RAISE_VARARGS', 'JUMP_ABSOLUTE', 'JUMP_FORWARD', 'CONTINUE_LOOP')

    def has_unconditional_transfer(self):
        try:
            op, arg = self.insts[-1]
        except (IndexError, ValueError):
            return

        return op in self._uncond_transfer

    def get_children(self):
        return list(self.outEdges) + self.next

    def get_followers(self):
        followers = set(self.next)
        for inst in self.insts:
            if inst[0] in PyFlowGraph.hasjrel:
                followers.add(inst[1])

        return followers

    def getContainedGraphs(self):
        contained = []
        for inst in self.insts:
            if len(inst) == 1:
                continue
            op = inst[1]
            if hasattr(op, 'graph'):
                contained.append(op.graph)

        return contained


RAW = 'RAW'
FLAT = 'FLAT'
CONV = 'CONV'
DONE = 'DONE'

class PyFlowGraph(FlowGraph):
    super_init = FlowGraph.__init__

    def __init__(self, name, filename, args = (), optimized = 0, klass = None):
        self.super_init()
        self.name = name
        self.filename = filename
        self.docstring = None
        self.args = args
        self.argcount = getArgCount(args)
        self.klass = klass
        if optimized:
            self.flags = CO_OPTIMIZED | CO_NEWLOCALS
        else:
            self.flags = 0
        self.consts = []
        self.names = []
        self.freevars = []
        self.cellvars = []
        self.closure = []
        self.varnames = list(args) or []
        for i in range(len(self.varnames)):
            var = self.varnames[i]
            if isinstance(var, TupleArg):
                self.varnames[i] = var.getName()

        self.stage = RAW
        return

    def setDocstring(self, doc):
        self.docstring = doc

    def setFlag(self, flag):
        self.flags = self.flags | flag
        if flag == CO_VARARGS:
            self.argcount = self.argcount - 1

    def checkFlag(self, flag):
        if self.flags & flag:
            return 1

    def setFreeVars(self, names):
        self.freevars = list(names)

    def setCellVars(self, names):
        self.cellvars = names

    def getCode(self):
        self.computeStackDepth()
        self.flattenGraph()
        self.convertArgs()
        self.makeByteCode()
        return self.newCodeObject()

    def dump(self, io = None):
        if io:
            save = sys.stdout
            sys.stdout = io
        pc = 0
        for t in self.insts:
            opname = t[0]
            if opname == 'SET_LINENO':
                print
            if len(t) == 1:
                print '\t', '%3d' % pc, opname
                pc = pc + 1
            else:
                print '\t', '%3d' % pc, opname, t[1]
                pc = pc + 3

        if io:
            sys.stdout = save

    def computeStackDepth(self):
        depth = {}
        exit = None
        for b in self.getBlocks():
            depth[b] = findDepth(b.getInstructions())

        seen = {}

        def max_depth(b, d):
            if b in seen:
                return d
            seen[b] = 1
            d = d + depth[b]
            children = b.get_children()
            if children:
                return max([ max_depth(c, d) for c in children ])
            elif not b.label == 'exit':
                return max_depth(self.exit, d)
            else:
                return d

        self.stacksize = max_depth(self.entry, 0)
        return

    def flattenGraph(self):
        self.insts = insts = []
        pc = 0
        begin = {}
        end = {}
        for b in self.getBlocksInOrder():
            begin[b] = pc
            for inst in b.getInstructions():
                insts.append(inst)
                if len(inst) == 1:
                    pc = pc + 1
                elif inst[0] != 'SET_LINENO':
                    pc = pc + 3

            end[b] = pc

        pc = 0
        for i in range(len(insts)):
            inst = insts[i]
            if len(inst) == 1:
                pc = pc + 1
            elif inst[0] != 'SET_LINENO':
                pc = pc + 3
            opname = inst[0]
            if opname in self.hasjrel:
                oparg = inst[1]
                offset = begin[oparg] - pc
                insts[i] = (opname, offset)
            elif opname in self.hasjabs:
                insts[i] = (opname, begin[inst[1]])

        self.stage = FLAT

    hasjrel = set()
    for i in dis.hasjrel:
        hasjrel.add(dis.opname[i])

    hasjabs = set()
    for i in dis.hasjabs:
        hasjabs.add(dis.opname[i])

    def convertArgs(self):
        self.consts.insert(0, self.docstring)
        self.sort_cellvars()
        for i in range(len(self.insts)):
            t = self.insts[i]
            if len(t) == 2:
                opname, oparg = t
                conv = self._converters.get(opname, None)
                if conv:
                    self.insts[i] = (opname, conv(self, oparg))

        self.stage = CONV
        return

    def sort_cellvars(self):
        cells = {}
        for name in self.cellvars:
            cells[name] = 1

        self.cellvars = [ name for name in self.varnames if name in cells ]
        for name in self.cellvars:
            del cells[name]

        self.cellvars = self.cellvars + cells.keys()
        self.closure = self.cellvars + self.freevars

    def _lookupName(self, name, list):
        t = type(name)
        for i in range(len(list)):
            if t == type(list[i]) and list[i] == name:
                return i

        end = len(list)
        list.append(name)
        return end

    _converters = {}

    def _convert_LOAD_CONST(self, arg):
        if hasattr(arg, 'getCode'):
            arg = arg.getCode()
        return self._lookupName(arg, self.consts)

    def _convert_LOAD_FAST(self, arg):
        self._lookupName(arg, self.names)
        return self._lookupName(arg, self.varnames)

    _convert_STORE_FAST = _convert_LOAD_FAST
    _convert_DELETE_FAST = _convert_LOAD_FAST

    def _convert_LOAD_NAME(self, arg):
        if self.klass is None:
            self._lookupName(arg, self.varnames)
        return self._lookupName(arg, self.names)

    def _convert_NAME(self, arg):
        if self.klass is None:
            self._lookupName(arg, self.varnames)
        return self._lookupName(arg, self.names)

    _convert_STORE_NAME = _convert_NAME
    _convert_DELETE_NAME = _convert_NAME
    _convert_IMPORT_NAME = _convert_NAME
    _convert_IMPORT_FROM = _convert_NAME
    _convert_STORE_ATTR = _convert_NAME
    _convert_LOAD_ATTR = _convert_NAME
    _convert_DELETE_ATTR = _convert_NAME
    _convert_LOAD_GLOBAL = _convert_NAME
    _convert_STORE_GLOBAL = _convert_NAME
    _convert_DELETE_GLOBAL = _convert_NAME

    def _convert_DEREF(self, arg):
        self._lookupName(arg, self.names)
        self._lookupName(arg, self.varnames)
        return self._lookupName(arg, self.closure)

    _convert_LOAD_DEREF = _convert_DEREF
    _convert_STORE_DEREF = _convert_DEREF

    def _convert_LOAD_CLOSURE(self, arg):
        self._lookupName(arg, self.varnames)
        return self._lookupName(arg, self.closure)

    _cmp = list(dis.cmp_op)

    def _convert_COMPARE_OP(self, arg):
        return self._cmp.index(arg)

    for name, obj in locals().items():
        if name[:9] == '_convert_':
            opname = name[9:]
            _converters[opname] = obj

    del name
    del obj
    del opname

    def makeByteCode(self):
        self.lnotab = lnotab = LineAddrTable()
        for t in self.insts:
            opname = t[0]
            if len(t) == 1:
                lnotab.addCode(self.opnum[opname])
            else:
                oparg = t[1]
                if opname == 'SET_LINENO':
                    lnotab.nextLine(oparg)
                    continue
                hi, lo = twobyte(oparg)
                try:
                    lnotab.addCode(self.opnum[opname], lo, hi)
                except ValueError:
                    print opname, oparg
                    print self.opnum[opname], lo, hi
                    raise

        self.stage = DONE

    opnum = {}
    for num in range(len(dis.opname)):
        opnum[dis.opname[num]] = num

    del num

    def newCodeObject(self):
        if self.flags & CO_NEWLOCALS == 0:
            nlocals = 0
        else:
            nlocals = len(self.varnames)
        argcount = self.argcount
        if self.flags & CO_VARKEYWORDS:
            argcount = argcount - 1
        return types.CodeType(argcount, nlocals, self.stacksize, self.flags, self.lnotab.getCode(), self.getConsts(), tuple(self.names), tuple(self.varnames), self.filename, self.name, self.lnotab.firstline, self.lnotab.getTable(), tuple(self.freevars), tuple(self.cellvars))

    def getConsts(self):
        l = []
        for elt in self.consts:
            if isinstance(elt, PyFlowGraph):
                elt = elt.getCode()
            l.append(elt)

        return tuple(l)


def isJump(opname):
    if opname[:4] == 'JUMP':
        return 1


class TupleArg():

    def __init__(self, count, names):
        self.count = count
        self.names = names

    def __repr__(self):
        return 'TupleArg(%s, %s)' % (self.count, self.names)

    def getName(self):
        return '.%d' % self.count


def getArgCount(args):
    argcount = len(args)
    if args:
        for arg in args:
            if isinstance(arg, TupleArg):
                numNames = len(misc.flatten(arg.names))
                argcount = argcount - numNames

    return argcount


def twobyte(val):
    return divmod(val, 256)


class LineAddrTable():

    def __init__(self):
        self.code = []
        self.codeOffset = 0
        self.firstline = 0
        self.lastline = 0
        self.lastoff = 0
        self.lnotab = []

    def addCode(self, *args):
        for arg in args:
            self.code.append(chr(arg))

        self.codeOffset = self.codeOffset + len(args)

    def nextLine(self, lineno):
        if self.firstline == 0:
            self.firstline = lineno
            self.lastline = lineno
        else:
            addr = self.codeOffset - self.lastoff
            line = lineno - self.lastline
            if line >= 0:
                push = self.lnotab.append
                while addr > 255:
                    push(255)
                    push(0)
                    addr -= 255

                while line > 255:
                    push(addr)
                    push(255)
                    line -= 255
                    addr = 0

                if addr > 0 or line > 0:
                    push(addr)
                    push(line)
                self.lastline = lineno
                self.lastoff = self.codeOffset

    def getCode(self):
        return ''.join(self.code)

    def getTable(self):
        return ''.join(map(chr, self.lnotab))


class StackDepthTracker():

    def findDepth(self, insts, debug = 0):
        depth = 0
        maxDepth = 0
        for i in insts:
            opname = i[0]
            if debug:
                print i,
            delta = self.effect.get(opname, None)
            if delta is not None:
                depth = depth + delta
            else:
                for pat, pat_delta in self.patterns:
                    if opname[:len(pat)] == pat:
                        delta = pat_delta
                        depth = depth + delta
                        break

                if delta is None:
                    meth = getattr(self, opname, None)
                    if meth is not None:
                        depth = depth + meth(i[1])
            if depth > maxDepth:
                maxDepth = depth
            if debug:
                print depth, maxDepth

        return maxDepth

    effect = {'POP_TOP': -1,
     'DUP_TOP': 1,
     'LIST_APPEND': -1,
     'SET_ADD': -1,
     'MAP_ADD': -2,
     'SLICE+1': -1,
     'SLICE+2': -1,
     'SLICE+3': -2,
     'STORE_SLICE+0': -1,
     'STORE_SLICE+1': -2,
     'STORE_SLICE+2': -2,
     'STORE_SLICE+3': -3,
     'DELETE_SLICE+0': -1,
     'DELETE_SLICE+1': -2,
     'DELETE_SLICE+2': -2,
     'DELETE_SLICE+3': -3,
     'STORE_SUBSCR': -3,
     'DELETE_SUBSCR': -2,
     'PRINT_ITEM': -1,
     'RETURN_VALUE': -1,
     'YIELD_VALUE': -1,
     'EXEC_STMT': -3,
     'BUILD_CLASS': -2,
     'STORE_NAME': -1,
     'STORE_ATTR': -2,
     'DELETE_ATTR': -1,
     'STORE_GLOBAL': -1,
     'BUILD_MAP': 1,
     'COMPARE_OP': -1,
     'STORE_FAST': -1,
     'IMPORT_STAR': -1,
     'IMPORT_NAME': -1,
     'IMPORT_FROM': 1,
     'LOAD_ATTR': 0,
     'SETUP_EXCEPT': 3,
     'SETUP_FINALLY': 3,
     'FOR_ITER': 1,
     'WITH_CLEANUP': -1}
    patterns = [('BINARY_', -1), ('LOAD_', 1)]

    def UNPACK_SEQUENCE(self, count):
        return count - 1

    def BUILD_TUPLE(self, count):
        return -count + 1

    def BUILD_LIST(self, count):
        return -count + 1

    def BUILD_SET(self, count):
        return -count + 1

    def CALL_FUNCTION(self, argc):
        hi, lo = divmod(argc, 256)
        return -(lo + hi * 2)

    def CALL_FUNCTION_VAR(self, argc):
        return self.CALL_FUNCTION(argc) - 1

    def CALL_FUNCTION_KW(self, argc):
        return self.CALL_FUNCTION(argc) - 1

    def CALL_FUNCTION_VAR_KW(self, argc):
        return self.CALL_FUNCTION(argc) - 2

    def MAKE_FUNCTION(self, argc):
        return -argc

    def MAKE_CLOSURE(self, argc):
        return -argc

    def BUILD_SLICE(self, argc):
        if argc == 2:
            return -1
        if argc == 3:
            return -2

    def DUP_TOPX(self, argc):
        return argc


findDepth = StackDepthTracker().findDepth