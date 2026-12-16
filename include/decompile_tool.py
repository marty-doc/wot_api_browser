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
import sys
import imp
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


def collect_files(root, extension=None):
    """Return sorted files below root, optionally filtered by extension."""
    result = []
    root = os.path.abspath(root)
    for current, dirs, files in os.walk(root, followlinks=False):
        dirs[:] = sorted([name for name in dirs
                          if not os.path.islink(os.path.join(current, name))])
        for name in sorted(files):
            path = os.path.join(current, name)
            if (extension is None or name.lower().endswith(extension.lower())) and _within(root, path):
                result.append(path)
    return result


def collect_pyc_files(root):
    """Return a stable, sorted list of .pyc files below root."""
    return collect_files(root, '.pyc')


def _within(root, path):
    root = os.path.normcase(os.path.realpath(os.path.abspath(root)))
    path = os.path.normcase(os.path.realpath(os.path.abspath(path)))
    try:
        return os.path.commonpath([root, path]) == root
    except AttributeError:
        return path == root or path.startswith(root.rstrip(os.sep) + os.sep)


def _backup_and_install(source_path, destination_path, backup_root, relative_path):
    """Install output and preserve the previous file in application TEMP."""
    parent = os.path.dirname(destination_path)
    if not os.path.isdir(parent):
        os.makedirs(parent)
    staged = destination_path + '.decompile_tmp'
    backup = None
    try:
        shutil.copy2(source_path, staged)
        if os.path.exists(destination_path):
            backup = os.path.join(backup_root, relative_path + '.bak')
            backup_parent = os.path.dirname(backup)
            if not os.path.isdir(backup_parent):
                os.makedirs(backup_parent)
            if os.path.exists(backup):
                os.remove(backup)
            shutil.copy2(destination_path, backup)
            os.remove(destination_path)
        try:
            os.rename(staged, destination_path)
        except Exception:
            if backup and os.path.isfile(backup) and not os.path.exists(destination_path):
                shutil.copy2(backup, destination_path)
            raise
    finally:
        if os.path.exists(staged):
            os.remove(staged)
    return backup



def _format_error_log(operation, source_path, destination_path,
                      error_type, message, traceback_text, details=None):
    """Build one consistent, multiline diagnostic block (Python 2.7)."""
    lines = [
        '[ERROR]',
        'Operation: %s' % operation,
        'Source: %s' % (source_path or '<not available>'),
        'Destination: %s' % (destination_path or '<not available>'),
        'Error type: %s' % (error_type or 'Unknown'),
        'Error message: %s' % (message or 'No error message')
    ]
    if details:
        for key in ('status', 'code', 'actual_magic', 'expected_magic',
                    'interpreter_version', 'python_version', 'decompiler',
                    'decompiler_path', 'source_size', 'output_size',
                    'return_code', 'command', 'stdout', 'stderr',
                    'decompiler_failure_artifacts',
                    'decompiler_failure_output'):
            value = details.get(key)
            if value is not None and value != '':
                lines.append('%s: %s' % (key.replace('_', ' ').title(), value))
    lines.append('Traceback:')
    lines.append(traceback_text or '<traceback unavailable>')
    lines.append('[/ERROR]')
    return '\n'.join(lines)


def _format_unsupported_log(operation, source_path, destination_path,
                             result):
    details = result.get('details', {}) or {}
    lines = [
        '[UNSUPPORTED]',
        'Operation: %s' % operation,
        'Source: %s' % (source_path or '<not available>'),
        'Destination: %s' % (destination_path or '<not available>'),
        'Status: %s' % result.get('status', 'unsupported'),
        'Code: %s' % result.get('code', ''),
        'Reason: %s' % result.get('message', 'Unsupported input')
    ]
    for key in ('actual_magic', 'expected_magic', 'interpreter_version',
                'python_version', 'decompiler', 'decompiler_path',
                'source_size', 'return_code', 'command', 'stdout', 'stderr',
                'traceback'):
        value = details.get(key)
        if value is not None and value != '':
            lines.append('%s: %s' % (key.replace('_', ' ').title(), value))
    lines.append('[/UNSUPPORTED]')
    return '\n'.join(lines)


