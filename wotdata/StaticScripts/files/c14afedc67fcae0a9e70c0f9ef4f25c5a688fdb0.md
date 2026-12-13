# Static script analysis

- Source: scripts/common/points_of_interest_shared.pyc
- Source type: loose
- Package: 
- SHA-1: 62a811bd90af7d90e503ff258b23f8f73d558aed
- Status: **BYTECODE_DECOMPILED**
- Module: points_of_interest_shared

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ENEMY_VEHICLE_ID — assignment (line 4)
- INVALID_TIMESTAMP — assignment (line 5)
- POI_EQUIPMENT_TAG — assignment (line 6)
- PoiType — class (line 8)
  - Bases: enum.IntEnum
  - Decorators: Attribute(value=Name(id='enum', ctx=Load()), attr='unique', ctx=Load())
- PoiType.ARTILLERY — assignment (line 11)
- PoiType.RECON — assignment (line 12)
- PoiType.ILLUMINATION_FLARE — assignment (line 13)
- PoiStatus — class (line 16)
  - Bases: enum.IntEnum
  - Decorators: Attribute(value=Name(id='enum', ctx=Load()), attr='unique', ctx=Load())
- PoiStatus.ACTIVE — assignment (line 19)
- PoiStatus.CAPTURING — assignment (line 20)
- PoiStatus.COOLDOWN — assignment (line 21)
- INT_2_POI_STATUS — assignment (line 24)
- PoiBlockReasons — class (line 26)
  - Bases: enum.IntEnum
  - Decorators: Attribute(value=Name(id='enum', ctx=Load()), attr='unique', ctx=Load())
- PoiBlockReasons.DAMAGE — assignment (line 29)
- PoiBlockReasons.EQUIPMENT — assignment (line 30)
- PoiBlockReasons.OVERTURNED — assignment (line 31)
- PoiEquipmentNamesByPoiType — assignment (line 34)
- PoiTypesByPoiEquipmentName — assignment (line 37)

## Imports and inheritance

- points_of_interest_shared -> __future__ (IMPORTS, line 2)
- points_of_interest_shared -> enum (IMPORTS, line 3)
- points_of_interest_shared.PoiType -> enum.IntEnum (INHERITS, line 8)
- points_of_interest_shared.PoiStatus -> enum.IntEnum (INHERITS, line 16)
- points_of_interest_shared.PoiBlockReasons -> enum.IntEnum (INHERITS, line 26)

## Function and method calls

- points_of_interest_shared -> int (line 24)
- points_of_interest_shared -> PoiStatus.__members__.items (line 24)
- points_of_interest_shared -> PoiEquipmentNamesByPoiType.items (line 37)

## Attribute access

- PoiStatus.__members__.items [LOAD] (line 24)
- PoiStatus.__members__ [LOAD] (line 24)
- PoiType.ARTILLERY [LOAD] (line 34)
- PoiType.RECON [LOAD] (line 35)
- PoiType.ILLUMINATION_FLARE [LOAD] (line 36)
- PoiEquipmentNamesByPoiType.items [LOAD] (line 37)

## Control flow and exception handling


## Name references

- int in points_of_interest_shared (line 24)
- v in points_of_interest_shared (line 24)
- v in points_of_interest_shared (line 24)
- PoiStatus in points_of_interest_shared (line 24)
- PoiType in points_of_interest_shared (line 34)
- PoiType in points_of_interest_shared (line 35)
- PoiType in points_of_interest_shared (line 36)
- name in points_of_interest_shared (line 37)
- poiType in points_of_interest_shared (line 37)
- PoiEquipmentNamesByPoiType in points_of_interest_shared (line 37)
