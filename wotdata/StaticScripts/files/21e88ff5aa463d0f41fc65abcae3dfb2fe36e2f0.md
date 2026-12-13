# Static script analysis

- Source: scripts/client/account_helpers/premium_info.pyc
- Source type: loose
- Package: 
- SHA-1: 4b956ec37b1e096569b7c73904cbe9ad02e7a0fa
- Status: **BYTECODE_DECOMPILED**
- Module: premium_info

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- PremiumInfo — class (line 5)
  - Bases: object
- PremiumInfo.__init__ — method (line 7)
  - Arguments: self
- PremiumInfo.update — method (line 11)
  - Arguments: self; rawPremiumInfo
- PremiumInfo.isActivePremium — method (line 14)
  - Arguments: self; checkPremiumType
- PremiumInfo.isPremium — property (line 17)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- PremiumInfo.totalPremiumExpiryTime — property (line 21)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- PremiumInfo.totalPremiumExpiryTime.premiumMask — assignment (line 23)
- PremiumInfo.activePremiumExpiryTime — property (line 26)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- PremiumInfo.activePremiumExpiryTime.activePremiumType — assignment (line 28)
- PremiumInfo.activePremiumType — property (line 33)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- PremiumInfo.data — property (line 37)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- PremiumInfo.data.premiumMask — assignment (line 39)

## Imports and inheritance

- premium_info -> __future__ (IMPORTS, line 2)
- premium_info -> constants (IMPORTS, line 3)
- premium_info.PremiumInfo -> object (INHERITS, line 5)

## Function and method calls

- PremiumInfo.update -> self._rawPremiumInfo.update (line 12)
- PremiumInfo.totalPremiumExpiryTime -> max (line 24)
- PremiumInfo.totalPremiumExpiryTime -> tuple (line 24)
- PremiumInfo.totalPremiumExpiryTime -> bool (line 24)
- PremiumInfo.activePremiumType -> PREMIUM_TYPE.activePremium (line 35)
- PremiumInfo.data -> bool (line 40)

## Attribute access

- self._rawPremiumInfo [STORE] (line 8)
- PREMIUM_TYPE.TYPES_SORTED [LOAD] (line 8)
- self._rawPremiumInfo [LOAD] (line 9)
- self._rawPremiumInfo.update [LOAD] (line 12)
- self._rawPremiumInfo [LOAD] (line 12)
- self.activePremiumType [LOAD] (line 15)
- self.activePremiumType [LOAD] (line 19)
- PREMIUM_TYPE.NONE [LOAD] (line 19)
- self._rawPremiumInfo [LOAD] (line 23)
- self._rawPremiumInfo [LOAD] (line 24)
- PREMIUM_TYPE.TYPES_SORTED [LOAD] (line 24)
- self.activePremiumType [LOAD] (line 28)
- PREMIUM_TYPE.NONE [LOAD] (line 29)
- self._rawPremiumInfo [LOAD] (line 30)
- PREMIUM_TYPE.activePremium [LOAD] (line 35)
- self._rawPremiumInfo [LOAD] (line 35)
- self._rawPremiumInfo [LOAD] (line 39)
- self._rawPremiumInfo [LOAD] (line 41)
- PREMIUM_TYPE.TYPES_SORTED [LOAD] (line 41)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in PremiumInfo.__init__ (line 8)
- RETURN in PremiumInfo.isActivePremium (line 15)
- RETURN in PremiumInfo.isPremium (line 19)
- RETURN in PremiumInfo.totalPremiumExpiryTime (line 24)
- IF in PremiumInfo.activePremiumExpiryTime (line 29)
- RETURN in PremiumInfo.activePremiumExpiryTime (line 30)
- RETURN in PremiumInfo.activePremiumExpiryTime (line 31)
- RETURN in PremiumInfo.activePremiumType (line 35)
- RETURN in PremiumInfo.data (line 40)

## Name references

- self in PremiumInfo.__init__ (line 8)
- p in PremiumInfo.__init__ (line 8)
- PREMIUM_TYPE in PremiumInfo.__init__ (line 8)
- self in PremiumInfo.__init__ (line 9)
- self in PremiumInfo.update (line 12)
- rawPremiumInfo in PremiumInfo.update (line 12)
- self in PremiumInfo.isActivePremium (line 15)
- checkPremiumType in PremiumInfo.isActivePremium (line 15)
- self in PremiumInfo.isPremium (line 19)
- PREMIUM_TYPE in PremiumInfo.isPremium (line 19)
- self in PremiumInfo.totalPremiumExpiryTime (line 23)
- max in PremiumInfo.totalPremiumExpiryTime (line 24)
- tuple in PremiumInfo.totalPremiumExpiryTime (line 24)
- self in PremiumInfo.totalPremiumExpiryTime (line 24)
- p in PremiumInfo.totalPremiumExpiryTime (line 24)
- PREMIUM_TYPE in PremiumInfo.totalPremiumExpiryTime (line 24)
- bool in PremiumInfo.totalPremiumExpiryTime (line 24)
- premiumMask in PremiumInfo.totalPremiumExpiryTime (line 24)
- p in PremiumInfo.totalPremiumExpiryTime (line 24)
- self in PremiumInfo.activePremiumExpiryTime (line 28)
- activePremiumType in PremiumInfo.activePremiumExpiryTime (line 29)
- PREMIUM_TYPE in PremiumInfo.activePremiumExpiryTime (line 29)
- self in PremiumInfo.activePremiumExpiryTime (line 30)
- activePremiumType in PremiumInfo.activePremiumExpiryTime (line 30)
- PREMIUM_TYPE in PremiumInfo.activePremiumType (line 35)
- self in PremiumInfo.activePremiumType (line 35)
- self in PremiumInfo.data (line 39)
- pType in PremiumInfo.data (line 40)
- bool in PremiumInfo.data (line 40)
- premiumMask in PremiumInfo.data (line 40)
- pType in PremiumInfo.data (line 40)
- self in PremiumInfo.data (line 41)
- pType in PremiumInfo.data (line 41)
- PREMIUM_TYPE in PremiumInfo.data (line 41)
