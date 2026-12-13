# StringIO runtime API

- Module: StringIO
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:13:21Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### StringIO

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "EINVAL", 
    "StringIO", 
    "_complain_ifclosed", 
    "test"
  ]
}

### StringIO.EINVAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### StringIO.StringIO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "close", 
    "flush", 
    "getvalue", 
    "isatty", 
    "next", 
    "read", 
    "readline", 
    "readlines", 
    "seek", 
    "tell", 
    "truncate", 
    "write", 
    "writelines"
  ], 
  "bases": []
}

### StringIO.StringIO.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StringIO.StringIO"
}

### StringIO.StringIO.flush

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StringIO.StringIO"
}

### StringIO.StringIO.getvalue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StringIO.StringIO"
}

### StringIO.StringIO.isatty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StringIO.StringIO"
}

### StringIO.StringIO.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StringIO.StringIO"
}

### StringIO.StringIO.read

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StringIO.StringIO"
}

### StringIO.StringIO.readline

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StringIO.StringIO"
}

### StringIO.StringIO.readlines

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StringIO.StringIO"
}

### StringIO.StringIO.seek

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StringIO.StringIO"
}

### StringIO.StringIO.tell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StringIO.StringIO"
}

### StringIO.StringIO.truncate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StringIO.StringIO"
}

### StringIO.StringIO.write

- Kind: method
- Signature: (self, s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StringIO.StringIO"
}

### StringIO.StringIO.writelines

- Kind: method
- Signature: (self, iterable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StringIO.StringIO"
}

### StringIO._complain_ifclosed

- Kind: function
- Signature: (closed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### StringIO.test

- Kind: function
- Signature: ()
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

- StringIO.StringIO — DECLARES_METHOD → StringIO.StringIO.close (Runtime class dictionary)
- StringIO.StringIO — DECLARES_METHOD → StringIO.StringIO.flush (Runtime class dictionary)
- StringIO.StringIO — DECLARES_METHOD → StringIO.StringIO.getvalue (Runtime class dictionary)
- StringIO.StringIO — DECLARES_METHOD → StringIO.StringIO.isatty (Runtime class dictionary)
- StringIO.StringIO — DECLARES_METHOD → StringIO.StringIO.next (Runtime class dictionary)
- StringIO.StringIO — DECLARES_METHOD → StringIO.StringIO.read (Runtime class dictionary)
- StringIO.StringIO — DECLARES_METHOD → StringIO.StringIO.readline (Runtime class dictionary)
- StringIO.StringIO — DECLARES_METHOD → StringIO.StringIO.readlines (Runtime class dictionary)
- StringIO.StringIO — DECLARES_METHOD → StringIO.StringIO.seek (Runtime class dictionary)
- StringIO.StringIO — DECLARES_METHOD → StringIO.StringIO.tell (Runtime class dictionary)
- StringIO.StringIO — DECLARES_METHOD → StringIO.StringIO.truncate (Runtime class dictionary)
- StringIO.StringIO — DECLARES_METHOD → StringIO.StringIO.write (Runtime class dictionary)
- StringIO.StringIO — DECLARES_METHOD → StringIO.StringIO.writelines (Runtime class dictionary)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:36:50Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 13 relationships.
