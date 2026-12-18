# -*- coding: utf-8 -*-
from __future__ import print_function
import json
import os
import shutil
import socket
import tempfile
import threading
import unittest

import research_workers
import research_plan
import research_layers
from research_layers import ResearchLayerLedger
from research_workers import LiveScanner, _safe_id
from vfs_inventory_worker import VFSInventoryMixin


class QueueStub(object):
    def __init__(self):
        self.rows = []

    def put(self, row):
        self.rows.append(row)


class ErrorReporterStub(object):
    def __init__(self):
        self.rows = []

    def save_error(self, category, target, message):
        self.rows.append((category, target, message))


class DisconnectingClient(object):
    def __init__(self):
        self.calls = 0
        self.last_error = ''

    def request(self, command):
        self.calls += 1
        self.last_error = 'REPL server closed the connection while waiting for response'
        raise socket.error(self.last_error)


class EmptyRootClient(object):
    def __init__(self):
        self.calls = []

    def request_many(self, commands):
        self.calls.extend(commands)
        return [json.dumps({'entries': [], 'sections': [], 'error': ''})
                for command in commands]


class VFSHarness(VFSInventoryMixin):
    def __init__(self):
        self.client = EmptyRootClient()
        self.stop_event = threading.Event()
        self.research_progress = None
        self.wotdata_store = None
        self.error_reporter = ErrorReporterStub()
        self.vfs_files = set()
        self.vfs_inspected_sections = set()
        self.client_disconnected = False
        self.coverage_incomplete = False
        self.errors = 0
        self.messages = []

    def emit(self, message):
        self.messages.append(message)

    def emit_status(self, *args, **kwargs):
        pass

    def _progress_node(self, *args, **kwargs):
        pass

    def _decode_json_response(self, response):
        return json.loads(response)


