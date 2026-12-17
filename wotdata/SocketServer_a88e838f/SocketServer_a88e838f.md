# SocketServer runtime API

- Module: SocketServer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:41Z
- Symbols: 50
- Resources: 0

## Runtime symbols

### SocketServer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BaseRequestHandler", 
    "BaseServer", 
    "DatagramRequestHandler", 
    "ForkingMixIn", 
    "ForkingTCPServer", 
    "ForkingUDPServer", 
    "StreamRequestHandler", 
    "TCPServer", 
    "ThreadingMixIn", 
    "ThreadingTCPServer", 
    "ThreadingUDPServer", 
    "UDPServer", 
    "_eintr_retry", 
    "errno", 
    "os", 
    "select", 
    "socket", 
    "sys", 
    "threading"
  ]
}

### SocketServer.BaseRequestHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "finish", 
    "handle", 
    "setup"
  ], 
  "bases": []
}

### SocketServer.BaseRequestHandler.finish

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SocketServer.BaseRequestHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/SocketServer.py", 
    "first_line": 665, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SocketServer.BaseRequestHandler.handle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SocketServer.BaseRequestHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/SocketServer.py", 
    "first_line": 662, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SocketServer.BaseRequestHandler.setup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SocketServer.BaseRequestHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/SocketServer.py", 
    "first_line": 659, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SocketServer.BaseServer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_handle_request_noblock", 
    "close_request", 
    "finish_request", 
    "handle_error", 
    "handle_request", 
    "handle_timeout", 
    "process_request", 
    "serve_forever", 
    "server_activate", 
    "server_close", 
    "shutdown", 
    "shutdown_request", 
    "timeout", 
    "verify_request"
  ], 
  "bases": []
}

### SocketServer.BaseServer._handle_request_noblock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SocketServer.BaseServer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/SocketServer.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SocketServer.BaseServer.close_request

- Kind: method
- Signature: (self, request)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SocketServer.BaseServer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "request"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/SocketServer.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SocketServer.BaseServer.finish_request

- Kind: method
- Signature: (self, request, client_address)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SocketServer.BaseServer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "request", 
      "client_address"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/SocketServer.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SocketServer.BaseServer.handle_error

- Kind: method
- Signature: (self, request, client_address)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SocketServer.BaseServer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "request", 
      "client_address"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/SocketServer.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SocketServer.BaseServer.handle_request

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SocketServer.BaseServer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/SocketServer.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SocketServer.BaseServer.handle_timeout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SocketServer.BaseServer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/SocketServer.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SocketServer.BaseServer.process_request

- Kind: method
- Signature: (self, request, client_address)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SocketServer.BaseServer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "request", 
      "client_address"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/SocketServer.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SocketServer.BaseServer.serve_forever

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SocketServer.BaseServer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poll_interval"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0.5"
    ], 
    "filename": "scripts/common/Lib/SocketServer.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SocketServer.BaseServer.server_activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SocketServer.BaseServer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/SocketServer.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SocketServer.BaseServer.server_close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SocketServer.BaseServer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/SocketServer.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SocketServer.BaseServer.shutdown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SocketServer.BaseServer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/SocketServer.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SocketServer.BaseServer.shutdown_request

- Kind: method
- Signature: (self, request)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SocketServer.BaseServer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "request"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/SocketServer.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SocketServer.BaseServer.verify_request

- Kind: method
- Signature: (self, request, client_address)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SocketServer.BaseServer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "request", 
      "client_address"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/SocketServer.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SocketServer.DatagramRequestHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "finish", 
    "setup"
  ], 
  "bases": [
    "SocketServer.BaseRequestHandler"
  ]
}

### SocketServer.DatagramRequestHandler.finish

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SocketServer.DatagramRequestHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/SocketServer.py", 
    "first_line": 733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SocketServer.DatagramRequestHandler.setup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SocketServer.DatagramRequestHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/SocketServer.py", 
    "first_line": 724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SocketServer.ForkingMixIn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "active_children", 
    "collect_children", 
    "handle_timeout", 
    "max_children", 
    "process_request", 
    "timeout"
  ], 
  "bases": []
}

### SocketServer.ForkingMixIn.collect_children

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SocketServer.ForkingMixIn", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/SocketServer.py", 
    "first_line": 518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SocketServer.ForkingMixIn.handle_timeout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SocketServer.ForkingMixIn", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/SocketServer.py", 
    "first_line": 552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SocketServer.ForkingMixIn.process_request

- Kind: method
- Signature: (self, request, client_address)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SocketServer.ForkingMixIn", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "request", 
      "client_address"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/SocketServer.py", 
    "first_line": 559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SocketServer.ForkingTCPServer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "SocketServer.ForkingMixIn", 
    "SocketServer.TCPServer"
  ]
}

### SocketServer.ForkingUDPServer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "SocketServer.ForkingMixIn", 
    "SocketServer.UDPServer"
  ]
}

### SocketServer.StreamRequestHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "disable_nagle_algorithm", 
    "finish", 
    "rbufsize", 
    "setup", 
    "timeout", 
    "wbufsize"
  ], 
  "bases": [
    "SocketServer.BaseRequestHandler"
  ]
}

