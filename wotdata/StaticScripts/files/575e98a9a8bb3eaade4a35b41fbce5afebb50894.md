# Static script analysis

- Source: scripts/client/account_helpers/vehicle_rotation.py
- Source type: loose
- Package: 
- SHA-1: c8cd71684fa26f3281a3109537cc98c89d896912
- Status: **SOURCE_PARSED**
- Module: vehicle_rotation

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- VehicleRotation — class (line 7)
  - Bases: object
- VehicleRotation.__init__ — method (line 9)
  - Arguments: self; syncData
- VehicleRotation.onAccountBecomePlayer — method (line 16)
  - Arguments: self
- VehicleRotation.onAccountBecomeNonPlayer — method (line 19)
  - Arguments: self
- VehicleRotation.setAccount — method (line 22)
  - Arguments: self; account
- VehicleRotation.synchronize — method (line 25)
  - Arguments: self; isFullSync; diff
- VehicleRotation.synchronize.fullMapping — assignment (line 28)
- VehicleRotation.synchronize.itemDiff — assignment (line 32)
- VehicleRotation.getCache — method (line 38)
  - Arguments: self; callback
  - Defaults: Name(id='None', ctx=Load())
- VehicleRotation.__onGetCacheResponse — method (line 47)
  - Arguments: self; callback; resultID

## Imports and inheritance

- vehicle_rotation -> __future__ (IMPORTS, line 2)
- vehicle_rotation -> functools (IMPORTS, line 3)
- vehicle_rotation -> AccountCommands (IMPORTS, line 4)
- vehicle_rotation -> shared_utils.account_helpers.diff_utils (IMPORTS, line 5)
- vehicle_rotation.VehicleRotation -> object (INHERITS, line 7)

## Function and method calls

- VehicleRotation.synchronize -> self.__cache.clear (line 27)
- VehicleRotation.synchronize -> diff.get (line 28)
- VehicleRotation.synchronize -> dict (line 30)
- VehicleRotation.synchronize -> diff.get (line 32)
- VehicleRotation.synchronize -> synchronizeDicts (line 34)
- VehicleRotation.synchronize -> self.__cache.setdefault (line 34)
- VehicleRotation.getCache -> callback (line 41)
- VehicleRotation.getCache -> self.__syncData.waitForSync (line 44)
- VehicleRotation.getCache -> partial (line 44)
- VehicleRotation.__onGetCacheResponse -> callback (line 50)
- VehicleRotation.__onGetCacheResponse -> callback (line 54)

## Attribute access

- self.__account [STORE] (line 10)
- self.__syncData [STORE] (line 11)
- self.__cache [STORE] (line 12)
- self.__ignore [STORE] (line 13)
- self.__ignore [STORE] (line 17)
- self.__ignore [STORE] (line 20)
- self.__account [STORE] (line 23)
- self.__cache.clear [LOAD] (line 27)
- self.__cache [LOAD] (line 27)
- diff.get [LOAD] (line 28)
- self.__cache [LOAD] (line 30)
- diff.get [LOAD] (line 32)
- self.__cache.setdefault [LOAD] (line 34)
- self.__cache [LOAD] (line 34)
- self.__ignore [LOAD] (line 39)
- AccountCommands.RES_NON_PLAYER [LOAD] (line 41)
- self.__syncData.waitForSync [LOAD] (line 44)
- self.__syncData [LOAD] (line 44)
- self.__onGetCacheResponse [LOAD] (line 44)
- self.__cache [LOAD] (line 54)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in VehicleRotation.__init__ (line 10)
- ATTRIBUTE_ASSIGNMENT in VehicleRotation.__init__ (line 11)
- ATTRIBUTE_ASSIGNMENT in VehicleRotation.__init__ (line 12)
- ATTRIBUTE_ASSIGNMENT in VehicleRotation.__init__ (line 13)
- RETURN in VehicleRotation.__init__ (line 14)
- ATTRIBUTE_ASSIGNMENT in VehicleRotation.onAccountBecomePlayer (line 17)
- ATTRIBUTE_ASSIGNMENT in VehicleRotation.onAccountBecomeNonPlayer (line 20)
- ATTRIBUTE_ASSIGNMENT in VehicleRotation.setAccount (line 23)
- IF in VehicleRotation.synchronize (line 26)
- IF in VehicleRotation.synchronize (line 29)
- FOR in VehicleRotation.synchronize (line 31)
- IF in VehicleRotation.synchronize (line 33)
- RETURN in VehicleRotation.synchronize (line 36)
- IF in VehicleRotation.getCache (line 39)
- IF in VehicleRotation.getCache (line 40)
- RETURN in VehicleRotation.getCache (line 42)
- RETURN in VehicleRotation.getCache (line 45)
- IF in VehicleRotation.__onGetCacheResponse (line 48)
- IF in VehicleRotation.__onGetCacheResponse (line 49)
- RETURN in VehicleRotation.__onGetCacheResponse (line 51)
- IF in VehicleRotation.__onGetCacheResponse (line 53)
- RETURN in VehicleRotation.__onGetCacheResponse (line 55)

