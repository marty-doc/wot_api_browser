# UserList runtime API

- Module: UserList
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:18Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### UserList

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "UserList", 
    "collections"
  ]
}

### UserList.UserList

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "_UserList__cast", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "append", 
    "count", 
    "extend", 
    "index", 
    "insert", 
    "pop", 
    "remove", 
    "reverse", 
    "sort"
  ], 
  "bases": [
    "_abcoll.MutableSequence"
  ]
}

### UserList.UserList._UserList__cast

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserList.UserList"
}

### UserList.UserList.append

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserList.UserList"
}

### UserList.UserList.count

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserList.UserList"
}

### UserList.UserList.extend

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserList.UserList"
}

### UserList.UserList.index

- Kind: method
- Signature: (self, item, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserList.UserList"
}

### UserList.UserList.insert

- Kind: method
- Signature: (self, i, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserList.UserList"
}

### UserList.UserList.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserList.UserList"
}

### UserList.UserList.remove

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserList.UserList"
}

### UserList.UserList.reverse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserList.UserList"
}

### UserList.UserList.sort

- Kind: method
- Signature: (self, *args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserList.UserList"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- UserList.UserList — DECLARES_METHOD → UserList.UserList._UserList__cast (Runtime class dictionary)
- UserList.UserList — DECLARES_METHOD → UserList.UserList.append (Runtime class dictionary)
- UserList.UserList — DECLARES_METHOD → UserList.UserList.count (Runtime class dictionary)
- UserList.UserList — DECLARES_METHOD → UserList.UserList.extend (Runtime class dictionary)
- UserList.UserList — DECLARES_METHOD → UserList.UserList.index (Runtime class dictionary)
- UserList.UserList — DECLARES_METHOD → UserList.UserList.insert (Runtime class dictionary)
- UserList.UserList — DECLARES_METHOD → UserList.UserList.pop (Runtime class dictionary)
- UserList.UserList — DECLARES_METHOD → UserList.UserList.remove (Runtime class dictionary)
- UserList.UserList — DECLARES_METHOD → UserList.UserList.reverse (Runtime class dictionary)
- UserList.UserList — DECLARES_METHOD → UserList.UserList.sort (Runtime class dictionary)
- UserList.UserList — INHERITS → _abcoll.MutableSequence (Runtime class __bases__)
- UserList — IMPORTS → collections (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:18Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 12 relationships.
