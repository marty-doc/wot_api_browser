# -*- coding: utf-8 -*-
from __future__ import print_function

"""Standalone GUI for batch decompilation of application-owned .pyc files.

All source bytecode is copied into TEMP before it is passed to the static
uncompyle2 adapter. The original .pyc files are never modified.
Python 2.7 compatible.
"""
import os
import shutil
import tempfile
import threading
import traceback
import Queue
import Tkinter as tk
import ttk
import tkFileDialog
import tkMessageBox

from pyc_decompiler_worker import run_worker


def _unicode(value):
    try:
        unicode_type = unicode
    except NameError:
        unicode_type = str
    if isinstance(value, unicode_type):
        return value
    try:
        return value.decode('utf-8', 'replace')
    except Exception:
        try:
            return unicode_type(value)
        except Exception:
            return unicode_type(repr(value))


def collect_pyc_files(root):
    """Return a stable, sorted list of .pyc files below root."""
    result = []
    for current, dirs, files in os.walk(root):
        dirs.sort()
        for name in sorted(files):
            if name.lower().endswith('.pyc'):
                result.append(os.path.join(current, name))
    return result


def _within(root, path):
    root = os.path.normcase(os.path.realpath(os.path.abspath(root)))
    path = os.path.normcase(os.path.realpath(os.path.abspath(path)))
    try:
        return os.path.commonpath([root, path]) == root
    except AttributeError:
        return path == root or path.startswith(root.rstrip(os.sep) + os.sep)


def _existing_python_is_valid(path):
    \"\"\"Return true only for a non-empty .py file that parses in this interpreter.\"\"\"
    try:
        with open(path, 'rb') as stream:
            source = stream.read()
        if not source.strip():
            return False
        compile(source, path, 'exec')
        return True
    except Exception:
        return False


def decompile_tree(res_root, temp_root, progress_callback=None,
                   log_callback=None, stop_event=None, worker=None):
    """Decompile copied bytecode and install successful outputs under res_root.

    Existing .py files are preserved and reported as skipped. This avoids
    overwriting real source files that may already accompany a .pyc.
    """
    worker = worker or run_worker
    res_root = os.path.abspath(res_root)
    temp_root = os.path.abspath(temp_root)
    if not os.path.isdir(res_root):
        raise IOError('Application res folder does not exist: ' + res_root)
    if _within(res_root, temp_root) or _within(temp_root, res_root):
        raise ValueError('Decompiler TEMP and res folders must be separate.')

    pyc_files = collect_pyc_files(res_root)
    stats = {'found': len(pyc_files), 'success': 0, 'errors': 0,
             'unsupported': 0, 'skipped_existing': 0, 'stopped': False}
    if log_callback:
        log_callback('Compiled files found: %d' % len(pyc_files))

    if not os.path.isdir(temp_root):
        os.makedirs(temp_root)

    for index, source in enumerate(pyc_files):
        if stop_event is not None and stop_event.is_set():
            stats['stopped'] = True
            break
        relative = os.path.relpath(source, res_root)
        output = os.path.splitext(source)[0] + '.py'
        existing_invalid = os.path.isfile(output) and not _existing_python_is_valid(output)
        if os.path.isfile(output) and not existing_invalid:
            stats['skipped_existing'] += 1
            if log_callback:
                log_callback('SKIP existing valid Python source: %s' % relative)
            if progress_callback:
                progress_callback(index + 1, len(pyc_files), relative, stats)
            continue
        if existing_invalid and log_callback:
            log_callback('RETRY: existing .py is empty or has a syntax error: %s' % relative)

        job_dir = tempfile.mkdtemp(prefix='pyc_decompile_', dir=temp_root)
        try:
            copied_source = os.path.join(job_dir, 'input.pyc')
            copied_output = os.path.join(job_dir, 'output.py')
            shutil.copy2(source, copied_source)
            result = worker({
                'input_path': copied_source,
                'output_path': copied_output,
                'temp_root': job_dir,
                'client_root': res_root
            })
            status = result.get('status')
            if status == 'success' and os.path.isfile(copied_output):
                output_dir = os.path.dirname(output)
                if not os.path.isdir(output_dir):
                    os.makedirs(output_dir)
                install_temp = output + '.decompile_tmp'
                try:
                    shutil.copy2(copied_output, install_temp)
                    backup_path = None
                    if os.path.exists(output):
                        backup_root = os.path.join(temp_root, 'existing_py_backups')
                        backup_path = os.path.join(backup_root, relative + '.invalid')
                        backup_parent = os.path.dirname(backup_path)
                        if not os.path.isdir(backup_parent):
                            os.makedirs(backup_parent)
                        shutil.copy2(output, backup_path)
                        os.remove(output)
                    try:
                        os.rename(install_temp, output)
                    except Exception:
                        if backup_path and os.path.isfile(backup_path) and not os.path.exists(output):
                            shutil.copy2(backup_path, output)
                        raise
                finally:
                    if os.path.exists(install_temp):
                        os.remove(install_temp)
                stats['success'] += 1
                if log_callback:
                    log_callback('OK: %s -> %s' % (relative, os.path.relpath(output, res_root)))
            elif status == 'unsupported':
                stats['unsupported'] += 1
                if log_callback:
                    log_callback('UNSUPPORTED: %s -> %s' % (
                        relative, result.get('message', 'Unsupported bytecode')))
            else:
                stats['errors'] += 1
                if log_callback:
                    log_callback('ERROR: %s -> %s' % (
                        relative, result.get('message', 'Decompilation failed')))
        except Exception as exc:
            stats['errors'] += 1
            if log_callback:
                log_callback('ERROR: %s -> %s' % (relative, exc))
        finally:
            shutil.rmtree(job_dir, ignore_errors=True)

        if progress_callback:
            progress_callback(index + 1, len(pyc_files), relative, stats)

    if log_callback:
        log_callback(
            'Decompile finished: %d OK, %d unsupported, %d errors, '
            '%d existing .py skipped%s' % (
                stats['success'], stats['unsupported'], stats['errors'],
                stats['skipped_existing'],
                ', stopped' if stats['stopped'] else ''))
    return stats


