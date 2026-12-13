# future.builtins.misc runtime API

- Module: future.builtins.misc
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:18Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### future.builtins.misc

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_SENTINEL", 
    "_builtin_pow", 
    "ascii", 
    "chr", 
    "hex", 
    "input", 
    "isinstance", 
    "max", 
    "min", 
    "newint", 
    "next", 
    "oct", 
    "open", 
    "pow", 
    "round", 
    "super", 
    "utils"
  ]
}

### future.builtins.misc._builtin_pow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

pow(x, y[, z]) -> number

With two arguments, equivalent to x**y.  With three arguments,
equivalent to (x**y) % z, but may be more efficient (e.g. for longs).

Attributes JSON:
{
  "callable": true
}

### future.builtins.misc.ascii

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

ascii(object) -> string

Return the same as repr().  In Python 3.x, the repr() result will
contain printable characters unescaped, while the ascii() result
will have such characters backslash-escaped.

Attributes JSON:
{
  "callable": true
}

### future.builtins.misc.chr

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

unichr(i) -> Unicode character

Return a Unicode string of one character with ordinal i; 0 <= i <= 0x10ffff.

Attributes JSON:
{
  "callable": true
}

### future.builtins.misc.hex

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

hex(number) -> string

Return the hexadecimal representation of an integer or long integer.

Attributes JSON:
{
  "callable": true
}

### future.builtins.misc.input

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

raw_input([prompt]) -> string

Read a string from standard input.  The trailing newline is stripped.
If the user hits EOF (Unix: Ctl-D, Windows: Ctl-Z+Return), raise EOFError.
On Unix, GNU readline is used if enabled.  The prompt string, if given,
is printed without a trailing newline before reading.

Attributes JSON:
{
  "callable": true
}

### future.builtins.misc.isinstance

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

isinstance(object, class-or-type-or-tuple) -> bool

Return whether an object is an instance of a class or of a subclass thereof.
With a type as second argument, return whether that is the object's type.
The form using a tuple, isinstance(x, (A, B, ...)), is a shortcut for
isinstance(x, A) or isinstance(x, B) or ... (etc.).

Attributes JSON:
{
  "callable": true
}

### future.builtins.misc.max

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.builtins.misc.min

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.builtins.misc.newint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "from_bytes", 
    "to_bytes"
  ], 
  "bases": [
    "__builtin__.long"
  ]
}

### future.builtins.misc.newint.from_bytes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.misc.newint"
}

### future.builtins.misc.newint.to_bytes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.misc.newint"
}

### future.builtins.misc.next

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.builtins.misc.oct

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

oct(number) -> string

Return the octal representation of an integer or long integer.

Attributes JSON:
{
  "callable": true
}

### future.builtins.misc.open

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Open file and return a stream.  Raise IOError upon failure.

file is either a text or byte string giving the name (and the path
if the file isn't in the current working directory) of the file to
be opened or an integer file descriptor of the file to be
wrapped. (If a file descriptor is given, it is closed when the
returned I/O object is closed, unless closefd is set to False.)

mode is an optional string that specifies the mode in which the file
is opened. It defaults to 'r' which means open for reading in text
mode.  Other common values are 'w' for writing (truncating the file if
it already exists), and 'a' for appending (which on some Unix systems,
means that all writes append to the end of the file regardless of the
current seek position). In text mode, if encoding is not specified the
encoding used is platform dependent. (For reading and writing raw
bytes use binary mode and leave encoding unspecified.) The available
modes are:

========= ===============================================================
Character Meaning
--------- ---------------------------------------------------------------
'r'       open for reading (default)
'w'       open for writing, truncating the file first
'a'       open for writing, appending to the end of the file if it exists
'b'       binary mode
't'       text mode (default)
'+'       open a disk file for updating (reading and writing)
'U'       universal newline mode (for backwards compatibility; unneeded
          for new code)
========= ===============================================================

The default mode is 'rt' (open for reading text). For binary random
access, the mode 'w+b' opens and truncates the file to 0 bytes, while
'r+b' opens the file without truncation.

Python distinguishes between files opened in binary and text modes,
even when the underlying operating system doesn't. Files opened in
binary mode (appending 'b' to the mode argument) return contents as
bytes objects without any decoding. In text mode (the 

Attributes JSON:
{
  "callable": true
}

### future.builtins.misc.pow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.builtins.misc.round

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.builtins.misc.super

- Kind: function
- Signature: (typ=<object object at 0x0000000044E7ABB0>, type_or_obj=<object object at 0x0000000044E7ABB0>, framedepth=1)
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

- future.builtins.misc.newint — DECLARES_METHOD → future.builtins.misc.newint.from_bytes (Runtime class dictionary)
- future.builtins.misc.newint — DECLARES_METHOD → future.builtins.misc.newint.to_bytes (Runtime class dictionary)
- future.builtins.misc.newint — INHERITS → __builtin__.long (Runtime class __bases__)
- future.builtins.misc — IMPORTS → future.utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:38Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 4 relationships.
- 2026-12-13T12:18:18Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 4 relationships.
