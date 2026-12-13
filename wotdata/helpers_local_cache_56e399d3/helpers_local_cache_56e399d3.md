# helpers.local_cache runtime API

- Module: helpers.local_cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:19Z
- Symbols: 90
- Resources: 0

## Runtime symbols

### helpers.local_cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "BigWorld", 
    "CacheIO", 
    "CryptIO", 
    "Event", 
    "FileLocalCache", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "Lock", 
    "PickleIO", 
    "RedirectIO", 
    "ShelfLocalCache", 
    "SoftException", 
    "Thread", 
    "Tuple", 
    "ZipIO", 
    "_AsyncIO", 
    "_FileIO", 
    "_ShelveIO", 
    "_ioMutexes", 
    "_open_file", 
    "_readWorker", 
    "_writeWorker", 
    "absolute_import", 
    "base64compat", 
    "basestring", 
    "contextmanager", 
    "defaultdict", 
    "makeFileLocalCachePath", 
    "open", 
    "os", 
    "pickle", 
    "shelve", 
    "unicode_from_utf8", 
    "zlib"
  ]
}

### helpers.local_cache.CacheIO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "clear", 
    "read", 
    "write"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.local_cache.CacheIO.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.CacheIO"
}

### helpers.local_cache.CacheIO.read

- Kind: method
- Signature: (self, src)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.CacheIO"
}

### helpers.local_cache.CacheIO.write

- Kind: method
- Signature: (self, dst)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.CacheIO"
}

### helpers.local_cache.CryptIO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_doRead", 
    "_doWrite"
  ], 
  "bases": [
    "helpers.local_cache.RedirectIO"
  ]
}

### helpers.local_cache.CryptIO._doRead

- Kind: method
- Signature: (self, src)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.CryptIO"
}

### helpers.local_cache.CryptIO._doWrite

- Kind: method
- Signature: (self, dst)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.CryptIO"
}

### helpers.local_cache.FileLocalCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_FileLocalCache__internal", 
    "_buildLocalCachePath", 
    "_getCache", 
    "_io", 
    "_ioEnabled", 
    "_onRead", 
    "_setCache", 
    "clear", 
    "onRead", 
    "read", 
    "write"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.local_cache.FileLocalCache._buildLocalCachePath

- Kind: method
- Signature: (self, space, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.FileLocalCache"
}

### helpers.local_cache.FileLocalCache._getCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.FileLocalCache"
}

### helpers.local_cache.FileLocalCache._onRead

- Kind: method
- Signature: (self, src)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.FileLocalCache"
}

### helpers.local_cache.FileLocalCache._setCache

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.FileLocalCache"
}

### helpers.local_cache.FileLocalCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.FileLocalCache"
}

### helpers.local_cache.FileLocalCache.read

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.FileLocalCache"
}

### helpers.local_cache.FileLocalCache.write

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.FileLocalCache"
}

### helpers.local_cache.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.local_cache.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.local_cache.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.local_cache.Lock

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

allocate_lock() -> lock object
(allocate() is an obsolete synonym)

Create a new lock object.  See help(LockType) for information about locks.

Attributes JSON:
{
  "callable": true
}

### helpers.local_cache.PickleIO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_doRead", 
    "_doWrite"
  ], 
  "bases": [
    "helpers.local_cache.RedirectIO"
  ]
}

### helpers.local_cache.PickleIO._doRead

- Kind: method
- Signature: (self, src)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.PickleIO"
}

### helpers.local_cache.PickleIO._doWrite

- Kind: method
- Signature: (self, dst)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.PickleIO"
}

### helpers.local_cache.RedirectIO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_doRead", 
    "_doWrite", 
    "clear", 
    "read", 
    "write"
  ], 
  "bases": [
    "helpers.local_cache.CacheIO"
  ]
}

### helpers.local_cache.RedirectIO._doRead

- Kind: method
- Signature: (self, src)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.RedirectIO"
}

### helpers.local_cache.RedirectIO._doWrite

- Kind: method
- Signature: (self, dst)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.RedirectIO"
}

### helpers.local_cache.RedirectIO.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.RedirectIO"
}

### helpers.local_cache.RedirectIO.read

- Kind: method
- Signature: (self, src)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.RedirectIO"
}

### helpers.local_cache.RedirectIO.write

- Kind: method
- Signature: (self, dst)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.RedirectIO"
}

