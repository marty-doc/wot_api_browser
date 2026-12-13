# Static script analysis

- Source: scripts/client/web/client_web_api/api.py
- Source type: loose
- Package: 
- SHA-1: f52dcd97ff6eecfd53ffab79428bffcb4482374e
- Status: **SOURCE_PARSED**
- Module: api

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- WebEvent — assignment (line 10)
- HashedEvent — assignment (line 11)
- _TYPE — assignment (line 12)
- _DATA — assignment (line 13)
- _TIME — assignment (line 14)
- C2WHandler — class (line 16)
  - Bases: object
- C2WHandler.__init__ — method (line 18)
  - Arguments: self; sender
- C2WHandler.preventIdentical — property (line 23)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- C2WHandler.init — method (line 27)
  - Arguments: self
- C2WHandler.fini — method (line 30)
  - Arguments: self
- C2WHandler._sendWebEvent — method (line 34)
  - Arguments: self; webEvent
- C2WHandler._sendWebEvent.hashedEvent — assignment (line 36)
- C2WHandler.__isDuplicate — method (line 48)
  - Arguments: self; eTime; eType; eData
- C2WHandler.__cachePrevious — method (line 51)
  - Arguments: self; eTime; eType; eData
- C2WHandler.__hashedEvent — staticmethod (line 54)
  - Arguments: webEvent
  - Decorators: Name(id='staticmethod', ctx=Load())
- c2w — function (line 59)
  - Arguments: name; preventIdentical
  - Defaults: Name(id='True', ctx=Load())
- c2w.decorator — function (line 61)
  - Arguments: method
- c2w.decorator.wrapped — function (line 63)
  - Arguments: self

## Imports and inheritance

- api -> __future__ (IMPORTS, line 2)
- api -> json (IMPORTS, line 3)
- api -> time (IMPORTS, line 4)
- api -> typing (IMPORTS, line 5)
- api -> weakref (IMPORTS, line 6)
- api -> typing (IMPORTS, line 8)
- api -> web.client_web_api.common (IMPORTS, line 9)
- api.C2WHandler -> object (INHERITS, line 16)

## Function and method calls

- C2WHandler.__init__ -> super().__init__ (line 19)
- C2WHandler.__init__ -> super (line 19)
- C2WHandler.__init__ -> weakref.proxy (line 20)
- C2WHandler._sendWebEvent -> self.__hashedEvent (line 36)
- C2WHandler._sendWebEvent -> self.__isDuplicate (line 37)
- C2WHandler._sendWebEvent -> self.__sender.sendEvent (line 41)
- C2WHandler._sendWebEvent -> json.dumps (line 41)
- C2WHandler._sendWebEvent -> self.__cachePrevious (line 42)
- C2WHandler.__isDuplicate -> self.__previous.get (line 49)
- C2WHandler.__hashedEvent -> hash (line 56)
- C2WHandler.__hashedEvent -> json.dumps (line 56)
- C2WHandler.__hashedEvent -> hash (line 56)
- C2WHandler.__hashedEvent -> json.dumps (line 56)
- C2WHandler.__hashedEvent -> hash (line 56)
- C2WHandler.__hashedEvent -> json.dumps (line 56)
- c2w.decorator.wrapped -> self._sendWebEvent (line 64)
- c2w.decorator.wrapped -> time.time (line 64)
- c2w.decorator.wrapped -> method (line 66)

## Attribute access

- typing.TYPE_CHECKING [LOAD] (line 7)
- super().__init__ [LOAD] (line 19)
- self.__sender [STORE] (line 20)
- weakref.proxy [LOAD] (line 20)
- self.__previous [STORE] (line 21)
- self.__sender [STORE] (line 31)
- self.__sender [LOAD] (line 35)
- self.__hashedEvent [LOAD] (line 36)
- self.preventIdentical [LOAD] (line 37)
- self.__isDuplicate [LOAD] (line 37)
- self.__sender.sendEvent [LOAD] (line 41)
- self.__sender [LOAD] (line 41)
- json.dumps [LOAD] (line 41)
- self.__cachePrevious [LOAD] (line 42)
- self.__previous.get [LOAD] (line 49)
- self.__previous [LOAD] (line 49)
- self.__previous [LOAD] (line 52)
- json.dumps [LOAD] (line 56)
- json.dumps [LOAD] (line 56)
- json.dumps [LOAD] (line 56)
- self._sendWebEvent [LOAD] (line 64)
- time.time [LOAD] (line 64)

## Control flow and exception handling

