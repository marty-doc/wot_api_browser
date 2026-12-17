# -*- coding: utf-8 -*-
from __future__ import print_function
import socket
import threading
import inspect
import sys
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

import wot_api_browser
from include.repl_client import REPLClient as StandaloneREPLClient


def recv_exactly(reader, size):
    chunks = []
    remaining = size
    while remaining:
        chunk = reader.read(remaining)
        if not chunk:
            raise IOError('Client disconnected during payload')
        chunks.append(chunk)
        remaining -= len(chunk)
    return ''.join(chunks)


def send_frame(connection, frame_type, command_id, payload=''):
    connection.sendall('%s %d %d\n' % (frame_type, command_id, len(payload)))
    if payload:
        connection.sendall(payload)


class FakeReplServer(threading.Thread):
    """Small protocol fixture matching repl/mod_tcpserver.py framing."""
    def __init__(self, command_count):
        threading.Thread.__init__(self)
        self.daemon = True
        self.command_count = command_count
        self.server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.server.bind(('127.0.0.1', 0))
        self.server.listen(1)
        self.port = self.server.getsockname()[1]
        self.errors = []

    def run(self):
        connection = None
        reader = None
        try:
            connection, address = self.server.accept()
            connection.settimeout(3)
            reader = connection.makefile('rb')
            send_frame(connection, 'HELLO', 0, 'Connected to WoT BigWorld REPL. UTF-8 mode.')
            for unused in range(self.command_count):
                header = reader.readline(129)
                if not header or not header.endswith('\n'):
                    raise IOError('Invalid or missing COMMAND header')
                parts = header.strip().split()
                if len(parts) != 3 or parts[0] != 'COMMAND':
                    raise ValueError('Expected COMMAND frame')
                command_id = int(parts[1])
                size = int(parts[2])
                source = recv_exactly(reader, size)
                if 'WOT_REPL_CONNECTION_OK' in source:
                    result = 'WOT_REPL_CONNECTION_OK\n'
                else:
                    result = 'SECOND_REQUEST\n'
                send_frame(connection, 'RESULT', command_id, result)
                send_frame(connection, 'END', command_id)
        except Exception as exc:
            self.errors.append(str(exc))
        finally:
            if reader is not None:
                reader.close()
            if connection is not None:
                connection.close()
            self.server.close()


def run():
    # The main application keeps its historical public import path while the
    # implementation lives in the standalone helper module.
    assert wot_api_browser.REPLClient is StandaloneREPLClient

    # One accepted socket must carry the handshake check and every command.
    server = FakeReplServer(5)
    server.start()
    client = wot_api_browser.REPLClient('127.0.0.1', server.port, timeout=3)

    success, message = client.test_connection()
    assert success, message
    first_socket = client.sock
    assert first_socket is not None

    # A repeated Connect/check must reuse the same TCP session, not replace it.
    success, message = client.test_connection()
    assert success, message
    assert client.sock is first_socket, 'Connection check unexpectedly replaced the TCP session'

    second = client.request("print('SECOND_REQUEST')")
    assert 'SECOND_REQUEST' in second
    pipelined = client.request_many([
        "print('PIPELINED_A')",
        "print('PIPELINED_B')"
    ])
    assert len(pipelined) == 2
    assert all('SECOND_REQUEST' in value for value in pipelined)
    assert client.sock is first_socket, 'Client should reuse one persistent connection'

    # Regression checks for generated in-client Python scripts.  Compile them
    # with the same Python 2.7 interpreter used by the game/browser.
    inventory_source = inspect.getsource(wot_api_browser.LiveScanner._get_module_inventory)
    assert inventory_source.index('if len(_rows) >= _limit:') < inventory_source.index('_rows.append({')
    assert 'if _module is None:' in inventory_source
    assert "'none_module_entries': int(none_module_entries or 0)" in inspect.getsource(
        wot_api_browser.LiveScanner._save_core_discovery)

    scanner = wot_api_browser.LiveScanner(
        None, None, threading.Event(), wot_api_browser.Queue.Queue(),
        wotdata_store=object())
    captured = {}
    def capture_inventory(source):
        captured['source'] = source
        return {'modules': [], 'truncated': False, 'none_module_entries': 7}
    scanner._remote_exec = capture_inventory
    inventory = scanner._get_module_inventory()
    assert inventory.get('none_module_entries') == 7
    assert 'if _module is None:' in captured['source']
    assert '_none_count += 1' in captured['source']
    assert compile(captured['source'], '<module-inventory-script>', 'exec')

    module_script = scanner._build_module_scan_script(['BigWorld', 'ResMgr'])
    assert '_instance_attr_names = []' in module_script
    assert 'if len(_instance_attr_names) >= 100:' in module_script
    assert '_is_sensitive(_key)' in module_script
    assert '"redacted_sensitive"' in module_script
    assert compile(module_script, '<module-research-script>', 'exec')

    vfs_script = scanner._build_vfs_directory_script('scripts')
    assert 'for _index, _key in enumerate(_keys):' in vfs_script
    assert '_section.child(_index)' in vfs_script
    assert '_section.child(_key)' not in vfs_script
    assert compile(vfs_script, '<vfs-research-script>', 'exec')

    client._close_socket()
    server.join(5)
    assert not server.is_alive(), 'Fake REPL server did not finish'
    assert not server.errors, '; '.join(server.errors)
    print('PASS: one persistent TCP connection; sequential framed requests')


if __name__ == '__main__':
    run()
