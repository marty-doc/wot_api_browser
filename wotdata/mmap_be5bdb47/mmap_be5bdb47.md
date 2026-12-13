# mmap runtime API

- Module: mmap
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:39Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### mmap

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ACCESS_COPY", 
    "ACCESS_READ", 
    "ACCESS_WRITE", 
    "ALLOCATIONGRANULARITY", 
    "PAGESIZE", 
    "error", 
    "mmap"
  ]
}

### mmap.ACCESS_COPY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### mmap.ACCESS_READ

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### mmap.ACCESS_WRITE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### mmap.ALLOCATIONGRANULARITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### mmap.PAGESIZE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### mmap.error

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.EnvironmentError"
  ]
}

### mmap.mmap

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Windows: mmap(fileno, length[, tagname[, access[, offset]]])

Maps length bytes from the file specified by the file handle fileno,
and returns a mmap object.  If length is larger than the current size
of the file, the file is extended to contain length bytes.  If length
is 0, the maximum length of the map is the current size of the file,
except that if the file is empty Windows raises an exception (you cannot
create an empty mapping on Windows).

Unix: mmap(fileno, length[, flags[, prot[, access[, offset]]]])

Maps length bytes from the file specified by the file descriptor fileno,
and returns a mmap object.  If length is 0, the maximum length of the map
will be the current size of the file when mmap is called.
flags specifies the nature of the mapping. MAP_PRIVATE creates a
private copy-on-write mapping, so changes to the contents of the mmap
object will be private to this process, and MAP_SHARED creates a mapping
that's shared with all other processes mapping the same areas of the file.
The default value is MAP_SHARED.

To map anonymous memory, pass -1 as the fileno (both versions).

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "close", 
    "find", 
    "flush", 
    "move", 
    "read", 
    "read_byte", 
    "readline", 
    "resize", 
    "rfind", 
    "seek", 
    "size", 
    "tell", 
    "write", 
    "write_byte"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- mmap.error — INHERITS → exceptions.EnvironmentError (Runtime class __bases__)
- mmap.mmap — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:39Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 2 relationships.
