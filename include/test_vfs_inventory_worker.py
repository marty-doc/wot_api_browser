# -*- coding: utf-8 -*-
from __future__ import print_function
import json
import threading
import unittest

from vfs_inventory_worker import VFSInventoryMixin


class FakeClient(object):
    def __init__(self, responses):
        self.responses = responses
        self.calls = []

    def request_many(self, commands):
        output = []
        for command in commands:
            selected = None
            for path, result in self.responses.items():
                if "_path = %r" % path in command:
                    selected = result
                    self.calls.append(path)
                    break
            if selected is None:
                raise AssertionError("Unexpected VFS request: " + command[:120])
            output.append(json.dumps(selected))
        return output


class FakeStore(object):
    def __init__(self):
        self.batches = []
        self.flushes = 0

    def save_resource_batch(self, directory, entries, sections, error,
                            update_index=False):
        self.batches.append((directory, list(entries), list(sections), error))

    def flush_index(self):
        self.flushes += 1


class FakeErrors(object):
    def save_error(self, category, target, message):
        raise AssertionError("Unexpected error: %s %s" % (category, target))


class Scanner(VFSInventoryMixin):
    def __init__(self, responses):
        self.client = FakeClient(responses)
        self.wotdata_store = FakeStore()
        self.error_reporter = FakeErrors()
        self.stop_event = threading.Event()
        self.vfs_files = set()
        self.vfs_inspected_sections = set()
        self.coverage_incomplete = False
        self.client_disconnected = False
        self.errors = 0
        self.research_progress = None
        self.messages = []

    def emit(self, message):
        self.messages.append(message)

    def emit_status(self, *args, **kwargs):
        pass

    def _progress_node(self, *args, **kwargs):
        pass

    def _decode_json_response(self, response):
        return json.loads(response)


class VFSInventoryTests(unittest.TestCase):
    def test_breadth_first_scan_releases_processed_queue_entries(self):
        responses = {
            '': {'directory': '', 'error': '', 'sections': [], 'entries': [
                {'name': 'scripts', 'path': 'scripts', 'kind': 'directory'},
                {'name': 'mods', 'path': 'mods', 'kind': 'directory'},
                {'name': 'root.xml', 'path': 'root.xml', 'kind': 'file'}]},
            'scripts': {'directory': 'scripts', 'error': '', 'sections': [],
                        'entries': [
                {'name': 'gui', 'path': 'scripts/gui', 'kind': 'directory'},
                {'name': 'components.xml', 'path': 'scripts/components.xml',
                 'kind': 'file'}]},
            'scripts/gui': {'directory': 'scripts/gui', 'error': '',
                            'sections': [], 'entries': [
                {'name': 'window.xml', 'path': 'scripts/gui/window.xml',
                 'kind': 'file'}]}
        }
        scanner = Scanner(responses)
        status = scanner._run_vfs_research()
        self.assertEqual(status, 'complete')
        self.assertEqual(scanner.client.calls, ['', 'scripts', 'scripts/gui'])
        self.assertEqual(scanner.vfs_files, set((
            'root.xml', 'scripts/components.xml',
            'scripts/gui/window.xml')))
        self.assertFalse(scanner.coverage_incomplete)
        self.assertEqual(scanner.wotdata_store.flushes, 1)


if __name__ == '__main__':
    unittest.main()
