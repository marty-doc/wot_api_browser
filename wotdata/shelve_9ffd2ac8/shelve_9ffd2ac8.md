# shelve runtime API

- Module: shelve
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:56Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### shelve

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BsdDbShelf", 
    "DbfilenameShelf", 
    "Pickler", 
    "Shelf", 
    "StringIO", 
    "Unpickler", 
    "UserDict", 
    "_ClosedDict", 
    "open"
  ]
}

### shelve.BsdDbShelf

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "first", 
    "last", 
    "next", 
    "previous", 
    "set_location"
  ], 
  "bases": [
    "shelve.Shelf"
  ]
}

### shelve.BsdDbShelf.first

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shelve.BsdDbShelf"
}

### shelve.BsdDbShelf.last

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shelve.BsdDbShelf"
}

### shelve.BsdDbShelf.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shelve.BsdDbShelf"
}

### shelve.BsdDbShelf.previous

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shelve.BsdDbShelf"
}

### shelve.BsdDbShelf.set_location

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shelve.BsdDbShelf"
}

### shelve.DbfilenameShelf

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "shelve.Shelf"
  ]
}

### shelve.Pickler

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
  "callable": true
}

### shelve.Shelf

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "close", 
    "get", 
    "has_key", 
    "keys", 
    "sync"
  ], 
  "bases": [
    "UserDict.DictMixin"
  ]
}

### shelve.Shelf.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shelve.Shelf"
}

### shelve.Shelf.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shelve.Shelf"
}

### shelve.Shelf.has_key

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shelve.Shelf"
}

### shelve.Shelf.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shelve.Shelf"
}

### shelve.Shelf.sync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shelve.Shelf"
}

### shelve.StringIO

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

StringIO([s]) -- Return a StringIO-like stream for reading or writing

Attributes JSON:
{
  "callable": true
}

### shelve.Unpickler

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Unpickler(file) -- Create an unpickler.

Attributes JSON:
{
  "callable": true
}

### shelve._ClosedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "closed", 
    "keys"
  ], 
  "bases": [
    "UserDict.DictMixin"
  ]
}

### shelve._ClosedDict.closed

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shelve._ClosedDict"
}

### shelve._ClosedDict.keys

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shelve._ClosedDict"
}

### shelve.open

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- shelve.BsdDbShelf — DECLARES_METHOD → shelve.BsdDbShelf.first (Runtime class dictionary)
- shelve.BsdDbShelf — DECLARES_METHOD → shelve.BsdDbShelf.last (Runtime class dictionary)
- shelve.BsdDbShelf — DECLARES_METHOD → shelve.BsdDbShelf.next (Runtime class dictionary)
- shelve.BsdDbShelf — DECLARES_METHOD → shelve.BsdDbShelf.previous (Runtime class dictionary)
- shelve.BsdDbShelf — DECLARES_METHOD → shelve.BsdDbShelf.set_location (Runtime class dictionary)
- shelve.BsdDbShelf — INHERITS → shelve.Shelf (Runtime class __bases__)
- shelve.DbfilenameShelf — INHERITS → shelve.Shelf (Runtime class __bases__)
- shelve.Shelf — DECLARES_METHOD → shelve.Shelf.close (Runtime class dictionary)
- shelve.Shelf — DECLARES_METHOD → shelve.Shelf.get (Runtime class dictionary)
- shelve.Shelf — DECLARES_METHOD → shelve.Shelf.has_key (Runtime class dictionary)
- shelve.Shelf — DECLARES_METHOD → shelve.Shelf.keys (Runtime class dictionary)
- shelve.Shelf — DECLARES_METHOD → shelve.Shelf.sync (Runtime class dictionary)
- shelve.Shelf — INHERITS → UserDict.DictMixin (Runtime class __bases__)
- shelve._ClosedDict — DECLARES_METHOD → shelve._ClosedDict.closed (Runtime class dictionary)
- shelve._ClosedDict — DECLARES_METHOD → shelve._ClosedDict.keys (Runtime class dictionary)
- shelve._ClosedDict — INHERITS → UserDict.DictMixin (Runtime class __bases__)
- shelve — IMPORTS → UserDict (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:56Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 17 relationships.