### helpers.local_cache.ShelfLocalCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_ShelfLocalCache__clearFlushCb", 
    "_ShelfLocalCache__doFlush", 
    "_ShelfLocalCache__flushCbID", 
    "_ShelfLocalCache__loadFlushCb", 
    "_autoflush", 
    "_cache", 
    "_doRead", 
    "_doWrite", 
    "_io", 
    "_onRead", 
    "clear", 
    "onRead", 
    "read", 
    "write"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.local_cache.ShelfLocalCache._ShelfLocalCache__clearFlushCb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.ShelfLocalCache"
}

### helpers.local_cache.ShelfLocalCache._ShelfLocalCache__doFlush

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.ShelfLocalCache"
}

### helpers.local_cache.ShelfLocalCache._ShelfLocalCache__loadFlushCb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.ShelfLocalCache"
}

### helpers.local_cache.ShelfLocalCache._doRead

- Kind: method
- Signature: (self, src)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.ShelfLocalCache"
}

### helpers.local_cache.ShelfLocalCache._doWrite

- Kind: method
- Signature: (self, dst)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.ShelfLocalCache"
}

### helpers.local_cache.ShelfLocalCache._onRead

- Kind: method
- Signature: (self, src)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.ShelfLocalCache"
}

### helpers.local_cache.ShelfLocalCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.ShelfLocalCache"
}

### helpers.local_cache.ShelfLocalCache.read

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.ShelfLocalCache"
}

### helpers.local_cache.ShelfLocalCache.write

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.ShelfLocalCache"
}

### helpers.local_cache.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### helpers.local_cache.Thread

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_Thread__bootstrap", 
    "_Thread__bootstrap_inner", 
    "_Thread__delete", 
    "_Thread__exc_clear", 
    "_Thread__exc_info", 
    "_Thread__initialized", 
    "_Thread__stop", 
    "_block", 
    "_reset_internal_locks", 
    "_set_daemon", 
    "_set_ident", 
    "daemon", 
    "getName", 
    "ident", 
    "isAlive", 
    "isDaemon", 
    "is_alive", 
    "join", 
    "name", 
    "run", 
    "setDaemon", 
    "setName", 
    "start"
  ], 
  "bases": [
    "threading._Verbose"
  ]
}

### helpers.local_cache.Thread._Thread__bootstrap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.Thread"
}

### helpers.local_cache.Thread._Thread__bootstrap_inner

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.Thread"
}

### helpers.local_cache.Thread._Thread__delete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.Thread"
}

### helpers.local_cache.Thread._Thread__exc_clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

exc_clear() -> None

Clear global information on the current exception.  Subsequent calls to
exc_info() will return (None,None,None) until another exception is raised
in the current thread or the execution stack returns to a frame where
another exception is being handled.

Attributes JSON:
{
  "owner_class": "helpers.local_cache.Thread"
}

### helpers.local_cache.Thread._Thread__exc_info

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

exc_info() -> (type, value, traceback)

Return information about the most recent exception caught by an except
clause in the current stack frame or in an older stack frame.

Attributes JSON:
{
  "owner_class": "helpers.local_cache.Thread"
}

### helpers.local_cache.Thread._Thread__stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.Thread"
}

### helpers.local_cache.Thread._block

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.local_cache.Thread"
}

### helpers.local_cache.Thread._reset_internal_locks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.Thread"
}

### helpers.local_cache.Thread._set_daemon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.Thread"
}

### helpers.local_cache.Thread._set_ident

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.Thread"
}

### helpers.local_cache.Thread.daemon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "helpers.local_cache.Thread"
}

### helpers.local_cache.Thread.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.Thread"
}

### helpers.local_cache.Thread.ident

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.local_cache.Thread"
}

### helpers.local_cache.Thread.isAlive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.Thread"
}

### helpers.local_cache.Thread.isDaemon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.Thread"
}

### helpers.local_cache.Thread.is_alive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.Thread"
}

### helpers.local_cache.Thread.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.Thread"
}

### helpers.local_cache.Thread.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "helpers.local_cache.Thread"
}

### helpers.local_cache.Thread.run

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.Thread"
}

### helpers.local_cache.Thread.setDaemon

- Kind: method
- Signature: (self, daemonic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.Thread"
}

### helpers.local_cache.Thread.setName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.Thread"
}

### helpers.local_cache.Thread.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.Thread"
}

### helpers.local_cache.Tuple

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### helpers.local_cache.ZipIO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_doRead", 
    "_doWrite"
  ], 
  "bases": [
    "helpers.local_cache.RedirectIO"
  ]
}

### helpers.local_cache.ZipIO._doRead

- Kind: method
- Signature: (self, src)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.ZipIO"
}

### helpers.local_cache.ZipIO._doWrite

