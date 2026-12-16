# -*- coding: utf-8 -*-
from __future__ import print_function
"""Static project-res Python research thread; Python 2.7 compatible."""
import os
import time
import threading
import traceback

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WOTDATA_DIR = os.path.join(BASE_DIR, 'wotdata')
TEMP_DIR = os.path.join(BASE_DIR, 'temp')

try:
    from .static_script_worker import scan_static_scripts
    STATIC_SCRIPT_IMPORT_ERROR = ''
except Exception:
    try:
        from static_script_worker import scan_static_scripts
        STATIC_SCRIPT_IMPORT_ERROR = ''
    except Exception:
        scan_static_scripts = None
        STATIC_SCRIPT_IMPORT_ERROR = traceback.format_exc()

def _text(value):
    if value is None:
        return u''
    try:
        text_type = unicode
    except NameError:
        text_type = str
    if isinstance(value, text_type):
        return value
    if isinstance(value, bytes):
        try:
            return value.decode('utf-8', 'replace')
        except Exception:
            return value.decode('latin-1', 'replace')
    try:
        return text_type(value)
    except Exception:
        return text_type(repr(value))

def to_unicode(value):
    if value is None:
        return u''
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
            return u''

class StaticScriptScanner(threading.Thread):
    """Ordered Python source phase: analyze project-local res/scripts after runtime/VFS discovery."""

    def __init__(self, res_root, stop_event, ui_queue, full_scan=False, research_progress=None, dispatcher=None):
        threading.Thread.__init__(self)
        self.daemon = True
        self.res_root = _text(res_root)
        self.stop_event = stop_event
        self.ui_queue = ui_queue
        self.full_scan = bool(full_scan)
        self.research_progress = research_progress
        self.dispatcher = dispatcher
        self.manifest = None
        self.error = ''

    def emit(self, message):
        self.ui_queue.put(('log', message))

    def run(self):
        started = time.time()
        if not self.res_root or not os.path.isdir(self.res_root):
            self.error = 'Project res directory is missing: ' + self.res_root
            self.emit(u'STATIC: failed — %s' % to_unicode(self.error))
            return
        if scan_static_scripts is None:
            self.error = STATIC_SCRIPT_IMPORT_ERROR or 'Static script worker is unavailable.'
            self.emit(u'STATIC: unavailable: %s' % to_unicode(self.error[-700:]))
            return
        mode = 'Full Scan'
        self.emit(u'STATIC: %s started; source=%s' % (mode, to_unicode(self.res_root)))
        def _static_node(status, relative, source_type, package_path,
                         index, total, details):
            if self.research_progress is None or not relative:
                return
            relative = _text(relative).replace('\\', '/')
            parts = [part for part in relative.split('/') if part and part != '.']
            parent_key = 'static.sources'
            accumulated = []
            for part in parts[:-1]:
                accumulated.append(part)
                folder_path = '/'.join(accumulated)
                folder_id = 'static.dir:' + folder_path
                self.research_progress.update(folder_id, part,
                    'static_directory', parent_key, 'DISCOVERED',
                    len(accumulated), {'path': folder_path})
                parent_key = folder_id
            _scope_path = relative.lower().lstrip('/')
            if _scope_path.startswith('res/'):
                _scope_path = _scope_path[4:]
            _dispatch_scope = ('static_scripts' if
                _scope_path.startswith('scripts/') else 'static_res')
            self.research_progress.update('static.source:' + relative,
                parts[-1] if parts else relative, 'static_source',
                parent_key, status, len(parts),
                dict({'path': relative, 'source_type': source_type,
                      'package_path': package_path, 'index': index,
                      'total': total, 'dispatch_scope': _dispatch_scope,
                      'dispatch_level': len([part for part in _scope_path.split('/') if part and part != '.'])}, **(details or {})))

        def _static_progress(done, total, current, analyzed, skipped, errors):
            _static_node('INSPECTED', current, 'unknown', '', done, total,
                {'analyzed': analyzed, 'skipped': skipped, 'errors': errors})
            if done == 1 or done % 100 == 0 or done == total:
                self.ui_queue.put(('scan_status',
                    u'STATIC: project res analysis',
                    u'Analyzed: %d; skipped: %d; errors: %d' % (
                        analyzed, skipped, errors),
                    done, total, current, time.time() - started, 1, errors))
        try:
            self.manifest = scan_static_scripts(
                self.res_root, WOTDATA_DIR,
                progress_callback=_static_progress,
                stop_event=self.stop_event,
                full_scan=self.full_scan,
                temp_root=TEMP_DIR,
                node_callback=_static_node,
                dispatcher=self.dispatcher)
            counts = self.manifest.get('counts', {})
            total = int(counts.get('candidates', 0))
            finished = (int(counts.get('analyzed_this_run', 0)) +
                        int(counts.get('unchanged_or_skipped', 0)) +
                        int(counts.get('errors', 0)))
            self.ui_queue.put(('scan_status',
                u'STATIC: project res analysis',
                u'Finished: analyzed %d; skipped %d; errors %d; complete %s' % (
                    int(counts.get('analyzed_this_run', 0)),
                    int(counts.get('unchanged_or_skipped', 0)),
                    int(counts.get('errors', 0)),
                    bool(self.manifest.get('complete'))),
                min(finished, total), total, u'', time.time() - started, 1,
                int(counts.get('errors', 0))))
            self.emit(u'STATIC: finished. Python files (.py/.pyc): %d; analyzed: %d; unchanged/skipped: %d; errors: %d; complete: %s.' % (
                int(counts.get('candidates', 0)),
                int(counts.get('analyzed_this_run', 0)),
                int(counts.get('unchanged_or_skipped', 0)),
                int(counts.get('errors', 0)),
                bool(self.manifest.get('complete'))))
        except Exception:
            self.error = traceback.format_exc()
            self.emit(u'STATIC: fatal analysis error: %s' % to_unicode(self.error[-900:]))
