# future.moves.pickle runtime API

- Module: future.moves.pickle
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:33Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### future.moves.pickle

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BadPickleGet", 
    "HIGHEST_PROTOCOL", 
    "PY3", 
    "PickleError", 
    "Pickler", 
    "PicklingError", 
    "UnpickleableError", 
    "Unpickler", 
    "UnpicklingError", 
    "absolute_import", 
    "compatible_formats", 
    "dump", 
    "dumps", 
    "format_version", 
    "load", 
    "loads"
  ]
}

### future.moves.pickle.BadPickleGet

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

### future.moves.pickle.HIGHEST_PROTOCOL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### future.moves.pickle.PY3

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### future.moves.pickle.PickleError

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

### future.moves.pickle.Pickler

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

### future.moves.pickle.PicklingError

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

### future.moves.pickle.UnpickleableError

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

### future.moves.pickle.Unpickler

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

### future.moves.pickle.UnpicklingError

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

### future.moves.pickle.dump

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

### future.moves.pickle.dumps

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

### future.moves.pickle.format_version

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### future.moves.pickle.load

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

### future.moves.pickle.loads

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

- future.moves.pickle.BadPickleGet — INHERITS → cPickle.UnpicklingError (Runtime class __bases__)
- future.moves.pickle.PickleError — INHERITS → exceptions.Exception (Runtime class __bases__)
- future.moves.pickle.PicklingError — INHERITS → cPickle.PickleError (Runtime class __bases__)
- future.moves.pickle.UnpickleableError — INHERITS → cPickle.PicklingError (Runtime class __bases__)
- future.moves.pickle.UnpicklingError — INHERITS → cPickle.PickleError (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:33Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 5 relationships.
