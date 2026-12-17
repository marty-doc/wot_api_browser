# msvcrt runtime API

- Module: msvcrt
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:08:13Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### msvcrt

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "LK_LOCK", 
    "LK_NBLCK", 
    "LK_NBRLCK", 
    "LK_RLCK", 
    "LK_UNLCK", 
    "get_osfhandle", 
    "getch", 
    "getche", 
    "heapmin", 
    "kbhit", 
    "locking", 
    "open_osfhandle", 
    "putch", 
    "setmode", 
    "ungetch"
  ]
}

### msvcrt.LK_LOCK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### msvcrt.LK_NBLCK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### msvcrt.LK_NBRLCK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### msvcrt.LK_RLCK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### msvcrt.LK_UNLCK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### msvcrt.get_osfhandle

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

get_osfhandle(fd) -> file handle

Return the file handle for the file descriptor fd. Raises IOError
if fd is not recognized.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "get_osfhandle(fd) -> file handle\n\nReturn the file handle for the file descriptor fd. Raises IOError\nif fd is not recognized.", 
    "kind": "native_callable"
  }
}

### msvcrt.getch

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getch() -> key character

Read a keypress and return the resulting character. Nothing is echoed to
the console. This call will block if a keypress is not already
available, but will not wait for Enter to be pressed. If the pressed key
was a special function key, this will return '\000' or '\xe0'; the next
call will return the keycode. The Control-C keypress cannot be read with
this function.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getch() -> key character\n\nRead a keypress and return the resulting character. Nothing is echoed to\nthe console. This call will block if a keypress is not already\navailable, but will not wait for Enter to be pressed. If the pressed key\nwas a special function key, this will return '\\000' or '\\xe0'; the next\ncall will return the keycode. The Control-C keypress cannot be read with\nthis function.", 
    "kind": "native_callable"
  }
}

### msvcrt.getche

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getche() -> key character

Similar to getch(), but the keypress will be echoed if it represents
a printable character.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getche() -> key character\n\nSimilar to getch(), but the keypress will be echoed if it represents\na printable character.", 
    "kind": "native_callable"
  }
}

### msvcrt.heapmin

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

heapmin() -> None

Force the malloc() heap to clean itself up and return unused blocks
to the operating system. On failure, this raises IOError.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "heapmin() -> None\n\nForce the malloc() heap to clean itself up and return unused blocks\nto the operating system. On failure, this raises IOError.", 
    "kind": "native_callable"
  }
}

### msvcrt.kbhit

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

kbhit() -> bool

Return true if a keypress is waiting to be read.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "kbhit() -> bool\n\nReturn true if a keypress is waiting to be read.", 
    "kind": "native_callable"
  }
}

### msvcrt.locking

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

locking(fd, mode, nbytes) -> None

Lock part of a file based on file descriptor fd from the C runtime.
Raises IOError on failure. The locked region of the file extends from
the current file position for nbytes bytes, and may continue beyond
the end of the file. mode must be one of the LK_* constants listed
below. Multiple regions in a file may be locked at the same time, but
may not overlap. Adjacent regions are not merged; they must be unlocked
individually.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "locking(fd, mode, nbytes) -> None\n\nLock part of a file based on file descriptor fd from the C runtime.\nRaises IOError on failure. The locked region of the file extends from\nthe current file position for nbytes bytes, and may continue beyond\nthe end of the file. mode must be one of the LK_* constants listed\nbelow. Multiple regions in a file may be locked at the same time, but\nmay not overlap. Adjacent regions are not merged; they must be unlocked\nindividually.", 
    "kind": "native_callable"
  }
}

### msvcrt.open_osfhandle

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

open_osfhandle(handle, flags) -> file descriptor

Create a C runtime file descriptor from the file handle handle. The
flags parameter should be a bitwise OR of os.O_APPEND, os.O_RDONLY,
and os.O_TEXT. The returned file descriptor may be used as a parameter
to os.fdopen() to create a file object.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "open_osfhandle(handle, flags) -> file descriptor\n\nCreate a C runtime file descriptor from the file handle handle. The\nflags parameter should be a bitwise OR of os.O_APPEND, os.O_RDONLY,\nand os.O_TEXT. The returned file descriptor may be used as a parameter\nto os.fdopen() to create a file object.", 
    "kind": "native_callable"
  }
}

### msvcrt.putch

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

putch(char) -> None

Print the character char to the console without buffering.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "putch(char) -> None\n\nPrint the character char to the console without buffering.", 
    "kind": "native_callable"
  }
}

### msvcrt.setmode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setmode(fd, mode) -> Previous mode

Set the line-end translation mode for the file descriptor fd. To set
it to text mode, flags should be os.O_TEXT; for binary, it should be
os.O_BINARY.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setmode(fd, mode) -> Previous mode\n\nSet the line-end translation mode for the file descriptor fd. To set\nit to text mode, flags should be os.O_TEXT; for binary, it should be\nos.O_BINARY.", 
    "kind": "native_callable"
  }
}

### msvcrt.ungetch

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

ungetch(char) -> None

Cause the character char to be "pushed back" into the console buffer;
it will be the next character read by getch() or getche().

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "ungetch(char) -> None\n\nCause the character char to be \"pushed back\" into the console buffer;\nit will be the next character read by getch() or getche().", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:08:13Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 0 relationships.
