# cPickle runtime API

- Module: cPickle
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:46Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### cPickle

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

C implementation and optimization of the Python pickle module.

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BadPickleGet", 
    "HIGHEST_PROTOCOL", 
    "PickleError", 
    "Pickler", 
    "PicklingError", 
    "UnpickleableError", 
    "Unpickler", 
    "UnpicklingError", 
    "compatible_formats", 
    "dump", 
    "dumps", 
    "format_version", 
    "load", 
    "loads"
  ]
}

### cPickle.BadPickleGet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "cPickle.UnpicklingError"
  ]
}

### cPickle.HIGHEST_PROTOCOL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### cPickle.PickleError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### cPickle.Pickler

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Pickler(file, protocol=0) -- Create a pickler.

This takes a file-like object for writing a pickle data stream.
The optional proto argument tells the pickler to use the given
protocol; supported protocols are 0, 1, 2.  The default
protocol is 0, to be backwards compatible.  (Protocol 0 is the
only protocol that can be written to a file opened in text
mode and read back successfully.  When using a protocol higher
than 0, make sure the file is opened in binary mode, both when
pickling and unpickling.)

Protocol 1 is more efficient than protocol 0; protocol 2 is
more efficient than protocol 1.

Specifying a negative protocol version selects the highest
protocol version supported.  The higher the protocol used, the
more recent the version of Python needed to read the pickle
produced.

The file parameter must have a write() method that accepts a single
string argument.  It can thus be an open file object, a StringIO
object, or any other custom object that meets this interface.


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "Pickler(file, protocol=0) -- Create a pickler.\n\nThis takes a file-like object for writing a pickle data stream.\nThe optional proto argument tells the pickler to use the given\nprotocol; supported protocols are 0, 1, 2.  The default\nprotocol is 0, to be backwards compatible.  (Protocol 0 is the\nonly protocol that can be written to a file opened in text\nmode and read back successfully.  When using a protocol higher\nthan 0, make sure the file is opened in binary mode, both when\npickling and unpickling.)\n\nProtocol 1 is more efficient than protocol 0; protocol 2 is\nmore efficient than protocol 1.\n\nSpecifying a negative protocol version selects the highest\nprotocol version supported.  The higher the protocol used, the\nmore recent the version of Python needed to read the pickle\nproduced.\n\nThe file parameter must have a write() method that accepts a single\nstring argument.  It can thus be an open file object, a StringIO\nobject, or any other custom object that meets this interface.\n", 
    "kind": "native_callable"
  }
}

### cPickle.PicklingError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "cPickle.PickleError"
  ]
}

### cPickle.UnpickleableError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "cPickle.PicklingError"
  ]
}

### cPickle.Unpickler

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Unpickler(file) -- Create an unpickler.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "Unpickler(file) -- Create an unpickler.", 
    "kind": "native_callable"
  }
}

### cPickle.UnpicklingError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "cPickle.PickleError"
  ]
}

### cPickle.dump

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

dump(obj, file, protocol=0) -- Write an object in pickle format to the given file.

See the Pickler docstring for the meaning of optional argument proto.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "dump(obj, file, protocol=0) -- Write an object in pickle format to the given file.\n\nSee the Pickler docstring for the meaning of optional argument proto.", 
    "kind": "native_callable"
  }
}

### cPickle.dumps

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

dumps(obj, protocol=0) -- Return a string containing an object in pickle format.

See the Pickler docstring for the meaning of optional argument proto.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "dumps(obj, protocol=0) -- Return a string containing an object in pickle format.\n\nSee the Pickler docstring for the meaning of optional argument proto.", 
    "kind": "native_callable"
  }
}

### cPickle.format_version

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### cPickle.load

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

load(file) -- Load a pickle from the given file

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "load(file) -- Load a pickle from the given file", 
    "kind": "native_callable"
  }
}

### cPickle.loads

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

loads(string) -- Load a pickle from the given string

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "loads(string) -- Load a pickle from the given string", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- cPickle.BadPickleGet — INHERITS → cPickle.UnpicklingError (Runtime class __bases__)
- cPickle.PickleError — INHERITS → exceptions.Exception (Runtime class __bases__)
- cPickle.PicklingError — INHERITS → cPickle.PickleError (Runtime class __bases__)
- cPickle.UnpickleableError — INHERITS → cPickle.PicklingError (Runtime class __bases__)
- cPickle.UnpicklingError — INHERITS → cPickle.PickleError (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:46Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 5 relationships.