- Kind: method
- Signature: (self, dst)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache.ZipIO"
}

### helpers.local_cache._AsyncIO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_doRead", 
    "_doWrite", 
    "clear", 
    "read", 
    "write"
  ], 
  "bases": [
    "helpers.local_cache.RedirectIO"
  ]
}

### helpers.local_cache._AsyncIO._doRead

- Kind: method
- Signature: (self, src)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache._AsyncIO"
}

### helpers.local_cache._AsyncIO._doWrite

- Kind: method
- Signature: (self, dst)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache._AsyncIO"
}

### helpers.local_cache._AsyncIO.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache._AsyncIO"
}

### helpers.local_cache._AsyncIO.read

- Kind: method
- Signature: (self, src)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache._AsyncIO"
}

### helpers.local_cache._AsyncIO.write

- Kind: method
- Signature: (self, dst)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache._AsyncIO"
}

### helpers.local_cache._FileIO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_FileIO__internal", 
    "_doRead", 
    "_doWrite"
  ], 
  "bases": [
    "helpers.local_cache.RedirectIO"
  ]
}

### helpers.local_cache._FileIO._doRead

- Kind: method
- Signature: (self, src)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache._FileIO"
}

### helpers.local_cache._FileIO._doWrite

- Kind: method
- Signature: (self, dst)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache._FileIO"
}

### helpers.local_cache._ShelveIO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_doRead", 
    "_doWrite", 
    "clear", 
    "write"
  ], 
  "bases": [
    "helpers.local_cache.RedirectIO"
  ]
}

### helpers.local_cache._ShelveIO._doRead

- Kind: method
- Signature: (self, src)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache._ShelveIO"
}

### helpers.local_cache._ShelveIO._doWrite

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache._ShelveIO"
}

### helpers.local_cache._ShelveIO.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache._ShelveIO"
}

### helpers.local_cache._ShelveIO.write

- Kind: method
- Signature: (self, dst)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.local_cache._ShelveIO"
}

### helpers.local_cache._open_file

- Kind: function
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.local_cache._readWorker

