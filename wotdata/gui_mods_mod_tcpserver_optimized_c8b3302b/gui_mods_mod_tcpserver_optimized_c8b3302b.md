# gui.mods.mod_tcpserver_optimized runtime API

- Module: gui.mods.mod_tcpserver_optimized
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:01Z
- Symbols: 49
- Resources: 0

## Runtime symbols

### gui.mods.mod_tcpserver_optimized

- Kind: module
- Evidence: RUNTIME_INTROSPECTION


UTF-8 TCP REPL server for World of Tanks BigWorld.
Python 2.7 compatible.

The server runs for the lifetime of the game client.


Attributes JSON:
{
  "attribute_count": 55, 
  "attribute_names": [
    "BigWorld", 
    "Capture", 
    "ClientSession", 
    "HOST", 
    "IDLE_TICK_DELAY", 
    "MAX_COMMAND_SIZE", 
    "MAX_HEADER_SIZE", 
    "MAX_RESPONSE_CHUNK_CHARS", 
    "MAX_TICK_EXECUTION_SECONDS", 
    "PORT", 
    "Queue", 
    "SERVER_ACCEPT_TIMEOUT", 
    "StreamProxy", 
    "TICK_DELAY", 
    "_active_session", 
    "_command_lock", 
    "_commands", 
    "_generation", 
    "_io", 
    "_lifecycle_lock", 
    "_real_stderr", 
    "_real_stdout", 
    "_repl", 
    "_server_socket", 
    "_server_started", 
    "_server_thread_instance", 
    "_socket_lock", 
    "_stderr_proxy", 
    "_stdout_proxy", 
    "clear_command_queue", 
    "client_thread", 
    "codeop", 
    "discard_session_commands", 
    "enqueue_command", 
    "execute_code", 
    "fail_server", 
    "get_next_command", 
    "init", 
    "install_streams", 
    "is_active_session", 
    "is_running", 
    "log_exception", 
    "log_message", 
    "process_commands", 
    "receive_exactly", 
    "restore_streams", 
    "send_frame", 
    "send_text_frames", 
    "server_thread", 
    "socket", 
    "start", 
    "sys", 
    "threading", 
    "time", 
    "traceback"
  ]
}

### gui.mods.mod_tcpserver_optimized.Capture

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "flush", 
    "getvalue", 
    "write"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.mods.mod_tcpserver_optimized.Capture.flush

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_tcpserver_optimized.Capture", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_tcpserver_optimized.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_tcpserver_optimized.Capture.getvalue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_tcpserver_optimized.Capture", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_tcpserver_optimized.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_tcpserver_optimized.Capture.write

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_tcpserver_optimized.Capture", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_tcpserver_optimized.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_tcpserver_optimized.ClientSession

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "close", 
    "send_frame", 
    "sender_thread", 
    "start_sender"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.mods.mod_tcpserver_optimized.ClientSession.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_tcpserver_optimized.ClientSession", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_tcpserver_optimized.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_tcpserver_optimized.ClientSession.send_frame

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_tcpserver_optimized.ClientSession", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "message_type", 
      "command_id", 
      "payload"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "C:/Python27/Scripts/wotmod/mod_tcpserver_optimized.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_tcpserver_optimized.ClientSession.sender_thread

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_tcpserver_optimized.ClientSession", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_tcpserver_optimized.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_tcpserver_optimized.ClientSession.start_sender

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_tcpserver_optimized.ClientSession", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_tcpserver_optimized.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_tcpserver_optimized.HOST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.mods.mod_tcpserver_optimized.IDLE_TICK_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.mods.mod_tcpserver_optimized.MAX_COMMAND_SIZE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.mods.mod_tcpserver_optimized.MAX_HEADER_SIZE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.mods.mod_tcpserver_optimized.MAX_RESPONSE_CHUNK_CHARS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.mods.mod_tcpserver_optimized.MAX_TICK_EXECUTION_SECONDS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.mods.mod_tcpserver_optimized.PORT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.mods.mod_tcpserver_optimized.SERVER_ACCEPT_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.mods.mod_tcpserver_optimized.StreamProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "flush", 
    "write"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.mods.mod_tcpserver_optimized.StreamProxy.flush

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_tcpserver_optimized.StreamProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_tcpserver_optimized.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_tcpserver_optimized.StreamProxy.write

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_tcpserver_optimized.StreamProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_tcpserver_optimized.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_tcpserver_optimized.TICK_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.mods.mod_tcpserver_optimized._active_session

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "gui.mods.mod_tcpserver_optimized.ClientSession"
}

