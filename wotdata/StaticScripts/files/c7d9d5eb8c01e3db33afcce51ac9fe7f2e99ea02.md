# Static script analysis

- Source: scripts/common/gifts/gifts_common.pyc
- Source type: loose
- Package: 
- SHA-1: 3376d0405f36393b627876fd6298486ad9b1d768
- Status: **BYTECODE_DECOMPILED**
- Module: gifts_common

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- UNKNOWN_SENDER_ID — assignment (line 5)
- UNPROCESSED_GIFT_DB_ID — assignment (line 6)
- ClientReqStrategy — class (line 8)
  - Bases: object
- ClientReqStrategy.AUTO — assignment (line 9)
- ClientReqStrategy.DEMAND — assignment (line 10)
- ClientReqStrategy.ALL — assignment (line 11)
- GiftEventID — class (line 14)
  - Bases: object
- GiftEventID.UNKNOWN — assignment (line 15)
- GiftEventID.DEV_TEST — assignment (line 16)
- GiftEventID.ALL — assignment (line 17)
- GiftEventState — class (line 20)
  - Bases: object
- GiftEventState.ENABLED — assignment (line 21)
- GiftEventState.SUSPENDED — assignment (line 22)
- GiftEventState.DISABLED — assignment (line 23)
- GiftEventState.ALL — assignment (line 24)
- GiftStatus — class (line 27)
  - Bases: object
- GiftStatus.TYPE — assignment (line 28)
- GiftStatus.NEW — assignment (line 29)
- GiftStatus.AVAILABLE — assignment (line 30)
- GiftStatus.OPENED — assignment (line 31)
- GiftStatus.ACTIVE — assignment (line 32)
- GiftStatus.ALL — assignment (line 33)
- Gift — class (line 36)
  - Bases: object
- Gift.__slots__ — assignment (line 37)
- Gift.__init__ — method (line 39)
  - Arguments: self; giftID; senderID; giftItemID; status; meta
- Gift.giftID — property (line 46)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- Gift.giftItemID — property (line 50)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- Gift.status — property (line 54)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- Gift.status — property_setter (line 58)
  - Arguments: self; value
  - Decorators: Attribute(value=Name(id='status', ctx=Load()), attr='setter', ctx=Load())
- Gift.toOpenExtra — method (line 64)
  - Arguments: self
- Gift.__str__ — method (line 67)
  - Arguments: self

## Imports and inheritance

- gifts_common -> __future__ (IMPORTS, line 2)
- gifts_common -> constants (IMPORTS, line 3)
- gifts_common -> soft_exception (IMPORTS, line 4)
- gifts_common.ClientReqStrategy -> object (INHERITS, line 8)
- gifts_common.GiftEventID -> object (INHERITS, line 14)
- gifts_common.GiftEventState -> object (INHERITS, line 20)
- gifts_common.GiftStatus -> object (INHERITS, line 27)
- gifts_common.Gift -> object (INHERITS, line 36)

## Function and method calls

- Gift.status -> SoftException (line 61)
- Gift.__str__ -> format (line 68)

## Attribute access

- self._giftID [STORE] (line 40)
- self._senderID [STORE] (line 41)
- self._giftItemID [STORE] (line 42)
- self._status [STORE] (line 43)
- self._meta [STORE] (line 44)
- self._giftID [LOAD] (line 48)
- self._giftItemID [LOAD] (line 52)
- self._status [LOAD] (line 56)
- GiftStatus.ALL [LOAD] (line 60)
- self._status [STORE] (line 62)
- self._senderID [LOAD] (line 65)
- self._meta [LOAD] (line 65)
- format [LOAD] (line 68)
- self._giftID [LOAD] (line 68)
- self._senderID [LOAD] (line 68)
- self._giftItemID [LOAD] (line 68)
- self._meta [LOAD] (line 68)
- self._status [LOAD] (line 68)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in Gift.__init__ (line 40)
- ATTRIBUTE_ASSIGNMENT in Gift.__init__ (line 41)
- ATTRIBUTE_ASSIGNMENT in Gift.__init__ (line 42)
- ATTRIBUTE_ASSIGNMENT in Gift.__init__ (line 43)
- ATTRIBUTE_ASSIGNMENT in Gift.__init__ (line 44)
- RETURN in Gift.giftID (line 48)
- RETURN in Gift.giftItemID (line 52)
- RETURN in Gift.status (line 56)
- IF in Gift.status (line 60)
- RAISE in Gift.status (line 61)
- ATTRIBUTE_ASSIGNMENT in Gift.status (line 62)
- RETURN in Gift.toOpenExtra (line 65)
- RETURN in Gift.__str__ (line 68)

## Name references

- AUTO in ClientReqStrategy (line 11)
- DEMAND in ClientReqStrategy (line 11)
- UNKNOWN in GiftEventID (line 17)
- IS_DEVELOPMENT in GiftEventID (line 17)
- DEV_TEST in GiftEventID (line 17)
- ENABLED in GiftEventState (line 24)
- SUSPENDED in GiftEventState (line 24)
- DISABLED in GiftEventState (line 24)
- int in GiftStatus (line 28)
- NEW in GiftStatus (line 32)
- AVAILABLE in GiftStatus (line 32)
- NEW in GiftStatus (line 33)
- AVAILABLE in GiftStatus (line 33)
- OPENED in GiftStatus (line 33)
- self in Gift.__init__ (line 40)
- giftID in Gift.__init__ (line 40)
- self in Gift.__init__ (line 41)
- senderID in Gift.__init__ (line 41)
- self in Gift.__init__ (line 42)
- giftItemID in Gift.__init__ (line 42)
- self in Gift.__init__ (line 43)
- status in Gift.__init__ (line 43)
- self in Gift.__init__ (line 44)
- meta in Gift.__init__ (line 44)
- self in Gift.giftID (line 48)
- self in Gift.giftItemID (line 52)
- self in Gift.status (line 56)
- value in Gift.status (line 60)
- GiftStatus in Gift.status (line 60)
- SoftException in Gift.status (line 61)
- value in Gift.status (line 61)
- self in Gift.status (line 62)
- value in Gift.status (line 62)
- self in Gift.toOpenExtra (line 65)
- self in Gift.toOpenExtra (line 65)
- self in Gift.__str__ (line 68)
- self in Gift.__str__ (line 68)
- self in Gift.__str__ (line 68)
- self in Gift.__str__ (line 68)
- self in Gift.__str__ (line 68)
