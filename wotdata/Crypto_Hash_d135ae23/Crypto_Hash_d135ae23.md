# Crypto.Hash runtime API

- Module: Crypto.Hash
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:00Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### Crypto.Hash

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BytesIO", 
    "CMAC", 
    "HMAC", 
    "SHA1", 
    "_new_funcs", 
    "b", 
    "bchr", 
    "bord", 
    "bstr", 
    "new", 
    "sys", 
    "tobytes", 
    "tostr"
  ]
}

### Crypto.Hash.BytesIO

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

### Crypto.Hash.BytesIO.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.BytesIO"
}

### Crypto.Hash.BytesIO.flush

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.BytesIO"
}

### Crypto.Hash.BytesIO.getvalue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.BytesIO"
}

### Crypto.Hash.BytesIO.isatty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.BytesIO"
}

### Crypto.Hash.BytesIO.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.BytesIO"
}

### Crypto.Hash.BytesIO.read

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.BytesIO"
}

### Crypto.Hash.BytesIO.readline

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.BytesIO"
}

### Crypto.Hash.BytesIO.readlines

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.BytesIO"
}

### Crypto.Hash.BytesIO.seek

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.BytesIO"
}

### Crypto.Hash.BytesIO.tell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.BytesIO"
}

### Crypto.Hash.BytesIO.truncate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.BytesIO"
}

### Crypto.Hash.BytesIO.write

- Kind: method
- Signature: (self, s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.BytesIO"
}

### Crypto.Hash.BytesIO.writelines

- Kind: method
- Signature: (self, iterable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Hash.BytesIO"
}

### Crypto.Hash.b

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Hash.bchr

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Hash.bord

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Hash.bstr

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Hash.new

- Kind: function
- Signature: (algo, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Hash.tobytes

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Hash.tostr

- Kind: function
- Signature: (bs)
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

- Crypto.Hash.BytesIO — DECLARES_METHOD → Crypto.Hash.BytesIO.close (Runtime class dictionary)
- Crypto.Hash.BytesIO — DECLARES_METHOD → Crypto.Hash.BytesIO.flush (Runtime class dictionary)
- Crypto.Hash.BytesIO — DECLARES_METHOD → Crypto.Hash.BytesIO.getvalue (Runtime class dictionary)
- Crypto.Hash.BytesIO — DECLARES_METHOD → Crypto.Hash.BytesIO.isatty (Runtime class dictionary)
- Crypto.Hash.BytesIO — DECLARES_METHOD → Crypto.Hash.BytesIO.next (Runtime class dictionary)
- Crypto.Hash.BytesIO — DECLARES_METHOD → Crypto.Hash.BytesIO.read (Runtime class dictionary)
- Crypto.Hash.BytesIO — DECLARES_METHOD → Crypto.Hash.BytesIO.readline (Runtime class dictionary)
- Crypto.Hash.BytesIO — DECLARES_METHOD → Crypto.Hash.BytesIO.readlines (Runtime class dictionary)
- Crypto.Hash.BytesIO — DECLARES_METHOD → Crypto.Hash.BytesIO.seek (Runtime class dictionary)
- Crypto.Hash.BytesIO — DECLARES_METHOD → Crypto.Hash.BytesIO.tell (Runtime class dictionary)
- Crypto.Hash.BytesIO — DECLARES_METHOD → Crypto.Hash.BytesIO.truncate (Runtime class dictionary)
- Crypto.Hash.BytesIO — DECLARES_METHOD → Crypto.Hash.BytesIO.write (Runtime class dictionary)
- Crypto.Hash.BytesIO — DECLARES_METHOD → Crypto.Hash.BytesIO.writelines (Runtime class dictionary)
- Crypto.Hash — IMPORTS → Crypto.Hash.CMAC (Runtime module namespace reference)
- Crypto.Hash — IMPORTS → Crypto.Hash.HMAC (Runtime module namespace reference)
- Crypto.Hash — IMPORTS → Crypto.Hash.SHA1 (Runtime module namespace reference)
- Crypto.Hash — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:00Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 17 relationships.