- Kind: function
- Signature: (uniqueID, io, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.local_cache._writeWorker

- Kind: function
- Signature: (uniqueID, io, dst)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.local_cache.basestring

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Type basestring cannot be instantiated; it is the base for str and unicode.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.local_cache.contextmanager

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.local_cache.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### helpers.local_cache.makeFileLocalCachePath

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.local_cache.open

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

### helpers.local_cache.unicode_from_utf8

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

- helpers.local_cache.CacheIO — DECLARES_METHOD → helpers.local_cache.CacheIO.clear (Runtime class dictionary)
- helpers.local_cache.CacheIO — DECLARES_METHOD → helpers.local_cache.CacheIO.read (Runtime class dictionary)
- helpers.local_cache.CacheIO — DECLARES_METHOD → helpers.local_cache.CacheIO.write (Runtime class dictionary)
- helpers.local_cache.CacheIO — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.local_cache.CryptIO — DECLARES_METHOD → helpers.local_cache.CryptIO._doRead (Runtime class dictionary)
- helpers.local_cache.CryptIO — DECLARES_METHOD → helpers.local_cache.CryptIO._doWrite (Runtime class dictionary)
- helpers.local_cache.CryptIO — INHERITS → helpers.local_cache.RedirectIO (Runtime class __bases__)
- helpers.local_cache.FileLocalCache — DECLARES_METHOD → helpers.local_cache.FileLocalCache._buildLocalCachePath (Runtime class dictionary)
- helpers.local_cache.FileLocalCache — DECLARES_METHOD → helpers.local_cache.FileLocalCache._getCache (Runtime class dictionary)
- helpers.local_cache.FileLocalCache — DECLARES_METHOD → helpers.local_cache.FileLocalCache._onRead (Runtime class dictionary)
- helpers.local_cache.FileLocalCache — DECLARES_METHOD → helpers.local_cache.FileLocalCache._setCache (Runtime class dictionary)
- helpers.local_cache.FileLocalCache — DECLARES_METHOD → helpers.local_cache.FileLocalCache.clear (Runtime class dictionary)
- helpers.local_cache.FileLocalCache — DECLARES_METHOD → helpers.local_cache.FileLocalCache.read (Runtime class dictionary)
- helpers.local_cache.FileLocalCache — DECLARES_METHOD → helpers.local_cache.FileLocalCache.write (Runtime class dictionary)
- helpers.local_cache.FileLocalCache — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.local_cache.PickleIO — DECLARES_METHOD → helpers.local_cache.PickleIO._doRead (Runtime class dictionary)
- helpers.local_cache.PickleIO — DECLARES_METHOD → helpers.local_cache.PickleIO._doWrite (Runtime class dictionary)
- helpers.local_cache.PickleIO — INHERITS → helpers.local_cache.RedirectIO (Runtime class __bases__)
- helpers.local_cache.RedirectIO — DECLARES_METHOD → helpers.local_cache.RedirectIO._doRead (Runtime class dictionary)
- helpers.local_cache.RedirectIO — DECLARES_METHOD → helpers.local_cache.RedirectIO._doWrite (Runtime class dictionary)
- helpers.local_cache.RedirectIO — DECLARES_METHOD → helpers.local_cache.RedirectIO.clear (Runtime class dictionary)
- helpers.local_cache.RedirectIO — DECLARES_METHOD → helpers.local_cache.RedirectIO.read (Runtime class dictionary)
- helpers.local_cache.RedirectIO — DECLARES_METHOD → helpers.local_cache.RedirectIO.write (Runtime class dictionary)
- helpers.local_cache.RedirectIO — INHERITS → helpers.local_cache.CacheIO (Runtime class __bases__)
- helpers.local_cache.ShelfLocalCache — DECLARES_METHOD → helpers.local_cache.ShelfLocalCache._ShelfLocalCache__clearFlushCb (Runtime class dictionary)
- helpers.local_cache.ShelfLocalCache — DECLARES_METHOD → helpers.local_cache.ShelfLocalCache._ShelfLocalCache__doFlush (Runtime class dictionary)
- helpers.local_cache.ShelfLocalCache — DECLARES_METHOD → helpers.local_cache.ShelfLocalCache._ShelfLocalCache__loadFlushCb (Runtime class dictionary)
- helpers.local_cache.ShelfLocalCache — DECLARES_METHOD → helpers.local_cache.ShelfLocalCache._doRead (Runtime class dictionary)
- helpers.local_cache.ShelfLocalCache — DECLARES_METHOD → helpers.local_cache.ShelfLocalCache._doWrite (Runtime class dictionary)
- helpers.local_cache.ShelfLocalCache — DECLARES_METHOD → helpers.local_cache.ShelfLocalCache._onRead (Runtime class dictionary)
- helpers.local_cache.ShelfLocalCache — DECLARES_METHOD → helpers.local_cache.ShelfLocalCache.clear (Runtime class dictionary)
- helpers.local_cache.ShelfLocalCache — DECLARES_METHOD → helpers.local_cache.ShelfLocalCache.read (Runtime class dictionary)
- helpers.local_cache.ShelfLocalCache — DECLARES_METHOD → helpers.local_cache.ShelfLocalCache.write (Runtime class dictionary)
- helpers.local_cache.ShelfLocalCache — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.local_cache.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- helpers.local_cache.Thread — DECLARES_METHOD → helpers.local_cache.Thread._Thread__bootstrap (Runtime class dictionary)
- helpers.local_cache.Thread — DECLARES_METHOD → helpers.local_cache.Thread._Thread__bootstrap_inner (Runtime class dictionary)
- helpers.local_cache.Thread — DECLARES_METHOD → helpers.local_cache.Thread._Thread__delete (Runtime class dictionary)
- helpers.local_cache.Thread — DECLARES_METHOD → helpers.local_cache.Thread._Thread__exc_clear (Runtime class dictionary)
- helpers.local_cache.Thread — DECLARES_METHOD → helpers.local_cache.Thread._Thread__exc_info (Runtime class dictionary)
- helpers.local_cache.Thread — DECLARES_METHOD → helpers.local_cache.Thread._Thread__stop (Runtime class dictionary)
- helpers.local_cache.Thread — DECLARES_METHOD → helpers.local_cache.Thread._reset_internal_locks (Runtime class dictionary)
- helpers.local_cache.Thread — DECLARES_METHOD → helpers.local_cache.Thread._set_daemon (Runtime class dictionary)
- helpers.local_cache.Thread — DECLARES_METHOD → helpers.local_cache.Thread._set_ident (Runtime class dictionary)
- helpers.local_cache.Thread — DECLARES_METHOD → helpers.local_cache.Thread.getName (Runtime class dictionary)
- helpers.local_cache.Thread — DECLARES_METHOD → helpers.local_cache.Thread.isAlive (Runtime class dictionary)
- helpers.local_cache.Thread — DECLARES_METHOD → helpers.local_cache.Thread.isDaemon (Runtime class dictionary)
- helpers.local_cache.Thread — DECLARES_METHOD → helpers.local_cache.Thread.is_alive (Runtime class dictionary)
- helpers.local_cache.Thread — DECLARES_METHOD → helpers.local_cache.Thread.join (Runtime class dictionary)
- helpers.local_cache.Thread — DECLARES_METHOD → helpers.local_cache.Thread.run (Runtime class dictionary)
- helpers.local_cache.Thread — DECLARES_METHOD → helpers.local_cache.Thread.setDaemon (Runtime class dictionary)
- helpers.local_cache.Thread — DECLARES_METHOD → helpers.local_cache.Thread.setName (Runtime class dictionary)
- helpers.local_cache.Thread — DECLARES_METHOD → helpers.local_cache.Thread.start (Runtime class dictionary)
- helpers.local_cache.Thread — DECLARES_PROPERTY → helpers.local_cache.Thread._block (Runtime property descriptor)
- helpers.local_cache.Thread — DECLARES_PROPERTY → helpers.local_cache.Thread.daemon (Runtime property descriptor)
- helpers.local_cache.Thread — DECLARES_PROPERTY → helpers.local_cache.Thread.ident (Runtime property descriptor)
- helpers.local_cache.Thread — DECLARES_PROPERTY → helpers.local_cache.Thread.name (Runtime property descriptor)
- helpers.local_cache.Thread — INHERITS → threading._Verbose (Runtime class __bases__)
- helpers.local_cache.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- helpers.local_cache.ZipIO — DECLARES_METHOD → helpers.local_cache.ZipIO._doRead (Runtime class dictionary)
- helpers.local_cache.ZipIO — DECLARES_METHOD → helpers.local_cache.ZipIO._doWrite (Runtime class dictionary)
- helpers.local_cache.ZipIO — INHERITS → helpers.local_cache.RedirectIO (Runtime class __bases__)
- helpers.local_cache._AsyncIO — DECLARES_METHOD → helpers.local_cache._AsyncIO._doRead (Runtime class dictionary)
- helpers.local_cache._AsyncIO — DECLARES_METHOD → helpers.local_cache._AsyncIO._doWrite (Runtime class dictionary)
- helpers.local_cache._AsyncIO — DECLARES_METHOD → helpers.local_cache._AsyncIO.clear (Runtime class dictionary)
- helpers.local_cache._AsyncIO — DECLARES_METHOD → helpers.local_cache._AsyncIO.read (Runtime class dictionary)
- helpers.local_cache._AsyncIO — DECLARES_METHOD → helpers.local_cache._AsyncIO.write (Runtime class dictionary)
- helpers.local_cache._AsyncIO — INHERITS → helpers.local_cache.RedirectIO (Runtime class __bases__)
- helpers.local_cache._FileIO — DECLARES_METHOD → helpers.local_cache._FileIO._doRead (Runtime class dictionary)
- helpers.local_cache._FileIO — DECLARES_METHOD → helpers.local_cache._FileIO._doWrite (Runtime class dictionary)
- helpers.local_cache._FileIO — INHERITS → helpers.local_cache.RedirectIO (Runtime class __bases__)
- helpers.local_cache._ShelveIO — DECLARES_METHOD → helpers.local_cache._ShelveIO._doRead (Runtime class dictionary)
- helpers.local_cache._ShelveIO — DECLARES_METHOD → helpers.local_cache._ShelveIO._doWrite (Runtime class dictionary)
- helpers.local_cache._ShelveIO — DECLARES_METHOD → helpers.local_cache._ShelveIO.clear (Runtime class dictionary)
- helpers.local_cache._ShelveIO — DECLARES_METHOD → helpers.local_cache._ShelveIO.write (Runtime class dictionary)
- helpers.local_cache._ShelveIO — INHERITS → helpers.local_cache.RedirectIO (Runtime class __bases__)
- helpers.local_cache.basestring — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.local_cache.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- helpers.local_cache — IMPORTS → BigWorld (Runtime module namespace reference)
- helpers.local_cache — IMPORTS → Event (Runtime module namespace reference)
- helpers.local_cache — IMPORTS → future.moves.pickle (Runtime module namespace reference)
- helpers.local_cache — IMPORTS → os (Runtime module namespace reference)
- helpers.local_cache — IMPORTS → py2to3.compat.base64compat (Runtime module namespace reference)
- helpers.local_cache — IMPORTS → shelve (Runtime module namespace reference)
- helpers.local_cache — IMPORTS → zlib (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:19Z | runtime_introspection | Read-only REPL inventory: 90 symbols and 85 relationships.