def _log_worker_result(log_callback, result):
    if not log_callback:
        return
    details = result.get('details', {}) or {}
    log_callback('  status=%s code=%s message=%s' % (
        result.get('status'), result.get('code', ''), result.get('message', '')))
    for key in ('actual_magic', 'expected_magic', 'interpreter_version',
                'python_version', 'decompiler', 'decompiler_path',
                'source_size', 'output_size', 'return_code', 'command'):
        if details.get(key) is not None:
            log_callback('  %s=%s' % (key, details.get(key)))
    for key in ('stdout', 'stderr', 'traceback'):
        if details.get(key):
            log_callback('  %s:\\n%s' % (key.upper(), details.get(key)))


def decompile_tree(res_root, temp_root, progress_callback=None,
                   log_callback=None, stop_event=None, worker=None,
                   overwrite_existing=True):
    """Decompile copied bytecode; optionally skip existing matching .py files."""
    worker = worker or run_worker
    res_root = os.path.abspath(res_root)
    temp_root = os.path.abspath(temp_root)
    if not os.path.isdir(res_root):
        raise IOError('Application res folder does not exist: ' + res_root)
    if _within(res_root, temp_root) or _within(temp_root, res_root):
        raise ValueError('Decompiler TEMP and res folders must be separate.')

    pyc_files = collect_pyc_files(res_root)
    output_root = os.path.join(temp_root, 'decompiled_res')
    if not os.path.isdir(output_root):
        os.makedirs(output_root)
    stats = {'found': len(pyc_files), 'success': 0, 'errors': 0,
             'unsupported': 0, 'skipped_existing': 0, 'replaced': 0,
             'stopped': False}
    if log_callback:
        log_callback('Compiled files found: %d' % len(pyc_files))
        log_callback('Python runtime: %s' % sys.version.replace('\n', ' '))
        log_callback('Interpreter magic: %s' % ''.join('%02x' % ord(x) for x in imp.get_magic()))
        log_callback('TEMP: %s' % temp_root)

    if not os.path.isdir(temp_root):
        os.makedirs(temp_root)

    for index, source in enumerate(pyc_files):
        if stop_event is not None and stop_event.is_set():
            stats['stopped'] = True
            break
        relative = os.path.relpath(source, res_root)
        relative = os.path.relpath(source, res_root)
        output = os.path.join(output_root, os.path.splitext(relative)[0] + '.py')
        if not overwrite_existing and os.path.isfile(output):
            stats['skipped_existing'] += 1
            if log_callback:
                log_callback('SKIPPED (matching .py exists): %s' % relative)
            if progress_callback:
                progress_callback(index + 1, len(pyc_files), relative, stats)
            continue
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
                backup_path = _backup_and_install(
                    copied_output, output,
                    os.path.join(temp_root, 'existing_py_backups'), relative)
                stats['success'] += 1
                if backup_path:
                    stats['replaced'] += 1
                if log_callback:
                    log_callback('OK: %s -> TEMP/decompiled_res/%s%s' % (
                        relative, os.path.relpath(output, output_root),
                        ' [REPLACED; backup=' + backup_path + ']' if backup_path else ''))
            elif status == 'unsupported':
                stats['unsupported'] += 1
                if log_callback:
                    log_callback(_format_unsupported_log('Decompile .pyc', source, output, result))
            else:
                stats['errors'] += 1
                if log_callback:
                    details = result.get('details', {}) or {}
                    log_callback(_format_error_log(
                        'Decompile .pyc', source, output,
                        details.get('exception_type', 'DecompilerError'),
                        result.get('message', 'Decompiler returned status: %s' % status),
                        details.get('traceback', ''), details))
        except Exception:
            stats['errors'] += 1
            if log_callback:
                log_callback(_format_error_log(
                    'Decompile .pyc', source, output,
                    sys.exc_info()[1].__class__.__name__, sys.exc_info()[1],
                    traceback.format_exc()))
        finally:
            shutil.rmtree(job_dir, ignore_errors=True)

        if progress_callback:
            progress_callback(index + 1, len(pyc_files), relative, stats)

    if log_callback:
        log_callback(
            'Decompile finished: %d OK, %d replaced, %d skipped, %d unsupported, %d errors%s' % (
                stats['success'], stats['replaced'], stats['skipped_existing'],
                stats['unsupported'], stats['errors'],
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
        res_actions = ttk.LabelFrame(
            self.window, text='Read-only source res — decompile results go to TEMP', padding=6)
        res_actions.pack(fill=tk.X, padx=8, pady=(8, 6))
        self.res_action_buttons = []
        res_action_items = [
            ('Decompile all .pyc to TEMP', self.decompile_all_res),
            ('Decompile missing .py to TEMP', self.decompile_missing_res)]
        for column in range(len(res_action_items)):
            res_actions.columnconfigure(column, weight=1)
        for column, (label, command) in enumerate(res_action_items):
            button = ttk.Button(res_actions, text=label, command=command)
            button.grid(row=0, column=column, sticky='ew',
                        padx=4, pady=3)
            self.res_action_buttons.append(button)

        external = ttk.LabelFrame(
            self.window, text='Selected files / folders', padding=6)
        external.pack(fill=tk.X, padx=8, pady=(0, 6))
        self.selected_action_buttons = []
        actions = [
            ('Compile dir', self.compile_directory),
            ('Compile file', self.compile_file),
            ('Decompile dir', self.decompile_directory),
            ('Decompile file', self.decompile_file)]
        for column in range(len(actions)):
            external.columnconfigure(column, weight=1)
        for column, (label, command) in enumerate(actions):
            button = ttk.Button(external, text=label, command=command)
            button.grid(row=0, column=column, sticky='ew',
                        padx=4, pady=3)
            self.selected_action_buttons.append(button)

        self.action_buttons = self.res_action_buttons + self.selected_action_buttons
        controls = ttk.Frame(self.window, padding=(8, 0, 8, 6))
        controls.pack(fill=tk.X)
        self.stop_button = ttk.Button(
            controls, text='Stop', command=self.stop_decompile, state=tk.DISABLED)
        self.stop_button.pack(side=tk.LEFT, padx=(0, 4))
        self.save_button = ttk.Button(
            controls, text='Save log', command=self.save_log)
        self.save_button.pack(side=tk.LEFT, padx=4)
        ttk.Label(self.window, text='Read-only source res: ' + self.res_root).pack(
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
        self._append_log('Ready. Source res is read-only; all generated .py files are written under TEMP/decompiled_res.')

    def _append_log(self, message):
        line = _unicode(message)
        self.log_lines.append(line)
        self.log.config(state=tk.NORMAL)
        self.log.insert(tk.END, line + '\n')
        self.log.see(tk.END)
        self.log.config(state=tk.DISABLED)

    def _queue_log(self, message):
        self.queue.put(('log', message))

    def start_decompile(self, overwrite_existing=True):
        if self.thread is not None and self.thread.is_alive():
            return
        if not os.path.isdir(self.res_root):
            tkMessageBox.showerror(
                'Missing res folder',
                'Application res folder was not found:\n' + self.res_root,
                parent=self.window)
            return
        self.stop_event.clear()
        self.current_operation = 'decompile_tree'
        self.log_lines = []
        self.log.config(state=tk.NORMAL)
        self.log.delete('1.0', tk.END)
        self.log.config(state=tk.DISABLED)
        self.progress['value'] = 0
        self.status_var.set('Preparing .pyc inventory...')
        self.progress_var.set('0 / 0')
        self.stop_button.config(state=tk.NORMAL)
        for button in self.action_buttons:
            button.config(state=tk.DISABLED)
        self.save_button.config(state=tk.DISABLED)
        self._append_log('Reading source bytecode: %s' % self.res_root)
        self._append_log('Output folder: %s' % os.path.join(self.temp_root, 'decompiled_res'))
        self._append_log('Existing TEMP outputs: %s' % (
            'will be replaced with TEMP backups' if overwrite_existing else 'will be preserved and skipped'))
        self.thread = threading.Thread(target=self._worker, args=(overwrite_existing,))
        self.thread.daemon = True
        self.thread.start()

    def _worker(self, overwrite_existing=True):
        try:
            def progress(done, total, current, stats):
                self.queue.put(('progress', done, total, current, dict(stats)))
            stats = decompile_tree(
                self.res_root, self.temp_root,
                progress_callback=progress,
                log_callback=self._queue_log,
                stop_event=self.stop_event,
                overwrite_existing=overwrite_existing)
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
        self.current_operation = operation
        self.status_var.set(title + ': preparing...')
        self._append_log('%s: %s' % (title, target))
        self._append_log('Python runtime: %s' % sys.version.replace('\n', ' '))
        self._append_log('TEMP: %s' % self.temp_root)
        for button in getattr(self, 'action_buttons', []):
            button.config(state=tk.DISABLED)
        self.stop_button.config(state=tk.NORMAL)
        self.save_button.config(state=tk.DISABLED)
        self.thread = threading.Thread(target=self._external_worker,
                                       args=(title, target, operation))
        self.thread.daemon = True
        self.thread.start()

    def _external_worker(self, title, target, operation):
        stats = {'success': 0, 'errors': 0, 'skipped': 0, 'replaced': 0, 'found': 0}
        try:
            if not os.path.isdir(self.temp_root):
                os.makedirs(self.temp_root)
            if operation in ('delete_pyc', 'delete_py', 'keep_only_python'):
                raise ValueError('Destructive operations on source res are disabled; source res is read-only.')
            if operation == 'compile_file' or operation == 'compile_dir':
                if _within(self.res_root, target):
                    raise ValueError('Compilation inside source res is disabled; source res is read-only.')
                files = [target] if operation == 'compile_file' else collect_files(target, '.py')
                stats['found'] = len(files)
                import py_compile
                for index, path in enumerate(files):
                    if self.stop_event.is_set():
                        break
                    try:
                        pyc_path = path + 'c'
                        replacing_pyc = os.path.isfile(pyc_path)
                        py_compile.compile(path, doraise=True)
                        stats['success'] += 1
                        self.queue.put(('log', '%s: %s -> %s' % (
                            'COMPILED / REPLACED .pyc' if replacing_pyc else 'COMPILED',
                            path, pyc_path)))
                    except Exception:
                        stats['errors'] += 1
                        self.queue.put(('log', _format_error_log(
                            'Compile File' if operation == 'compile_file' else 'Compile dir',
                            path, path + 'c', sys.exc_info()[1].__class__.__name__,
                            sys.exc_info()[1], traceback.format_exc())))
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
                        self.queue.put(('log', _format_error_log(
                            'Delete .pyc' if extension == '.pyc' else 'Delete .py',
                            path, '<deleted source>', sys.exc_info()[1].__class__.__name__,
                            sys.exc_info()[1], traceback.format_exc())))
                    self.queue.put(('progress', index + 1, len(files), path, dict(stats)))
            elif operation in ('decompile_file', 'decompile_dir',
                               'decompile_all', 'decompile_missing'):
                files = [target] if operation == 'decompile_file' else collect_files(target, '.pyc')
                stats['found'] = len(files)
                if operation in ('decompile_all', 'decompile_missing'):
                    operation_root = self.res_root
                    output_root = os.path.join(self.temp_root, 'decompiled_res')
                elif operation == 'decompile_dir':
                    operation_root = target
                    output_root = os.path.join(self.temp_root, 'external_decompiled')
                else:
                    operation_root = os.path.dirname(target)
                    output_root = os.path.join(self.temp_root, 'external_decompiled')
                for index, path in enumerate(files):
                    if self.stop_event.is_set():
                        break
                    if not _within(operation_root, path):
                        stats['errors'] += 1
                        self.queue.put(('log', 'REFUSED outside operation folder: %s' % path))
                        self.queue.put(('progress', index + 1, len(files), path, dict(stats)))
                        continue
                    relative = os.path.relpath(path, operation_root)
                    final_path = os.path.join(
                        output_root, os.path.splitext(relative)[0] + '.py')
                    if operation == 'decompile_missing' and os.path.isfile(final_path):
                        stats['skipped'] += 1
                        self.queue.put(('log', 'SKIPPED (TEMP output already exists): %s' % relative))
                        self.queue.put(('progress', index + 1, len(files), path, dict(stats)))
                        continue
                    final_parent = os.path.dirname(final_path)
                    if not os.path.isdir(final_parent):
                        os.makedirs(final_parent)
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
                            backup_base = output_root
                            backup_relative = os.path.relpath(final_path, backup_base)
                            backup_path = _backup_and_install(
                                output, final_path,
                                os.path.join(self.temp_root, 'external_backups'),
                                backup_relative)
                            stats['success'] += 1
                            if backup_path:
                                stats['replaced'] += 1
                            self.queue.put(('log', 'DECOMPILED: %s -> %s%s' % (
                                path, final_path,
                                ' [REPLACED; backup=' + backup_path + ']' if backup_path else '')))
                        else:
                            stats['errors'] += 1
                            if result.get('status') == 'unsupported':
                                self.queue.put(('log', _format_unsupported_log(
                                    title, path, os.path.splitext(path)[0] + '.py', result)))
                            else:
                                details = result.get('details', {}) or {}
                                self.queue.put(('log', _format_error_log(
                                    title, path, os.path.splitext(path)[0] + '.py',
                                    details.get('exception_type', 'DecompilerError'),
                                    result.get('message', 'Decompiler produced no output'),
                                    details.get('traceback', ''), details)))
                    except Exception:
                        stats['errors'] += 1
                        self.queue.put(('log', _format_error_log(
                            title, path, os.path.splitext(path)[0] + '.py',
                            sys.exc_info()[1].__class__.__name__, sys.exc_info()[1],
                            traceback.format_exc())))
                    finally:
                        shutil.rmtree(job_dir, ignore_errors=True)
                    self.queue.put(('progress', index + 1, len(files), path, dict(stats)))
            elif operation == 'keep_only_python':
                all_files = collect_files(self.res_root)
                candidates = [path for path in all_files
                              if not path.lower().endswith(('.py', '.pyc'))]
                stats['found'] = len(candidates)
                stats['kept'] = len(all_files) - len(candidates)
                for index, path in enumerate(candidates):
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
                        self.queue.put(('log', _format_error_log(
                            'Keep only .pyc .py', path, '<deleted file>',
                            sys.exc_info()[1].__class__.__name__, sys.exc_info()[1],
                            traceback.format_exc())))
                    self.queue.put(('progress', index + 1, len(candidates), path, dict(stats)))
            if operation == 'keep_only_python':
                self.queue.put(('log', '%s finished: %d .py/.pyc files kept, %d files deleted, %d errors.' % (
                    title, stats.get('kept', 0), stats['success'], stats['errors'])))
            else:
                self.queue.put(('log', '%s finished: %d OK, %d skipped, %d replaced, %d errors.' % (
                    title, stats['success'], stats.get('skipped', 0),
                    stats.get('replaced', 0), stats['errors'])))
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

    def decompile_all_res(self):
        if not os.path.isdir(self.res_root):
            tkMessageBox.showerror('Missing res folder', self.res_root, parent=self.window)
            return
        count = len(collect_pyc_files(self.res_root))
        if not count:
            tkMessageBox.showinfo('Nothing to decompile', 'No .pyc files found.', parent=self.window)
            return
        if not tkMessageBox.askyesno(
                'Confirm decompilation',
                'Decompile all %d .pyc files under:\\n%s\\n\\n'
                'Source files will not be modified. Output is written under TEMP/decompiled_res.' %
                (count, self.res_root), parent=self.window):
            return
        self._begin_external_operation(
            'Decompile all .pyc', self.res_root, 'decompile_all')

    def decompile_missing_res(self):
        if not os.path.isdir(self.res_root):
            tkMessageBox.showerror('Missing res folder', self.res_root, parent=self.window)
            return
        pyc_files = collect_pyc_files(self.res_root)
        output_root = os.path.join(self.temp_root, 'decompiled_res')
        pending = [path for path in pyc_files
                   if not os.path.isfile(os.path.join(
                       output_root, os.path.splitext(os.path.relpath(path, self.res_root))[0] + '.py'))]
        if not pending:
            tkMessageBox.showinfo(
                'Nothing to decompile',
                'No .pyc files without a matching .py file were found.',
                parent=self.window)
            return
        if not tkMessageBox.askyesno(
                'Confirm decompilation',
                'Decompile %d .pyc files that do not yet have an output in TEMP/decompiled_res?\\n\\n%s' %
                (len(pending), self.res_root), parent=self.window):
            return
        self._begin_external_operation(
            'Decompile .pyc (missing TEMP output only)', self.res_root, 'decompile_missing')

    def keep_only_python_files(self):
        if self.thread is not None and self.thread.is_alive():
            tkMessageBox.showwarning(
                'Operation running', 'Wait for the current operation to finish.',
                parent=self.window)
            return
        if not os.path.isdir(self.res_root):
            tkMessageBox.showerror('Missing res folder', self.res_root, parent=self.window)
            return
        all_files = collect_files(self.res_root)
        candidates = [path for path in all_files
                      if not path.lower().endswith(('.py', '.pyc'))]
        if not candidates:
            tkMessageBox.showinfo(
                'Nothing to delete',
                'Only .py and .pyc files (or no files) were found. Directories will be kept.',
                parent=self.window)
            return
        if not tkMessageBox.askyesno(
                'Confirm cleanup',
                'Delete %d files that are not .py or .pyc from:\\n%s\\n\\n'
                'All directories, including empty directories, will be kept.' %
                (len(candidates), self.res_root), parent=self.window):
            return
        self._begin_external_operation(
            'Keep only .pyc .py', self.res_root, 'keep_only_python')

    def delete_pyc_in_res(self):
        """Delete all .pyc files under the application res folder."""
        self._delete_res_files('.pyc')

    def delete_py_in_res(self):
        """Delete all .py files under the application res folder."""
        self._delete_res_files('.py')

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
                    for button in getattr(self, 'action_buttons', []):
                        button.config(state=tk.NORMAL)
                    self.stop_button.config(state=tk.DISABLED)
                    self.save_button.config(state=tk.NORMAL)
                    if error:
                        self.status_var.set('Failed')
                        self._append_log(error)
                    else:
                        if self.current_operation == 'keep_only_python':
                            self.status_var.set(
                                'Finished: %d .py/.pyc kept, %d deleted, %d errors' % (
                                    stats.get('kept', 0), stats.get('success', 0),
                                    stats.get('errors', 0)))
                        else:
                            self.status_var.set(
                                'Finished: %d OK, %d skipped, %d unsupported, %d errors' % (
                                    stats.get('success', 0), stats.get('skipped', 0),
                                    stats.get('unsupported', 0), stats.get('errors', 0)))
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