class ResearchWorkerRegressionTests(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp(prefix='wot_research_worker_')
        self.old_wotdata = research_workers.WOTDATA_DIR
        self.old_guidance = research_workers.write_research_guidance
        research_workers.WOTDATA_DIR = self.root
        research_workers.write_research_guidance = None

    def tearDown(self):
        research_workers.WOTDATA_DIR = self.old_wotdata
        research_workers.write_research_guidance = self.old_guidance
        shutil.rmtree(self.root, ignore_errors=True)

    def test_safe_id_is_stable_and_path_safe(self):
        first = _safe_id(u'scripts/entities.xml')
        self.assertEqual(first, _safe_id(u'scripts/entities.xml'))
        self.assertNotIn('/', first)
        self.assertNotIn('\\\\', first)
        self.assertTrue(first.startswith('scripts_entities.xml_'))
        self.assertNotEqual(first, _safe_id(u'scripts/components.xml'))

    def test_atomic_write_restores_previous_file_after_replace_failure(self):
        target = os.path.join(self.root, 'snapshot.json')
        with open(target, 'wb') as stream:
            stream.write(b'old-data')
        original_rename = research_workers.os.rename
        backup = target + '.bak'

        def failing_rename(source, destination):
            if destination == target and source != backup:
                raise IOError('simulated replacement failure')
            return original_rename(source, destination)

        research_workers.os.rename = failing_rename
        try:
            self.assertRaises(IOError, research_workers._atomic_write,
                              target, b'new-data')
        finally:
            research_workers.os.rename = original_rename
        with open(target, 'rb') as stream:
            self.assertEqual(stream.read(), b'old-data')
        self.assertFalse(os.path.exists(backup))

    def test_plan_checkpoint_survives_atomic_replace_failure(self):
        plan_root = os.path.join(self.root, 'plan')
        path = research_plan.initialize_plan(plan_root)
        research_plan.update_phase(
            plan_root, 'runtime_baseline', 'complete', {'loaded_modules': 1})
        with open(path, 'rb') as stream:
            original = stream.read()
        original_rename = research_plan.os.rename
        backup = path + '.bak'

        def failing_rename(source, destination):
            if destination == path and source != backup:
                raise IOError('simulated plan replacement failure')
            return original_rename(source, destination)

        research_plan.os.rename = failing_rename
        try:
            self.assertRaises(IOError, research_plan.update_phase,
                              plan_root, 'runtime_baseline', 'failed', {})
        finally:
            research_plan.os.rename = original_rename
        with open(path, 'rb') as stream:
            self.assertEqual(stream.read(), original)
        self.assertFalse(os.path.exists(backup))

    def test_layer_snapshot_survives_atomic_replace_failure(self):
        layer_root = os.path.join(self.root, 'layers')
        ledger = ResearchLayerLedger(layer_root)
        ledger.snapshot(force=True)
        path = ledger.path
        with open(path, 'rb') as stream:
            original = stream.read()
        ledger.record({
            'node_id': 'runtime.module:Test',
            'scope': 'runtime', 'level': 2, 'status': 'INSPECTED'
        })
        original_rename = research_layers.os.rename
        backup = path + '.bak'

        def failing_rename(source, destination):
            if destination == path and source != backup:
                raise IOError('simulated layer replacement failure')
            return original_rename(source, destination)

        research_layers.os.rename = failing_rename
        try:
            self.assertRaises(IOError, ledger.snapshot, True)
        finally:
            research_layers.os.rename = original_rename
        with open(path, 'rb') as stream:
            self.assertEqual(stream.read(), original)
        self.assertFalse(os.path.exists(backup))

    def test_transport_failure_does_not_retry_disconnected_module(self):
        reporter = ErrorReporterStub()
        client = DisconnectingClient()
        scanner = LiveScanner(
            reporter, client, threading.Event(), QueueStub(),
            full_scan=True, wotdata_store=None, client_root='')
        scanner._get_runtime_environment = lambda: {}
        scanner._get_module_inventory = lambda: {
            'modules': [{'name': 'OneModule', 'path': ''}],
            'truncated': False, 'none_module_entries': 0}
        scanner._save_core_discovery = lambda *args, **kwargs: None
        scanner._save_module_inventory = lambda *args, **kwargs: None
        scanner._build_module_scan_script = lambda names: 'pass'
        scanner._scan_structural_registries = lambda: self.fail(
            'structural registry phase must not run after REPL disconnect')
        scanner._run_vfs_research = lambda: self.fail(
            'VFS phase must not run after REPL disconnect')

        scanner.run()

        self.assertEqual(client.calls, 1)
        self.assertTrue(scanner.client_disconnected)
        self.assertTrue(scanner.coverage_incomplete)
        self.assertEqual(scanner.phase_statuses['native_engine'], 'partial')
        self.assertEqual(scanner.phase_statuses['component_registries'], 'blocked')
        self.assertEqual(scanner.phase_statuses['vfs_inventory'], 'blocked')
        self.assertTrue(reporter.rows)

    def test_empty_vfs_root_uses_known_fallback_roots_and_reports_gap(self):
        scanner = VFSHarness()
        status = scanner._run_vfs_research()
        # One root query plus the known fallback namespace roots.
        self.assertEqual(len(scanner.client.calls), 17)
        self.assertEqual(status, 'partial')
        self.assertTrue(scanner.coverage_incomplete)
        self.assertEqual(scanner.errors, 1)
        self.assertTrue(any(row[0] == 'VFS_ROOT_DISCOVERY'
                            for row in scanner.error_reporter.rows))


    def _make_level_scanner(self, modules):
        scanner = LiveScanner(
            ErrorReporterStub(), object(), threading.Event(), QueueStub(),
            full_scan=True, wotdata_store=None, client_root='')
        scanner._get_module_inventory = lambda: {
            'modules': list(modules), 'truncated': False,
            'none_module_entries': 0}
        scanner._save_module_inventory = lambda rows: None
        scanner._save_module_result = lambda item: None
        scanner._build_module_scan_script = lambda names: names[0]
        scanner._remote_exec = lambda name: [{
            'module': name, 'objects': [], 'relationships': [],
            'truncated': False}]
        return scanner

    def test_level_worker_leaves_final_index_commit_to_coordinator(self):
        class StoreSpy(object):
            def __init__(self):
                self.flush_calls = 0
                self.finalize_calls = 0

            def flush_index(self):
                self.flush_calls += 1

            def finalize_research_graph(self):
                self.finalize_calls += 1

        scanner = self._make_level_scanner([])
        scanner.wotdata_store = StoreSpy()
        scanner.runtime_environment = {
            'executable': 'C:/Games/WorldOfTanks.exe',
            'process_id': 321, 'python_version': '2.7.18'}
        scanner._get_runtime_environment = lambda: scanner.runtime_environment
        result = scanner.run_level(1)
        self.assertEqual(result['status'], 'complete')
        self.assertEqual(scanner.wotdata_store.flush_calls, 0)
        self.assertEqual(scanner.wotdata_store.finalize_calls, 0)

    def test_level1_only_captures_executable_runtime_baseline(self):
        scanner = self._make_level_scanner([])
        scanner._get_module_inventory = lambda: self.fail(
            'lvl1 must not enumerate or inspect modules')
        scanner.runtime_environment = {
            'executable': 'C:/Games/WorldOfTanks.exe',
            'process_id': 123, 'python_version': '2.7.18'}
        scanner._get_runtime_environment = lambda: scanner.runtime_environment
        result = scanner.run_level(1)
        self.assertEqual(result['status'], 'complete')
        self.assertTrue(os.path.isfile(os.path.join(
            self.root, '_index', 'runtime_snapshots',
            'scan_level_1_executable.json')))

    def test_level2_inspects_only_native_engine_modules(self):
        modules = [
            {'name': 'BigWorld', 'game': True, 'path': ''},
            {'name': 'ResMgr', 'game': True, 'path': ''},
            {'name': 'sys', 'game': False, 'path': ''},
            {'name': 'Account', 'game': True, 'path': ''}]
        scanner = self._make_level_scanner(modules)
        result = scanner.run_level(2)
        self.assertEqual(result['status'], 'complete')
        self.assertEqual(result['modules_discovered'], 2)
        self.assertEqual(result['modules_inspected'], 2)

    def test_level3_and_level4_have_disjoint_module_scopes(self):
        modules = [
            {'name': 'sys', 'game': False, 'path': ''},
            {'name': 'json', 'game': False, 'path': ''},
            {'name': 'BigWorld', 'game': True, 'path': ''},
            {'name': 'Account', 'game': True, 'path': ''}]
        runtime_scanner = self._make_level_scanner(modules)
        runtime_result = runtime_scanner.run_level(3)
        client_scanner = self._make_level_scanner(modules)
        client_scanner._scan_structural_registries = lambda: True
        client_result = client_scanner.run_level(4)
        self.assertEqual(runtime_result['modules_discovered'], 2)
        self.assertEqual(client_result['modules_discovered'], 1)
        self.assertEqual(runtime_result['modules_inspected'], 2)
        self.assertEqual(client_result['modules_inspected'], 1)


if __name__ == '__main__':
    unittest.main()