class DecompileToolWindow(object):
    """Tkinter Toplevel window; all worker-to-GUI updates use a queue."""

    def __init__(self, parent, res_root, temp_root):
        self.parent = parent
        self.res_root = res_root
        self.temp_root = os.path.join(temp_root, 'decompile_tool')
        self.window = tk.Toplevel(parent)
        self.window.title('Tools - Python Bytecode Decompiler')
        self.window.geometry('900x650')
        self.window.minsize(700, 450)
        self.queue = Queue.Queue()
        self.thread = None
        self.stop_event = threading.Event()
        self.log_lines = []
        self.status_var = tk.StringVar(value='Ready')
        self.progress_var = tk.StringVar(value='0 / 0')
        self._build_ui()
        self.window.after(100, self._process_queue)
        self.window.protocol('WM_DELETE_WINDOW', self._on_close)

    def _build_ui(self):
        top = ttk.Frame(self.window, padding=8)
        top.pack(fill=tk.X)
        self.decompile_button = ttk.Button(
            top, text='Decompile .pyc', command=self.start_decompile)
        self.decompile_button.pack(side=tk.LEFT, padx=(0, 4))
        self.delete_pyc_button = ttk.Button(
            top, text='Delete .pyc', command=self.delete_pyc_in_res)
        self.delete_pyc_button.pack(side=tk.LEFT, padx=4)
        self.delete_py_button = ttk.Button(
            top, text='Delete .py', command=self.delete_py_in_res)
        self.delete_py_button.pack(side=tk.LEFT, padx=4)

        external = ttk.LabelFrame(self.window, text='Selected files / folders', padding=6)
        external.pack(fill=tk.X, padx=8, pady=(0, 6))
        actions = [
            ('Compile dir', self.compile_directory),
            ('Compile File', self.compile_file),
            ('Decompile dir', self.decompile_directory),
            ('Decompile File', self.decompile_file)
        ]
        for label, command in actions:
            ttk.Button(external, text=label, command=command).pack(
                side=tk.LEFT, padx=4, pady=2)

        controls = ttk.Frame(top)
        controls.pack(side=tk.RIGHT)
        self.stop_button = ttk.Button(
            controls, text='Stop', command=self.stop_decompile, state=tk.DISABLED)
        self.stop_button.pack(side=tk.LEFT, padx=4)
        self.save_button = ttk.Button(
            controls, text='Save Log', command=self.save_log)
        self.save_button.pack(side=tk.LEFT, padx=4)
        ttk.Label(self.window, text='Application res: ' + self.res_root).pack(
            anchor=tk.W, padx=10, pady=(0, 4))
        frame = ttk.Frame(self.window, padding=(8, 2, 8, 6))
        frame.pack(fill=tk.BOTH, expand=True)
        self.log = tk.Text(frame, wrap=tk.NONE, font=('Courier New', 9),
                           state=tk.DISABLED)
        yscroll = ttk.Scrollbar(frame, orient=tk.VERTICAL, command=self.log.yview)
        xscroll = ttk.Scrollbar(frame, orient=tk.HORIZONTAL, command=self.log.xview)
        self.log.configure(yscrollcommand=yscroll.set, xscrollcommand=xscroll.set)
        self.log.grid(row=0, column=0, sticky='nsew')
        yscroll.grid(row=0, column=1, sticky='ns')
        xscroll.grid(row=1, column=0, sticky='ew')
        frame.rowconfigure(0, weight=1)
        frame.columnconfigure(0, weight=1)
        bottom = ttk.Frame(self.window, padding=8)
        bottom.pack(fill=tk.X)
        ttk.Label(bottom, textvariable=self.status_var).pack(side=tk.LEFT, fill=tk.X, expand=True)
        ttk.Label(bottom, textvariable=self.progress_var).pack(side=tk.RIGHT, padx=8)
        self.progress = ttk.Progressbar(
            self.window, orient=tk.HORIZONTAL, mode='determinate', maximum=100)
        self.progress.pack(fill=tk.X, padx=8, pady=(0, 8))
        self._append_log('Ready. Original .pyc files will not be changed.')

    def _append_log(self, message):
        line = _unicode(message)
        self.log_lines.append(line)
        self.log.config(state=tk.NORMAL)
        self.log.insert(tk.END, line + '\n')
        self.log.see(tk.END)
        self.log.config(state=tk.DISABLED)

    def _queue_log(self, message):
        self.queue.put(('log', message))

    def start_decompile(self):
        if self.thread is not None and self.thread.is_alive():
            return
        if not os.path.isdir(self.res_root):
            tkMessageBox.showerror(
                'Missing res folder',
                'Application res folder was not found:\n' + self.res_root,
                parent=self.window)
            return
        self.stop_event.clear()
        self.log_lines = []
        self.log.config(state=tk.NORMAL)
        self.log.delete('1.0', tk.END)
        self.log.config(state=tk.DISABLED)
        self.progress['value'] = 0
        self.status_var.set('Preparing .pyc inventory...')
        self.progress_var.set('0 / 0')
        self.decompile_button.config(state=tk.DISABLED)
        self.stop_button.config(state=tk.NORMAL)
        self._append_log('Decompiling application resources: %s' % self.res_root)
        self.thread = threading.Thread(target=self._worker)
        self.thread.daemon = True
        self.thread.start()

    def _worker(self):
        try:
            def progress(done, total, current, stats):
                self.queue.put(('progress', done, total, current, dict(stats)))
            stats = decompile_tree(
                self.res_root, self.temp_root,
                progress_callback=progress,
                log_callback=self._queue_log,
                stop_event=self.stop_event)
            self.queue.put(('finished', stats, ''))
        except Exception:
            self.queue.put(('finished', {}, traceback.format_exc()))

    def _begin_external_operation(self, title, target, operation):
        if self.thread is not None and self.thread.is_alive():
            tkMessageBox.showwarning(
                'Operation running', 'Wait for the current operation to finish.',
                parent=self.window)
            return
        self.stop_event.clear()
        self.log_lines = []
        self.log.config(state=tk.NORMAL)
        self.log.delete('1.0', tk.END)
        self.log.config(state=tk.DISABLED)
        self.progress['value'] = 0
        self.progress_var.set('0 / 0')
        self.status_var.set(title + ': preparing...')
        self._append_log('%s: %s' % (title, target))
        self.decompile_button.config(state=tk.DISABLED)
        self.delete_pyc_button.config(state=tk.DISABLED)
        self.delete_py_button.config(state=tk.DISABLED)
        self.thread = threading.Thread(target=self._external_worker,
                                       args=(title, target, operation))
        self.thread.daemon = True
        self.thread.start()

    def _external_worker(self, title, target, operation):
        stats = {'success': 0, 'errors': 0, 'skipped': 0, 'found': 0}
        try:
            if not os.path.isdir(self.temp_root):
                os.makedirs(self.temp_root)
            if operation == 'compile_file' or operation == 'compile_dir':
                files = [target] if operation == 'compile_file' else collect_files(target, '.py')
                stats['found'] = len(files)
                import py_compile
                for index, path in enumerate(files):
                    if self.stop_event.is_set():
                        break
                    try:
                        py_compile.compile(path, doraise=True)
                        stats['success'] += 1
                        self.queue.put(('log', 'COMPILED: %s' % path))
                    except Exception:
                        stats['errors'] += 1
                        self.queue.put(('log', 'COMPILE ERROR: %s\\n%s' % (
                            path, traceback.format_exc())))
                    self.queue.put(('progress', index + 1, len(files), path, dict(stats)))
            elif operation == 'delete_pyc' or operation == 'delete_py':
                extension = '.pyc' if operation == 'delete_pyc' else '.py'
                files = collect_files(self.res_root, extension)
                stats['found'] = len(files)
                for index, path in enumerate(files):
                    if self.stop_event.is_set():
                        break
                    try:
                        if not _within(self.res_root, path):
                            raise ValueError('Refusing to delete outside application res: ' + path)
                        os.remove(path)
                        stats['success'] += 1
                        self.queue.put(('log', 'DELETED: %s' % os.path.relpath(path, self.res_root)))
                    except Exception:
                        stats['errors'] += 1
                        self.queue.put(('log', 'DELETE ERROR: %s\\n%s' % (
                            path, traceback.format_exc())))
                    self.queue.put(('progress', index + 1, len(files), path, dict(stats)))
            elif operation == 'decompile_file' or operation == 'decompile_dir':
                files = [target] if operation == 'decompile_file' else collect_files(target, '.pyc')
                stats['found'] = len(files)
                for index, path in enumerate(files):
                    if self.stop_event.is_set():
                        break
                    job_dir = tempfile.mkdtemp(prefix='external_pyc_', dir=self.temp_root)
                    try:
                        copied = os.path.join(job_dir, os.path.basename(path))
                        output = os.path.join(job_dir, os.path.splitext(os.path.basename(path))[0] + '.py')
                        shutil.copy2(path, copied)
                        result = run_worker({
                            'input_path': copied, 'output_path': output,
                            'temp_root': job_dir, 'client_root': path
                        })
                        if result.get('status') == 'success' and os.path.isfile(output):
                            final_path = os.path.splitext(path)[0] + '.py'
                            if os.path.exists(final_path):
                                self.queue.put(('log', 'SKIP existing .py: %s' % final_path))
                                stats['skipped'] += 1
                            else:
                                shutil.copy2(output, final_path)
                                stats['success'] += 1
                                self.queue.put(('log', 'DECOMPILED: %s -> %s' % (
                                    path, final_path)))
                        else:
                            stats['errors'] += 1
                            self.queue.put(('log', 'DECOMPILE %s: %s' % (
                                result.get('status', 'error'),
                                result.get('message', 'No output'))))
                            details = result.get('details', {})
                            if details.get('traceback'):
                                self.queue.put(('log', details.get('traceback')))
                    finally:
                        shutil.rmtree(job_dir, ignore_errors=True)
                    self.queue.put(('progress', index + 1, len(files), path, dict(stats)))
            self.queue.put(('log', '%s finished: %d OK, %d errors, %d skipped.' % (
                title, stats['success'], stats['errors'], stats['skipped'])))
            self.queue.put(('finished', stats, ''))
        except Exception:
            self.queue.put(('finished', stats, traceback.format_exc()))

    def compile_directory(self):
        path = tkFileDialog.askdirectory(parent=self.window, title='Select folder with .py files')
        if path:
            self._begin_external_operation('Compile dir', path, 'compile_dir')

    def compile_file(self):
        path = tkFileDialog.askopenfilename(
            parent=self.window, title='Select Python source file',
            filetypes=[('Python source', '*.py'), ('All files', '*.*')])
        if path:
            self._begin_external_operation('Compile File', path, 'compile_file')

    def decompile_directory(self):
        path = tkFileDialog.askdirectory(parent=self.window, title='Select folder with .pyc files')
        if path:
            self._begin_external_operation('Decompile dir', path, 'decompile_dir')

    def decompile_file(self):
        path = tkFileDialog.askopenfilename(
            parent=self.window, title='Select Python bytecode file',
            filetypes=[('Python bytecode', '*.pyc'), ('All files', '*.*')])
        if path:
            self._begin_external_operation('Decompile File', path, 'decompile_file')

    def _delete_res_files(self, extension):
        if self.thread is not None and self.thread.is_alive():
            tkMessageBox.showwarning('Operation running', 'Wait for the current operation to finish.',
                                     parent=self.window)
            return
        if not os.path.isdir(self.res_root):
            tkMessageBox.showerror('Missing res folder', self.res_root, parent=self.window)
            return
        files = collect_files(self.res_root, extension)
        if not files:
            tkMessageBox.showinfo('Nothing to delete', 'No %s files found in application res.' % extension,
                                  parent=self.window)
            return
        if not tkMessageBox.askyesno(
                'Confirm deletion',
                'Delete %d %s files permanently from application folder:\\n%s\\n\\n'
                'This operation is restricted to this application res folder.' % (
                    len(files), extension, self.res_root),
                parent=self.window):
            return
        self._begin_external_operation(
            'Delete ' + extension, self.res_root, 'delete_' + extension[1:])

    def delete_pyc_in_res(self):
        self._delete_res_files('.pyc')

    def delete_py_in_res(self):
        self._delete_res_files('.py')

    def stop_decompile(self):
        if self.thread is not None and self.thread.is_alive():
            self.stop_event.set()
            self.status_var.set('Stopping after current file...')
            self._append_log('Stop requested; current file will finish first.')

    def _process_queue(self):
        try:
            while True:
                item = self.queue.get_nowait()
                if item[0] == 'log':
                    self._append_log(item[1])
                elif item[0] == 'progress':
                    _kind, done, total, current, stats = item
                    percent = int((done * 100.0) / total) if total else 0
                    self.progress['value'] = percent
                    self.progress_var.set('%d / %d' % (done, total))
                    self.status_var.set('Processing: %s' % current)
                elif item[0] == 'finished':
                    _kind, stats, error = item
                    self.decompile_button.config(state=tk.NORMAL)
                    self.delete_pyc_button.config(state=tk.NORMAL)
                    self.delete_py_button.config(state=tk.NORMAL)
                    self.stop_button.config(state=tk.DISABLED)
                    if error:
                        self.status_var.set('Failed')
                        self._append_log(error)
                    else:
                        self.status_var.set(
                            'Finished: %d OK, %d unsupported, %d errors' % (
                                stats.get('success', 0), stats.get('unsupported', 0),
                                stats.get('errors', 0)))
                        if stats.get('found', 0) == 0:
                            self.progress['value'] = 100
                    self.thread = None
        except Queue.Empty:
            pass
        finally:
            if self.window.winfo_exists():
                self.window.after(100, self._process_queue)

    def save_log(self):
        filename = tkFileDialog.asksaveasfilename(
            parent=self.window, title='Save decompilation log',
            defaultextension='.txt',
            filetypes=[('Text files', '*.txt'), ('All files', '*.*')])
        if not filename:
            return
        try:
            with open(filename, 'wb') as stream:
                stream.write(('\n'.join(self.log_lines) + '\n').encode('utf-8', 'replace'))
            self._append_log('Log saved: %s' % filename)
        except Exception as exc:
            tkMessageBox.showerror('Save log error', str(exc), parent=self.window)

    def _on_close(self):
        if self.thread is not None and self.thread.is_alive():
            if not tkMessageBox.askyesno(
                    'Decompilation is running',
                    'The current file will finish, then the window will close. Continue?',
                    parent=self.window):
                return
            self.stop_event.set()
            self.window.withdraw()
            self._wait_for_worker()
            return
        self.window.destroy()

    def _wait_for_worker(self):
        if self.thread is not None and self.thread.is_alive():
            self.window.after(150, self._wait_for_worker)
        else:
            self.window.destroy()
