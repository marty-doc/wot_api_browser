# -*- coding: utf-8 -*-
from __future__ import print_function

import socket
import threading


DEFAULT_HOST = '127.0.0.1'
DEFAULT_PORT = 2222
REPL_TIMEOUT = 300.0
CONNECT_TIMEOUT = 5.0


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
        try:
            return text_type(repr(value))
        except Exception:
            return u''


class REPLClient(object):
    """Client for the framed, persistent TCP protocol in repl/mod_tcpserver.py."""

    MAX_HEADER_SIZE = 128
    MAX_COMMAND_SIZE = 1024 * 1024
    # Keep peak response memory bounded on the supported 32-bit Python 2.7 runtime.
    # A response is temporarily held as frame chunks, joined bytes and Unicode.
    MAX_RESPONSE_SIZE = 32 * 1024 * 1024

    def __init__(self, host=DEFAULT_HOST, port=DEFAULT_PORT, timeout=REPL_TIMEOUT):
        self.host = host
        self.port = int(port)
        self.timeout = float(timeout)
        self.request_lock = threading.RLock()
        self.sequence = 0
        self.last_error = ''
        self.sock = None
        self._reader = None
        self._read_context = 'waiting for server data'

    def _close_socket(self):
        sock = self.sock
        self.sock = None
        reader = self._reader
        self._reader = None
        if reader is not None:
            try:
                reader.close()
            except Exception:
                pass
        if sock is not None:
            try:
                sock.shutdown(socket.SHUT_RDWR)
            except Exception:
                pass
            try:
                sock.close()
            except Exception:
                pass

    def set_endpoint(self, host, port):
        with self.request_lock:
            new_host = _text(host).strip()
            new_port = int(port)
            if new_host != self.host or new_port != self.port:
                self._close_socket()
            self.host = new_host
            self.port = new_port

    def _recv_header(self):
        if self._reader is None:
            raise socket.error('REPL response reader is not available.')
        line = self._reader.readline(self.MAX_HEADER_SIZE + 1)
        if not line:
            raise socket.error('REPL server closed the connection %s.' % self._read_context)
        if len(line) > self.MAX_HEADER_SIZE or not line.endswith(b'\n'):
            raise ValueError('REPL response frame header is too long or incomplete.')
        return line[:-1].decode('ascii', 'strict')

    def _recv_exactly(self, size):
        if self._reader is None:
            raise socket.error('REPL response reader is not available.')
        chunks = []
        remaining = size
        while remaining:
            chunk = self._reader.read(remaining)
            if not chunk:
                raise socket.error('REPL disconnected in the middle of a frame payload.')
            chunks.append(chunk)
            remaining -= len(chunk)
        return b''.join(chunks)

    def _read_frame(self):
        header = self._recv_header()
        parts = header.split()
        if len(parts) != 3:
            raise ValueError('Invalid REPL frame header: %s' % header[:128])
        frame_type = parts[0]
        command_id = int(parts[1])
        payload_size = int(parts[2])
        if frame_type not in ('HELLO', 'RESULT', 'ERROR', 'END'):
            raise ValueError('Unknown REPL frame type: %s' % frame_type)
        if command_id < 0:
            raise ValueError('Invalid REPL command ID.')
        if payload_size < 0 or payload_size > self.MAX_RESPONSE_SIZE:
            raise ValueError('REPL response frame exceeds the configured size limit.')
        payload = self._recv_exactly(payload_size)
        return frame_type, command_id, payload

    def connect(self):
        """Open one persistent session and consume the server HELLO frame."""
        with self.request_lock:
            if self.sock is not None:
                return True
            sock = None
            try:
                sock = socket.create_connection((self.host, self.port), self.timeout)
                sock.settimeout(self.timeout)
                self.sock = sock
                self._reader = sock.makefile('rb')
                self._read_context = 'before sending the initial HELLO frame'
                frame_type, command_id, payload = self._read_frame()
                if frame_type != 'HELLO' or command_id != 0:
                    raise ValueError('Expected the initial REPL HELLO frame; received %s %s.' %
                                     (frame_type, command_id))
                greeting = _text(payload)
                self._read_context = 'while idle after HELLO'
                self.last_error = ''
                return True
            except Exception as exc:
                self.last_error = _text(exc)
                self._close_socket()
                raise

    def request(self, command):
        """Send one source block and wait for its RESULT/ERROR and END frames."""
        with self.request_lock:
            try:
                if self.sock is None:
                    self.connect()
                command_text = _text(command)
                payload = command_text.encode('utf-8', 'replace')
                if len(payload) > self.MAX_COMMAND_SIZE:
                    raise ValueError('REPL command exceeds the 1 MiB server limit.')
                self.sequence += 1
                sequence = self.sequence
                header = 'COMMAND %d %d\n' % (sequence, len(payload))
                self._read_context = 'while waiting for command %d response' % sequence
                self.sock.sendall(header.encode('ascii') + payload)
                response = []
                response_size = 0
                while True:
                    frame_type, command_id, frame_payload = self._read_frame()
                    if command_id != sequence:
                        raise ValueError('REPL response command ID mismatch: expected %d, got %d.' %
                                         (sequence, command_id))
                    if frame_type in ('RESULT', 'ERROR'):
                        response_size += len(frame_payload)
                        if response_size > self.MAX_RESPONSE_SIZE:
                            raise ValueError('REPL response exceeded the configured size limit.')
                        response.append(frame_payload)
                    elif frame_type == 'END':
                        if frame_payload:
                            raise ValueError('REPL END frame must have an empty payload.')
                        self._read_context = 'while idle after command %d' % sequence
                        self.last_error = ''
                        return _text(b''.join(response))
                    else:
                        raise ValueError('Unexpected %s frame while waiting for command %d.' %
                                         (frame_type, sequence))
            except Exception as exc:
                self.last_error = _text(exc)
                self._close_socket()
                raise

    def request_many(self, commands):
        """Pipeline commands over one persistent socket and collect replies in order."""
        with self.request_lock:
            try:
                if self.sock is None:
                    self.connect()
                sequences = []
                for command in commands:
                    payload = _text(command).encode('utf-8', 'replace')
                    if len(payload) > self.MAX_COMMAND_SIZE:
                        raise ValueError('REPL command exceeds the 1 MiB server limit.')
                    self.sequence += 1
                    sequence = self.sequence
                    header = 'COMMAND %d %d\n' % (sequence, len(payload))
                    self.sock.sendall(header.encode('ascii') + payload)
                    sequences.append(sequence)

                responses = []
                batch_response_size = 0
                for sequence in sequences:
                    response = []
                    response_size = 0
                    while True:
                        frame_type, command_id, frame_payload = self._read_frame()
                        if command_id != sequence:
                            raise ValueError(
                                'REPL response command ID mismatch: expected %d, got %d.' %
                                (sequence, command_id))
                        if frame_type in ('RESULT', 'ERROR'):
                            response_size += len(frame_payload)
                            batch_response_size += len(frame_payload)
                            if response_size > self.MAX_RESPONSE_SIZE:
                                raise ValueError('REPL response exceeded the configured size limit.')
                            if batch_response_size > self.MAX_RESPONSE_SIZE:
                                raise ValueError('REPL batch exceeded the total response memory limit.')
                            response.append(frame_payload)
                        elif frame_type == 'END':
                            if frame_payload:
                                raise ValueError('REPL END frame must have an empty payload.')
                            responses.append(_text(b''.join(response)))
                            self._read_context = 'while idle after command %d' % sequence
                            break
                        else:
                            raise ValueError(
                                'Unexpected %s frame while waiting for command %d.' %
                                (frame_type, sequence))
                self.last_error = ''
                return responses
            except Exception as exc:
                self.last_error = _text(exc)
                self._close_socket()
                raise

    def test_connection(self):
        """
        Verify the server handshake and one harmless command.

        Keep an existing TCP session alive.  The WoT server supports one
        active client session, so reconnecting here would unnecessarily
        replace a working session and can interrupt queued research.
        """
        previous_timeout = self.timeout
        try:
            with self.request_lock:
                self.timeout = CONNECT_TIMEOUT
                if self.sock is None:
                    self.connect()
                response = self.request("print('WOT_REPL_CONNECTION_OK')")
                if 'WOT_REPL_CONNECTION_OK' in response:
                    self.last_error = ''
                    return (True, 'REPL connected; persistent TCP session and sequential command test succeeded.')
                self.last_error = (
                    'REPL transport is connected, but the harmless test command '
                    'returned unexpected output: ' + _text(response[-300:])
                )
                return (False, self.last_error)
        except Exception as exc:
            self.last_error = _text(exc)
            return (False, self.last_error)
        finally:
            self.timeout = previous_timeout
            if self.sock is not None:
                try:
                    self.sock.settimeout(previous_timeout)
                except Exception:
                    self._close_socket()