## Name references

- self in VehicleRotation.__init__ (line 10)
- None in VehicleRotation.__init__ (line 10)
- self in VehicleRotation.__init__ (line 11)
- syncData in VehicleRotation.__init__ (line 11)
- self in VehicleRotation.__init__ (line 12)
- self in VehicleRotation.__init__ (line 13)
- True in VehicleRotation.__init__ (line 13)
- self in VehicleRotation.onAccountBecomePlayer (line 17)
- False in VehicleRotation.onAccountBecomePlayer (line 17)
- self in VehicleRotation.onAccountBecomeNonPlayer (line 20)
- True in VehicleRotation.onAccountBecomeNonPlayer (line 20)
- self in VehicleRotation.setAccount (line 23)
- account in VehicleRotation.setAccount (line 23)
- isFullSync in VehicleRotation.synchronize (line 26)
- self in VehicleRotation.synchronize (line 27)
- diff in VehicleRotation.synchronize (line 28)
- fullMapping in VehicleRotation.synchronize (line 29)
- self in VehicleRotation.synchronize (line 30)
- dict in VehicleRotation.synchronize (line 30)
- fullMapping in VehicleRotation.synchronize (line 30)
- diff in VehicleRotation.synchronize (line 32)
- item in VehicleRotation.synchronize (line 32)
- None in VehicleRotation.synchronize (line 32)
- itemDiff in VehicleRotation.synchronize (line 33)
- None in VehicleRotation.synchronize (line 33)
- synchronizeDicts in VehicleRotation.synchronize (line 34)
- itemDiff in VehicleRotation.synchronize (line 34)
- self in VehicleRotation.synchronize (line 34)
- item in VehicleRotation.synchronize (line 34)
- self in VehicleRotation.getCache (line 39)
- callback in VehicleRotation.getCache (line 40)
- None in VehicleRotation.getCache (line 40)
- callback in VehicleRotation.getCache (line 41)
- AccountCommands in VehicleRotation.getCache (line 41)
- None in VehicleRotation.getCache (line 41)
- self in VehicleRotation.getCache (line 44)
- partial in VehicleRotation.getCache (line 44)
- self in VehicleRotation.getCache (line 44)
- callback in VehicleRotation.getCache (line 44)
- resultID in VehicleRotation.__onGetCacheResponse (line 48)
- callback in VehicleRotation.__onGetCacheResponse (line 49)
- None in VehicleRotation.__onGetCacheResponse (line 49)
- callback in VehicleRotation.__onGetCacheResponse (line 50)
- resultID in VehicleRotation.__onGetCacheResponse (line 50)
- None in VehicleRotation.__onGetCacheResponse (line 50)
- callback in VehicleRotation.__onGetCacheResponse (line 53)
- None in VehicleRotation.__onGetCacheResponse (line 53)
- callback in VehicleRotation.__onGetCacheResponse (line 54)
- resultID in VehicleRotation.__onGetCacheResponse (line 54)
- self in VehicleRotation.__onGetCacheResponse (line 54)