- IF in api (line 7)
- ATTRIBUTE_ASSIGNMENT in C2WHandler.__init__ (line 20)
- ATTRIBUTE_ASSIGNMENT in C2WHandler.__init__ (line 21)
- RETURN in C2WHandler.preventIdentical (line 25)
- ATTRIBUTE_ASSIGNMENT in C2WHandler.fini (line 31)
- RETURN in C2WHandler.fini (line 32)
- IF in C2WHandler._sendWebEvent (line 35)
- IF in C2WHandler._sendWebEvent (line 37)
- RETURN in C2WHandler._sendWebEvent (line 38)
- TRY_EXCEPT in C2WHandler._sendWebEvent (line 39)
- DELETE in C2WHandler._sendWebEvent (line 40)
- EXCEPT in C2WHandler._sendWebEvent (line 43)
- RETURN in C2WHandler._sendWebEvent (line 44)
- RETURN in C2WHandler._sendWebEvent (line 46)
- RETURN in C2WHandler.__isDuplicate (line 49)
- RETURN in C2WHandler.__hashedEvent (line 56)
- RETURN in c2w.decorator (line 68)
- RETURN in c2w (line 70)

## Name references

- typing in api (line 7)
- Dict in api (line 10)
- str in api (line 10)
- Union in api (line 10)
- float in api (line 10)
- str in api (line 10)
- Dict in api (line 10)
- Ellipsis in api (line 10)
- Ellipsis in api (line 10)
- Tuple in api (line 11)
- int in api (line 11)
- int in api (line 11)
- int in api (line 11)
- super in C2WHandler.__init__ (line 19)
- C2WHandler in C2WHandler.__init__ (line 19)
- self in C2WHandler.__init__ (line 19)
- self in C2WHandler.__init__ (line 20)
- weakref in C2WHandler.__init__ (line 20)
- sender in C2WHandler.__init__ (line 20)
- self in C2WHandler.__init__ (line 21)
- True in C2WHandler.preventIdentical (line 25)
- self in C2WHandler.fini (line 31)
- None in C2WHandler.fini (line 31)
- self in C2WHandler._sendWebEvent (line 35)
- None in C2WHandler._sendWebEvent (line 35)
- self in C2WHandler._sendWebEvent (line 36)
- webEvent in C2WHandler._sendWebEvent (line 36)
- self in C2WHandler._sendWebEvent (line 37)
- self in C2WHandler._sendWebEvent (line 37)
- hashedEvent in C2WHandler._sendWebEvent (line 37)
- webEvent in C2WHandler._sendWebEvent (line 40)
- _TIME in C2WHandler._sendWebEvent (line 40)
- self in C2WHandler._sendWebEvent (line 41)
- json in C2WHandler._sendWebEvent (line 41)
- webEvent in C2WHandler._sendWebEvent (line 41)
- self in C2WHandler._sendWebEvent (line 42)
- hashedEvent in C2WHandler._sendWebEvent (line 42)
- ReferenceError in C2WHandler._sendWebEvent (line 43)
- self in C2WHandler.__isDuplicate (line 49)
- eType in C2WHandler.__isDuplicate (line 49)
- eTime in C2WHandler.__isDuplicate (line 49)
- eData in C2WHandler.__isDuplicate (line 49)
- self in C2WHandler.__cachePrevious (line 52)
- eType in C2WHandler.__cachePrevious (line 52)
- eTime in C2WHandler.__cachePrevious (line 52)
- eData in C2WHandler.__cachePrevious (line 52)
- hash in C2WHandler.__hashedEvent (line 56)
- json in C2WHandler.__hashedEvent (line 56)
- webEvent in C2WHandler.__hashedEvent (line 56)
- _TIME in C2WHandler.__hashedEvent (line 56)
- hash in C2WHandler.__hashedEvent (line 56)
- json in C2WHandler.__hashedEvent (line 56)
- webEvent in C2WHandler.__hashedEvent (line 56)
- _TYPE in C2WHandler.__hashedEvent (line 56)
- hash in C2WHandler.__hashedEvent (line 56)
- json in C2WHandler.__hashedEvent (line 56)
- webEvent in C2WHandler.__hashedEvent (line 56)
- _DATA in C2WHandler.__hashedEvent (line 56)
- False in C2WHandler.__hashedEvent (line 56)
- self in c2w.decorator.wrapped (line 64)
- _TIME in c2w.decorator.wrapped (line 64)
- _TYPE in c2w.decorator.wrapped (line 65)
- _DATA in c2w.decorator.wrapped (line 66)
- preventIdentical in c2w.decorator.wrapped (line 64)
- time in c2w.decorator.wrapped (line 64)
- name in c2w.decorator.wrapped (line 65)
- method in c2w.decorator.wrapped (line 66)
- self in c2w.decorator.wrapped (line 66)
- args in c2w.decorator.wrapped (line 66)
- kwargs in c2w.decorator.wrapped (line 66)
- wrapped in c2w.decorator (line 68)
- decorator in c2w (line 70)
