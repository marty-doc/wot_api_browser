# Static script analysis

- Source: scripts/client_common/client_request_lib/data_sources/fetcher.pyc
- Source type: loose
- Package: 
- SHA-1: 193a72447c547b5f0278e6ea226cd9414b03d8a7
- Status: **BYTECODE_DECOMPILED**
- Module: fetcher

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- FakeResponse — class (line 5)
  - Bases: object
- FakeResponse.__init__ — method (line 7)
  - Arguments: self; r
- FakeResponse.headers — method (line 12)
  - Arguments: self
- FakeResponse.__repr__ — method (line 15)
  - Arguments: self
- fetchURL — function (line 19)
  - Arguments: url; callback; headers; timeout; method; postData
  - Defaults: Name(id='None', ctx=Load()); Num(n=30); Str(s='GET'); Str(s='')
- fetchURL.headers — assignment (line 21)
- fetchURL.data — assignment (line 22)
- fetchURL.res — assignment (line 24)
- fetchURL.headers — assignment (line 29)
- fetchURL.methods — assignment (line 32)
- fetchURL.response — assignment (line 38)

## Imports and inheritance

- fetcher -> __future__ (IMPORTS, line 2)
- fetcher -> soft_exception (IMPORTS, line 3)
- fetcher.FakeResponse -> object (INHERITS, line 5)
- fetcher -> requests (IMPORTS, line 20)

## Function and method calls

- FakeResponse.__init__ -> r.raw.read (line 9)
- FakeResponse.__repr__ -> format (line 16)
- fetchURL -> isinstance (line 23)
- fetchURL -> header.split (line 26)
- fetchURL -> isinstance (line 30)
- fetchURL -> SoftException (line 31)
- fetchURL -> format (line 31)
- fetchURL -> methods (line 38)
- fetchURL -> SoftException (line 40)
- fetchURL -> format (line 40)
- fetchURL -> callback (line 41)
- fetchURL -> FakeResponse (line 41)

## Attribute access

- self.responseCode [STORE] (line 8)
- r.status_code [LOAD] (line 8)
- self.body [STORE] (line 9)
- r.raw.read [LOAD] (line 9)
- r.raw [LOAD] (line 9)
- self._headers [STORE] (line 10)
- r.headers [LOAD] (line 10)
- self._headers [LOAD] (line 13)
- format [LOAD] (line 16)
- self.responseCode [LOAD] (line 16)
- self.body [LOAD] (line 16)
- header.split [LOAD] (line 26)
- format [LOAD] (line 31)
- requests.get [LOAD] (line 32)
- requests.put [LOAD] (line 33)
- requests.post [LOAD] (line 34)
- requests.patch [LOAD] (line 35)
- requests.delete [LOAD] (line 36)
- format [LOAD] (line 40)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in FakeResponse.__init__ (line 8)
- ATTRIBUTE_ASSIGNMENT in FakeResponse.__init__ (line 9)
- ATTRIBUTE_ASSIGNMENT in FakeResponse.__init__ (line 10)
- RETURN in FakeResponse.headers (line 13)
- RETURN in FakeResponse.__repr__ (line 16)
- IF in fetchURL (line 23)
- FOR in fetchURL (line 25)
- IF in fetchURL (line 30)
- RAISE in fetchURL (line 31)
- IF in fetchURL (line 37)
- RAISE in fetchURL (line 40)
- RETURN in fetchURL (line 42)

## Name references

- self in FakeResponse.__init__ (line 8)
- r in FakeResponse.__init__ (line 8)
- self in FakeResponse.__init__ (line 9)
- r in FakeResponse.__init__ (line 9)
- self in FakeResponse.__init__ (line 10)
- r in FakeResponse.__init__ (line 10)
- self in FakeResponse.headers (line 13)
- self in FakeResponse.__repr__ (line 16)
- self in FakeResponse.__repr__ (line 16)
- headers in fetchURL (line 21)
- postData in fetchURL (line 22)
- isinstance in fetchURL (line 23)
- headers in fetchURL (line 23)
- list in fetchURL (line 23)
- tuple in fetchURL (line 23)
- headers in fetchURL (line 25)
- header in fetchURL (line 26)
- res in fetchURL (line 27)
- a in fetchURL (line 27)
- b in fetchURL (line 27)
- res in fetchURL (line 29)
- isinstance in fetchURL (line 30)
- data in fetchURL (line 30)
- str in fetchURL (line 30)
- data in fetchURL (line 30)
- None in fetchURL (line 30)
- SoftException in fetchURL (line 31)
- data in fetchURL (line 31)
- requests in fetchURL (line 32)
- requests in fetchURL (line 33)
- requests in fetchURL (line 34)
- requests in fetchURL (line 35)
- requests in fetchURL (line 36)
- method in fetchURL (line 37)
- methods in fetchURL (line 37)
- methods in fetchURL (line 38)
- method in fetchURL (line 38)
- url in fetchURL (line 38)
- headers in fetchURL (line 38)
- data in fetchURL (line 38)
- False in fetchURL (line 38)
- True in fetchURL (line 38)
- SoftException in fetchURL (line 40)
- method in fetchURL (line 40)
- callback in fetchURL (line 41)
- FakeResponse in fetchURL (line 41)
- response in fetchURL (line 41)