### SocketServer.StreamRequestHandler.finish

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SocketServer.StreamRequestHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/SocketServer.py", 
    "first_line": 708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SocketServer.StreamRequestHandler.setup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SocketServer.StreamRequestHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/SocketServer.py", 
    "first_line": 698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SocketServer.TCPServer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "address_family", 
    "allow_reuse_address", 
    "close_request", 
    "fileno", 
    "get_request", 
    "request_queue_size", 
    "server_activate", 
    "server_bind", 
    "server_close", 
    "shutdown_request", 
    "socket_type"
  ], 
  "bases": [
    "SocketServer.BaseServer"
  ]
}

### SocketServer.TCPServer.close_request

- Kind: method
- Signature: (self, request)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SocketServer.TCPServer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "request"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/SocketServer.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SocketServer.TCPServer.fileno

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SocketServer.TCPServer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/SocketServer.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SocketServer.TCPServer.get_request

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SocketServer.TCPServer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/SocketServer.py", 
    "first_line": 461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SocketServer.TCPServer.server_activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SocketServer.TCPServer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/SocketServer.py", 
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SocketServer.TCPServer.server_bind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SocketServer.TCPServer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/SocketServer.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SocketServer.TCPServer.server_close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SocketServer.TCPServer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/SocketServer.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SocketServer.TCPServer.shutdown_request

- Kind: method
- Signature: (self, request)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SocketServer.TCPServer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "request"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/SocketServer.py", 
    "first_line": 469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SocketServer.ThreadingMixIn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "daemon_threads", 
    "process_request", 
    "process_request_thread"
  ], 
  "bases": []
}

### SocketServer.ThreadingMixIn.process_request

- Kind: method
- Signature: (self, request, client_address)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SocketServer.ThreadingMixIn", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "request", 
      "client_address"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/SocketServer.py", 
    "first_line": 605, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SocketServer.ThreadingMixIn.process_request_thread

- Kind: method
- Signature: (self, request, client_address)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SocketServer.ThreadingMixIn", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "request", 
      "client_address"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/SocketServer.py", 
    "first_line": 592, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SocketServer.ThreadingTCPServer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "SocketServer.ThreadingMixIn", 
    "SocketServer.TCPServer"
  ]
}

### SocketServer.ThreadingUDPServer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "SocketServer.ThreadingMixIn", 
    "SocketServer.UDPServer"
  ]
}

### SocketServer.UDPServer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "allow_reuse_address", 
    "close_request", 
    "get_request", 
    "max_packet_size", 
    "server_activate", 
    "shutdown_request", 
    "socket_type"
  ], 
  "bases": [
    "SocketServer.TCPServer"
  ]
}

### SocketServer.UDPServer.close_request

- Kind: method
- Signature: (self, request)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SocketServer.UDPServer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "request"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/SocketServer.py", 
    "first_line": 506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SocketServer.UDPServer.get_request

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SocketServer.UDPServer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/SocketServer.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SocketServer.UDPServer.server_activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SocketServer.UDPServer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/SocketServer.py", 
    "first_line": 498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SocketServer.UDPServer.shutdown_request

- Kind: method
- Signature: (self, request)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SocketServer.UDPServer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "request"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/SocketServer.py", 
    "first_line": 502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SocketServer._eintr_retry

