# Embedded file name: scripts/common/Lib/idlelib/ReplaceDialog.py
from Tkinter import *
from idlelib import SearchEngine
from idlelib.SearchDialogBase import SearchDialogBase
import re

def replace(text):
    root = text._root()
    engine = SearchEngine.get(root)
    if not hasattr(engine, '_replacedialog'):
        engine._replacedialog = ReplaceDialog(root, engine)
    dialog = engine._replacedialog
    dialog.open(text)


class ReplaceDialog(SearchDialogBase):
    title = 'Replace Dialog'
    icon = 'Replace'

    def __init__(self, root, engine):
        SearchDialogBase.__init__(self, root, engine)
        self.replvar = StringVar(root)

    def open(self, text):
        SearchDialogBase.open(self, text)
        try:
            first = text.index('sel.first')
        except TclError:
            first = None

        try:
            last = text.index('sel.last')
        except TclError:
            last = None

        first = first or text.index('insert')
        last = last or first
        self.show_hit(first, last)
        self.ok = 1
        return

    def create_entries(self):
        SearchDialogBase.create_entries(self)
        self.replent = self.make_entry('Replace with:', self.replvar)[0]

    def create_command_buttons(self):
        SearchDialogBase.create_command_buttons(self)
        self.make_button('Find', self.find_it)
        self.make_button('Replace', self.replace_it)
        self.make_button('Replace+Find', self.default_command, 1)
        self.make_button('Replace All', self.replace_all)

    def find_it(self, event = None):
        self.do_find(0)

    def replace_it(self, event = None):
        if self.do_find(self.ok):
            self.do_replace()

    def default_command(self, event = None):
        if self.do_find(self.ok):
            if self.do_replace():
                self.do_find(0)

    def _replace_expand(self, m, repl):
        if self.engine.isre():
            try:
                new = m.expand(repl)
            except re.error:
                self.engine.report_error(repl, 'Invalid Replace Expression')
                new = None

        else:
            new = repl
        return new

    def replace_all--- This code section failed: ---

0	LOAD_FAST         'self'
3	LOAD_ATTR         'engine'
6	LOAD_ATTR         'getprog'
9	CALL_FUNCTION_0   None
12	STORE_FAST        'prog'

15	LOAD_FAST         'prog'
18	POP_JUMP_IF_TRUE  '25'

21	LOAD_CONST        None
24	RETURN_END_IF     None

25	LOAD_FAST         'self'
28	LOAD_ATTR         'replvar'
31	LOAD_ATTR         'get'
34	CALL_FUNCTION_0   None
37	STORE_FAST        'repl'

40	LOAD_FAST         'self'
43	LOAD_ATTR         'text'
46	STORE_FAST        'text'

49	LOAD_FAST         'self'
52	LOAD_ATTR         'engine'
55	LOAD_ATTR         'search_text'
58	LOAD_FAST         'text'
61	LOAD_FAST         'prog'
64	CALL_FUNCTION_2   None
67	STORE_FAST        'res'

70	LOAD_FAST         'res'
73	POP_JUMP_IF_TRUE  '90'

76	LOAD_FAST         'text'
79	LOAD_ATTR         'bell'
82	CALL_FUNCTION_0   None
85	POP_TOP           None

86	LOAD_CONST        None
89	RETURN_END_IF     None

90	LOAD_FAST         'text'
93	LOAD_ATTR         'tag_remove'
96	LOAD_CONST        'sel'
99	LOAD_CONST        '1.0'
102	LOAD_CONST        'end'
105	CALL_FUNCTION_3   None
108	POP_TOP           None

109	LOAD_FAST         'text'
112	LOAD_ATTR         'tag_remove'
115	LOAD_CONST        'hit'
118	LOAD_CONST        '1.0'
121	LOAD_CONST        'end'
124	CALL_FUNCTION_3   None
127	POP_TOP           None

128	LOAD_FAST         'res'
131	LOAD_CONST        0
134	BINARY_SUBSCR     None
135	STORE_FAST        'line'

138	LOAD_FAST         'res'
141	LOAD_CONST        1
144	BINARY_SUBSCR     None
145	LOAD_ATTR         'start'
148	CALL_FUNCTION_0   None
151	STORE_FAST        'col'

154	LOAD_FAST         'self'
157	LOAD_ATTR         'engine'
160	LOAD_ATTR         'iswrap'
163	CALL_FUNCTION_0   None
166	POP_JUMP_IF_FALSE '184'

