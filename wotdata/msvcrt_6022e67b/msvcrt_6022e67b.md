# msvcrt runtime API

- Module: msvcrt
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:39Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### msvcrt

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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
  "callable": true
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
  "callable": true
}

### msvcrt.getche

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getche() -> key character

Similar to getch(), but the keypress will be echoed if it represents
a printable character.

Attributes JSON:
{
  "callable": true
}

### msvcrt.heapmin

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

heapmin() -> None

Force the malloc() heap to clean itself up and return unused blocks
to the operating system. On failure, this raises IOError.

Attributes JSON:
{
  "callable": true
}

### msvcrt.kbhit

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

kbhit() -> bool

Return true if a keypress is waiting to be read.

Attributes JSON:
{
  "callable": true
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
  "callable": true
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
  "callable": true
}

### msvcrt.putch

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

putch(char) -> None

Print the character char to the console without buffering.

Attributes JSON:
{
  "callable": true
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
  "callable": true
}

### msvcrt.ungetch

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

ungetch(char) -> None

Cause the character char to be "pushed back" into the console buffer;
it will be the next character read by getch() or getche().

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:39Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 0 relationships.