- Kind: function
- Signature: (func, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/SocketServer.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- SocketServer.BaseRequestHandler — DECLARES_METHOD → SocketServer.BaseRequestHandler.finish (Runtime class dictionary)
- SocketServer.BaseRequestHandler — DECLARES_METHOD → SocketServer.BaseRequestHandler.handle (Runtime class dictionary)
- SocketServer.BaseRequestHandler — DECLARES_METHOD → SocketServer.BaseRequestHandler.setup (Runtime class dictionary)
- SocketServer.BaseServer — DECLARES_METHOD → SocketServer.BaseServer._handle_request_noblock (Runtime class dictionary)
- SocketServer.BaseServer — DECLARES_METHOD → SocketServer.BaseServer.close_request (Runtime class dictionary)
- SocketServer.BaseServer — DECLARES_METHOD → SocketServer.BaseServer.finish_request (Runtime class dictionary)
- SocketServer.BaseServer — DECLARES_METHOD → SocketServer.BaseServer.handle_error (Runtime class dictionary)
- SocketServer.BaseServer — DECLARES_METHOD → SocketServer.BaseServer.handle_request (Runtime class dictionary)
- SocketServer.BaseServer — DECLARES_METHOD → SocketServer.BaseServer.handle_timeout (Runtime class dictionary)
- SocketServer.BaseServer — DECLARES_METHOD → SocketServer.BaseServer.process_request (Runtime class dictionary)
- SocketServer.BaseServer — DECLARES_METHOD → SocketServer.BaseServer.serve_forever (Runtime class dictionary)
- SocketServer.BaseServer — DECLARES_METHOD → SocketServer.BaseServer.server_activate (Runtime class dictionary)
- SocketServer.BaseServer — DECLARES_METHOD → SocketServer.BaseServer.server_close (Runtime class dictionary)
- SocketServer.BaseServer — DECLARES_METHOD → SocketServer.BaseServer.shutdown (Runtime class dictionary)
- SocketServer.BaseServer — DECLARES_METHOD → SocketServer.BaseServer.shutdown_request (Runtime class dictionary)
- SocketServer.BaseServer — DECLARES_METHOD → SocketServer.BaseServer.verify_request (Runtime class dictionary)
- SocketServer.DatagramRequestHandler — DECLARES_METHOD → SocketServer.DatagramRequestHandler.finish (Runtime class dictionary)
- SocketServer.DatagramRequestHandler — DECLARES_METHOD → SocketServer.DatagramRequestHandler.setup (Runtime class dictionary)
- SocketServer.DatagramRequestHandler — INHERITS → SocketServer.BaseRequestHandler (Runtime class __bases__)
- SocketServer.ForkingMixIn — DECLARES_METHOD → SocketServer.ForkingMixIn.collect_children (Runtime class dictionary)
- SocketServer.ForkingMixIn — DECLARES_METHOD → SocketServer.ForkingMixIn.handle_timeout (Runtime class dictionary)
- SocketServer.ForkingMixIn — DECLARES_METHOD → SocketServer.ForkingMixIn.process_request (Runtime class dictionary)
- SocketServer.ForkingTCPServer — INHERITS → SocketServer.ForkingMixIn (Runtime class __bases__)
- SocketServer.ForkingTCPServer — INHERITS → SocketServer.TCPServer (Runtime class __bases__)
- SocketServer.ForkingUDPServer — INHERITS → SocketServer.ForkingMixIn (Runtime class __bases__)
- SocketServer.ForkingUDPServer — INHERITS → SocketServer.UDPServer (Runtime class __bases__)
- SocketServer.StreamRequestHandler — DECLARES_METHOD → SocketServer.StreamRequestHandler.finish (Runtime class dictionary)
- SocketServer.StreamRequestHandler — DECLARES_METHOD → SocketServer.StreamRequestHandler.setup (Runtime class dictionary)
- SocketServer.StreamRequestHandler — INHERITS → SocketServer.BaseRequestHandler (Runtime class __bases__)
- SocketServer.TCPServer — DECLARES_METHOD → SocketServer.TCPServer.close_request (Runtime class dictionary)
- SocketServer.TCPServer — DECLARES_METHOD → SocketServer.TCPServer.fileno (Runtime class dictionary)
- SocketServer.TCPServer — DECLARES_METHOD → SocketServer.TCPServer.get_request (Runtime class dictionary)
- SocketServer.TCPServer — DECLARES_METHOD → SocketServer.TCPServer.server_activate (Runtime class dictionary)
- SocketServer.TCPServer — DECLARES_METHOD → SocketServer.TCPServer.server_bind (Runtime class dictionary)
- SocketServer.TCPServer — DECLARES_METHOD → SocketServer.TCPServer.server_close (Runtime class dictionary)
- SocketServer.TCPServer — DECLARES_METHOD → SocketServer.TCPServer.shutdown_request (Runtime class dictionary)
- SocketServer.TCPServer — INHERITS → SocketServer.BaseServer (Runtime class __bases__)
- SocketServer.ThreadingMixIn — DECLARES_METHOD → SocketServer.ThreadingMixIn.process_request (Runtime class dictionary)
- SocketServer.ThreadingMixIn — DECLARES_METHOD → SocketServer.ThreadingMixIn.process_request_thread (Runtime class dictionary)
- SocketServer.ThreadingTCPServer — INHERITS → SocketServer.TCPServer (Runtime class __bases__)
- SocketServer.ThreadingTCPServer — INHERITS → SocketServer.ThreadingMixIn (Runtime class __bases__)
- SocketServer.ThreadingUDPServer — INHERITS → SocketServer.ThreadingMixIn (Runtime class __bases__)
- SocketServer.ThreadingUDPServer — INHERITS → SocketServer.UDPServer (Runtime class __bases__)
- SocketServer.UDPServer — DECLARES_METHOD → SocketServer.UDPServer.close_request (Runtime class dictionary)
- SocketServer.UDPServer — DECLARES_METHOD → SocketServer.UDPServer.get_request (Runtime class dictionary)
- SocketServer.UDPServer — DECLARES_METHOD → SocketServer.UDPServer.server_activate (Runtime class dictionary)
- SocketServer.UDPServer — DECLARES_METHOD → SocketServer.UDPServer.shutdown_request (Runtime class dictionary)
- SocketServer.UDPServer — INHERITS → SocketServer.TCPServer (Runtime class __bases__)
- SocketServer — IMPORTS → errno (Runtime module namespace reference)
- SocketServer — IMPORTS → os (Runtime module namespace reference)
- SocketServer — IMPORTS → select (Runtime module namespace reference)
- SocketServer — IMPORTS → socket (Runtime module namespace reference)
- SocketServer — IMPORTS → sys (Runtime module namespace reference)
- SocketServer — IMPORTS → threading (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:41Z | runtime_introspection | Read-only REPL inventory: 50 symbols and 54 relationships.