169	LOAD_CONST        1
172	STORE_FAST        'line'

175	LOAD_CONST        0
178	STORE_FAST        'col'
181	JUMP_FORWARD      '184'
184_0	COME_FROM         '181'

184	LOAD_CONST        1
187	STORE_FAST        'ok'

190	LOAD_CONST        None
193	DUP_TOP           None
194	STORE_FAST        'first'
197	STORE_FAST        'last'

200	LOAD_FAST         'text'
203	LOAD_ATTR         'undo_block_start'
206	CALL_FUNCTION_0   None
209	POP_TOP           None

210	SETUP_LOOP        '523'

213	LOAD_FAST         'self'
216	LOAD_ATTR         'engine'
219	LOAD_ATTR         'search_forward'
222	LOAD_FAST         'text'
225	LOAD_FAST         'prog'
228	LOAD_FAST         'line'
231	LOAD_FAST         'col'
234	LOAD_CONST        0
237	LOAD_FAST         'ok'
240	CALL_FUNCTION_6   None
243	STORE_FAST        'res'

246	LOAD_FAST         'res'
249	POP_JUMP_IF_TRUE  '256'

252	BREAK_LOOP        None
253	JUMP_FORWARD      '256'
256_0	COME_FROM         '253'

256	LOAD_FAST         'res'
259	UNPACK_SEQUENCE_2 None
262	STORE_FAST        'line'
265	STORE_FAST        'm'

268	LOAD_FAST         'text'
271	LOAD_ATTR         'get'
274	LOAD_CONST        '%d.0'
277	LOAD_FAST         'line'
280	BINARY_MODULO     None
281	LOAD_CONST        '%d.0'
284	LOAD_FAST         'line'
287	LOAD_CONST        1
290	BINARY_ADD        None
291	BINARY_MODULO     None
292	CALL_FUNCTION_2   None
295	STORE_FAST        'chars'

298	LOAD_FAST         'm'
301	LOAD_ATTR         'group'
304	CALL_FUNCTION_0   None
307	STORE_FAST        'orig'

310	LOAD_FAST         'self'
313	LOAD_ATTR         '_replace_expand'
316	LOAD_FAST         'm'
319	LOAD_FAST         'repl'
322	CALL_FUNCTION_2   None
325	STORE_FAST        'new'

328	LOAD_FAST         'new'
331	LOAD_CONST        None
334	COMPARE_OP        'is'
337	POP_JUMP_IF_FALSE '344'

340	BREAK_LOOP        None
341	JUMP_FORWARD      '344'
344_0	COME_FROM         '341'

344	LOAD_FAST         'm'
347	LOAD_ATTR         'span'
350	CALL_FUNCTION_0   None
353	UNPACK_SEQUENCE_2 None
356	STORE_FAST        'i'
359	STORE_FAST        'j'

362	LOAD_CONST        '%d.%d'
365	LOAD_FAST         'line'
368	LOAD_FAST         'i'
371	BUILD_TUPLE_2     None
374	BINARY_MODULO     None
375	STORE_FAST        'first'

378	LOAD_CONST        '%d.%d'
381	LOAD_FAST         'line'
384	LOAD_FAST         'j'
387	BUILD_TUPLE_2     None
390	BINARY_MODULO     None
391	STORE_FAST        'last'

394	LOAD_FAST         'new'
397	LOAD_FAST         'orig'
400	COMPARE_OP        '=='
403	POP_JUMP_IF_FALSE '425'

406	LOAD_FAST         'text'
409	LOAD_ATTR         'mark_set'
412	LOAD_CONST        'insert'
415	LOAD_FAST         'last'
418	CALL_FUNCTION_2   None
421	POP_TOP           None
422	JUMP_FORWARD      '497'

425	LOAD_FAST         'text'
428	LOAD_ATTR         'mark_set'
431	LOAD_CONST        'insert'
434	LOAD_FAST         'first'
437	CALL_FUNCTION_2   None
440	POP_TOP           None

441	LOAD_FAST         'first'
444	LOAD_FAST         'last'
447	COMPARE_OP        '!='
450	POP_JUMP_IF_FALSE '472'

453	LOAD_FAST         'text'
456	LOAD_ATTR         'delete'
459	LOAD_FAST         'first'
462	LOAD_FAST         'last'
465	CALL_FUNCTION_2   None
468	POP_TOP           None
469	JUMP_FORWARD      '472'
472_0	COME_FROM         '469'