### gui.mods.mod_tcpserver_optimized._generation

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.mods.mod_tcpserver_optimized._lifecycle_lock

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_RLock__owner", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_RLock__count", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_RLock__block", 
      "type": "thread.lock"
    }
  ], 
  "class": "threading._RLock"
}

### gui.mods.mod_tcpserver_optimized._server_started

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.mods.mod_tcpserver_optimized._server_thread_instance

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    {
      "name": "_Thread__name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_Thread__ident", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_Thread__block", 
      "type": "threading._Condition"
    }, 
    {
      "name": "_Thread__target", 
      "type": "__builtin__.function"
    }, 
    {
      "name": "_Thread__daemonic", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_Thread__stopped", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_Thread__kwargs", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_Thread__args", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "_Thread__started", 
      "type": "threading._Event"
    }, 
    {
      "name": "_Thread__initialized", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_Thread__stderr", 
      "type": "gui.mods.mod_tcpserver_optimized.StreamProxy"
    }
  ], 
  "class": "threading.Thread"
}

### gui.mods.mod_tcpserver_optimized._stderr_proxy

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "real_stream", 
      "type": "BigWorld.PyOutputStream"
    }, 
    {
      "name": "capture_name", 
      "type": "__builtin__.str"
    }
  ], 
  "class": "gui.mods.mod_tcpserver_optimized.StreamProxy"
}

### gui.mods.mod_tcpserver_optimized._stdout_proxy

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "real_stream", 
      "type": "BigWorld.PyOutputStream"
    }, 
    {
      "name": "capture_name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "softspace", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "gui.mods.mod_tcpserver_optimized.StreamProxy"
}

### gui.mods.mod_tcpserver_optimized.clear_command_queue

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_tcpserver_optimized.py", 
    "first_line": 434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_tcpserver_optimized.client_thread

- Kind: function
- Signature: (session)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "session"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_tcpserver_optimized.py", 
    "first_line": 607, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_tcpserver_optimized.discard_session_commands

- Kind: function
- Signature: (session)
- Evidence: RUNTIME_INTROSPECTION


    Remove queued commands belonging to one disconnected session.
    Preserve commands belonging to other sessions.
    

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "session"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_tcpserver_optimized.py", 
    "first_line": 404, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_tcpserver_optimized.enqueue_command

- Kind: function
- Signature: (session, command_id, source)
- Evidence: RUNTIME_INTROSPECTION


    Add a command only if its session is still active.
    

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "session", 
      "command_id", 
      "source"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_tcpserver_optimized.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_tcpserver_optimized.execute_code

- Kind: function
- Signature: (code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "code"
    ], 
    "code_flags": 66, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_tcpserver_optimized.py", 
    "first_line": 451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_tcpserver_optimized.fail_server

