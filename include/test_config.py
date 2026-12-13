# -*- coding: utf-8 -*-
from __future__ import print_function
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

import wot_api_browser
from resource_pipeline import (
    MAX_RESOURCE_BYTES, MAX_TEXT_BYTES, RESOURCE_PIPELINE_VERSION)
from static_script_worker import ANALYSIS_VERSION
from research_guidance import GUIDANCE_VERSION


def run():
    root = ROOT
    config_path = os.path.join(root, 'include', 'config.json')
    with open(config_path, 'rb') as stream:
        config = json.loads(stream.read().decode('utf-8'))

    research = config['research']
    repl = config['repl']
    storage = config['storage']
    workers = config['workers']

    assert research['max_repl_modules'] == wot_api_browser.MAX_REPL_MODULES
    assert research['max_objects_per_module'] == wot_api_browser.MAX_REPL_OBJECTS_PER_MODULE
    assert research['max_vfs_directories'] == wot_api_browser.MAX_REPL_VFS_DIRECTORIES
    assert research['max_vfs_entries_per_directory'] == wot_api_browser.MAX_REPL_VFS_ENTRIES_PER_DIRECTORY
    assert research['max_datasection_nodes'] == wot_api_browser.MAX_REPL_VFS_SECTION_NODES
    assert repl['transport'] == 'tcp_persistent_framed'
    assert repl['max_response_bytes'] == wot_api_browser.REPLClient.MAX_RESPONSE_SIZE
    assert repl['max_command_bytes'] == wot_api_browser.REPLClient.MAX_COMMAND_SIZE
    assert repl['max_header_bytes'] == wot_api_browser.REPLClient.MAX_HEADER_SIZE
    assert repl['max_batch_modules'] == wot_api_browser.MAX_REPL_BATCH
    assert storage['max_file_size_mb'] == 99
    assert storage['max_file_size_bytes'] <= 99 * 1024 * 1024
    assert workers['max_parallel_repl_workers'] == 1
    assert workers['repl_serialized'] is True
    assert workers['multiprocessing_enabled'] is False
    assert research['local_file_scanning'] is False
    assert research['max_resource_bytes'] == MAX_RESOURCE_BYTES
    assert research['max_text_resource_bytes'] == MAX_TEXT_BYTES
    assert research['static_analysis_version'] == ANALYSIS_VERSION
    assert research['resource_pipeline_version'] == RESOURCE_PIPELINE_VERSION
    assert research['research_guidance_version'] == GUIDANCE_VERSION

    scanner = object.__new__(wot_api_browser.LiveScanner)
    scanner.client_root = ''
    scanner.GAME_MODULE_PREFIXES = wot_api_browser.LiveScanner.GAME_MODULE_PREFIXES
    scanner.SENSITIVE_NAME_PARTS = wot_api_browser.LiveScanner.SENSITIVE_NAME_PARTS
    vfs_script = scanner._build_vfs_directory_script('', set())
    module_script = scanner._build_module_scan_script(['BigWorld'])
    compile(vfs_script, '<generated-vfs-script>', 'exec')
    compile(module_script, '<generated-module-script>', 'exec')
    assert 'import ResMgr' not in vfs_script
    assert 'sys.modules.get("ResMgr")' in vfs_script
    assert '_forbidden_objects' in module_script
    assert 'clearAllSpaces' in module_script
    for forbidden_call in ('BigWorld.quit(', 'BigWorld.restartGame(',
                           'BigWorld.disconnect(', 'BigWorld.resetEntityManager(',
                           'BigWorld.clearAllSpaces('):
        assert forbidden_call not in module_script

    print('PASS: config.json limits and REPL protocol match the implementation')


if __name__ == '__main__':
    run()