472	LOAD_FAST         'new'
475	POP_JUMP_IF_FALSE '497'

478	LOAD_FAST         'text'
481	LOAD_ATTR         'insert'
484	LOAD_FAST         'first'
487	LOAD_FAST         'new'
490	CALL_FUNCTION_2   None
493	POP_TOP           None
494	JUMP_FORWARD      '497'
497_0	COME_FROM         '422'
497_1	COME_FROM         '494'

497	LOAD_FAST         'i'
500	LOAD_GLOBAL       'len'
503	LOAD_FAST         'new'
506	CALL_FUNCTION_1   None
509	BINARY_ADD        None
510	STORE_FAST        'col'

513	LOAD_CONST        0
516	STORE_FAST        'ok'
519	JUMP_BACK         '213'
522	POP_BLOCK         None
523_0	COME_FROM         '210'

523	LOAD_FAST         'text'
526	LOAD_ATTR         'undo_block_stop'
529	CALL_FUNCTION_0   None
532	POP_TOP           None

533	LOAD_FAST         'first'
536	POP_JUMP_IF_FALSE '564'
539	LOAD_FAST         'last'
542_0	COME_FROM         '536'
542	POP_JUMP_IF_FALSE '564'

545	LOAD_FAST         'self'
548	LOAD_ATTR         'show_hit'
551	LOAD_FAST         'first'
554	LOAD_FAST         'last'
557	CALL_FUNCTION_2   None
560	POP_TOP           None
561	JUMP_FORWARD      '564'
564_0	COME_FROM         '561'

564	LOAD_FAST         'self'
567	LOAD_ATTR         'close'
570	CALL_FUNCTION_0   None
573	POP_TOP           None
574	LOAD_CONST        None
577	RETURN_VALUE      None

Syntax error at or near `POP_BLOCK' token at offset 522

    def do_find(self, ok = 0):
        if not self.engine.getprog():
            return False
        else:
            text = self.text
            res = self.engine.search_text(text, None, ok)
            if not res:
                text.bell()
                return False
            line, m = res
            i, j = m.span()
            first = '%d.%d' % (line, i)
            last = '%d.%d' % (line, j)
            self.show_hit(first, last)
            self.ok = 1
            return True

    def do_replace(self):
        prog = self.engine.getprog()
        if not prog:
            return False
        else:
            text = self.text
            try:
                first = pos = text.index('sel.first')
                last = text.index('sel.last')
            except TclError:
                pos = None

            if not pos:
                first = last = pos = text.index('insert')
            line, col = SearchEngine.get_line_col(pos)
            chars = text.get('%d.0' % line, '%d.0' % (line + 1))
            m = prog.match(chars, col)
            if not prog:
                return False
            new = self._replace_expand(m, self.replvar.get())
            if new is None:
                return False
            text.mark_set('insert', first)
            text.undo_block_start()
            if m.group():
                text.delete(first, last)
            if new:
                text.insert(first, new)
            text.undo_block_stop()
            self.show_hit(first, text.index('insert'))
            self.ok = 0
            return True

    def show_hit(self, first, last):
        text = self.text
        text.mark_set('insert', first)
        text.tag_remove('sel', '1.0', 'end')
        text.tag_add('sel', first, last)
        text.tag_remove('hit', '1.0', 'end')
        if first == last:
            text.tag_add('hit', first)
        else:
            text.tag_add('hit', first, last)
        text.see('insert')
        text.update_idletasks()

    def close(self, event = None):
        SearchDialogBase.close(self, event)
        self.text.tag_remove('hit', '1.0', 'end')


def _replace_dialog(parent):
    root = Tk()
    root.title('Test ReplaceDialog')
    width, height, x, y = list(map(int, re.split('[x+]', parent.geometry())))
    root.geometry('+%d+%d' % (x, y + 150))

    def undo_block_start():
        pass

    def undo_block_stop():
        pass

    text = Text(root)
    text.undo_block_start = undo_block_start
    text.undo_block_stop = undo_block_stop
    text.pack()
    text.insert('insert', 'This is a sample string.\n' * 10)

    def show_replace():
        text.tag_add(SEL, '1.0', END)
        replace(text)
        text.tag_remove(SEL, '1.0', END)

    button = Button(root, text='Replace', command=show_replace)
    button.pack()


if __name__ == '__main__':
    from idlelib.idle_test.htest import run
    run(_replace_dialog)