- Kind: function
- Signature: (generation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "generation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_tcpserver_optimized.py", 
    "first_line": 824, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_tcpserver_optimized.get_next_command

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_tcpserver_optimized.py", 
    "first_line": 395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_tcpserver_optimized.init

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_tcpserver_optimized.py", 
    "first_line": 1088, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_tcpserver_optimized.install_streams

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_tcpserver_optimized.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_tcpserver_optimized.is_active_session

- Kind: function
- Signature: (session, generation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "session", 
      "generation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_tcpserver_optimized.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_tcpserver_optimized.is_running

- Kind: function
- Signature: (generation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "generation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_tcpserver_optimized.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_tcpserver_optimized.log_exception

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_tcpserver_optimized.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_tcpserver_optimized.log_message

- Kind: function
- Signature: (message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "message"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_tcpserver_optimized.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_tcpserver_optimized.process_commands

- Kind: function
- Signature: (generation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "generation"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_tcpserver_optimized.py", 
    "first_line": 476, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_tcpserver_optimized.receive_exactly

- Kind: function
- Signature: (reader, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "reader", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_tcpserver_optimized.py", 
    "first_line": 591, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_tcpserver_optimized.restore_streams

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_tcpserver_optimized.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_tcpserver_optimized.send_frame

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "session", 
      "message_type", 
      "command_id", 
      "payload"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "C:/Python27/Scripts/wotmod/mod_tcpserver_optimized.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_tcpserver_optimized.send_text_frames

- Kind: function
- Signature: (session, message_type, command_id, payload)
- Evidence: RUNTIME_INTROSPECTION

Send large text as multiple ordinary RESULT/ERROR frames.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "session", 
      "message_type", 
      "command_id", 
      "payload"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_tcpserver_optimized.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_tcpserver_optimized.server_thread

- Kind: function
- Signature: (generation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "generation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_tcpserver_optimized.py", 
    "first_line": 865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_tcpserver_optimized.start

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_tcpserver_optimized.py", 
    "first_line": 1019, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.mods.mod_tcpserver_optimized.Capture — DECLARES_METHOD → gui.mods.mod_tcpserver_optimized.Capture.flush (Runtime class dictionary)
- gui.mods.mod_tcpserver_optimized.Capture — DECLARES_METHOD → gui.mods.mod_tcpserver_optimized.Capture.getvalue (Runtime class dictionary)
- gui.mods.mod_tcpserver_optimized.Capture — DECLARES_METHOD → gui.mods.mod_tcpserver_optimized.Capture.write (Runtime class dictionary)
- gui.mods.mod_tcpserver_optimized.Capture — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.mods.mod_tcpserver_optimized.ClientSession — DECLARES_METHOD → gui.mods.mod_tcpserver_optimized.ClientSession.close (Runtime class dictionary)
- gui.mods.mod_tcpserver_optimized.ClientSession — DECLARES_METHOD → gui.mods.mod_tcpserver_optimized.ClientSession.send_frame (Runtime class dictionary)
- gui.mods.mod_tcpserver_optimized.ClientSession — DECLARES_METHOD → gui.mods.mod_tcpserver_optimized.ClientSession.sender_thread (Runtime class dictionary)
- gui.mods.mod_tcpserver_optimized.ClientSession — DECLARES_METHOD → gui.mods.mod_tcpserver_optimized.ClientSession.start_sender (Runtime class dictionary)
- gui.mods.mod_tcpserver_optimized.ClientSession — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.mods.mod_tcpserver_optimized.StreamProxy — DECLARES_METHOD → gui.mods.mod_tcpserver_optimized.StreamProxy.flush (Runtime class dictionary)
- gui.mods.mod_tcpserver_optimized.StreamProxy — DECLARES_METHOD → gui.mods.mod_tcpserver_optimized.StreamProxy.write (Runtime class dictionary)
- gui.mods.mod_tcpserver_optimized.StreamProxy — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.mods.mod_tcpserver_optimized — EXPOSES_RUNTIME_INSTANCE → gui.mods.mod_tcpserver_optimized.StreamProxy (Instance found in module global namespace)
- gui.mods.mod_tcpserver_optimized — EXPOSES_RUNTIME_INSTANCE → threading.Thread (Instance found in module global namespace)
- gui.mods.mod_tcpserver_optimized — EXPOSES_RUNTIME_INSTANCE → threading._RLock (Instance found in module global namespace)
- gui.mods.mod_tcpserver_optimized — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.mods.mod_tcpserver_optimized — IMPORTS → Queue (Runtime module namespace reference)
- gui.mods.mod_tcpserver_optimized — IMPORTS → codeop (Runtime module namespace reference)
- gui.mods.mod_tcpserver_optimized — IMPORTS → socket (Runtime module namespace reference)
- gui.mods.mod_tcpserver_optimized — IMPORTS → sys (Runtime module namespace reference)
- gui.mods.mod_tcpserver_optimized — IMPORTS → threading (Runtime module namespace reference)
- gui.mods.mod_tcpserver_optimized — IMPORTS → time (Runtime module namespace reference)
- gui.mods.mod_tcpserver_optimized — IMPORTS → traceback (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:01Z | runtime_introspection | Read-only REPL inventory: 49 symbols and 24 relationships.
