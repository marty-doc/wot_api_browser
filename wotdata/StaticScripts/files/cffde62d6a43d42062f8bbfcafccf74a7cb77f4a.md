# Static script analysis

- Source: scripts/common/renewable_subscription_common/settings_constants.pyc
- Source type: loose
- Package: 
- SHA-1: 7bd184b5da3f84acc10700b998972dc2d5592a02
- Status: **BYTECODE_DECOMPILED**
- Module: settings_constants

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- RS_PDATA_KEY — assignment (line 4)
- RS_EXPIRATION_TIME — assignment (line 5)
- RS_BADGES — assignment (line 6)
- RS_TIER — assignment (line 7)
- PRO_BOOST_PDATA_KEY — assignment (line 8)
- IDLE_CREW_XP_PDATA_KEY — assignment (line 9)
- RS_SR_BACKGROUND — assignment (line 10)
- RS_SR_RIBBON — assignment (line 11)
- IDLE_CREW_VEH_INV_ID — assignment (line 12)
- LAST_XP_UPDATE_TIMESTAMP — assignment (line 13)
- PASSIVE_XP_CURRENCY — assignment (line 14)
- ISSUED_XP_CACHE — assignment (line 15)
- PRO_BOOSTED_VEHICLE — assignment (line 16)
- PRO_BOOST_ACTIVATION_TIME — assignment (line 17)
- CLEAR_PRO_BOOST_VEHICLE_ID — assignment (line 18)
- PASSIVE_XP_ENTITLEMENT — assignment (line 19)
- PASSIVE_XP_SECONDS — assignment (line 20)
- WOTP_REQUESTER_NAME — assignment (line 21)
- SUBSCRIPTION_DURATION_LENGTH — assignment (line 22)
- PRO_THRESHOLD_DAYS — assignment (line 23)
- DEFAULT_DEMOUNT_ACTION — assignment (line 24)
- WOT_PLUS_DEMOUNT_ACTION — assignment (line 25)
- WotPlusState — class (line 27)
  - Bases: Enum
- WotPlusState.INACTIVE — assignment (line 28)
- WotPlusState.ACTIVE — assignment (line 29)
- WotPlusState.CANCELLED — assignment (line 30)
- OptionalDevicesUsageConst — class (line 33)
  - Bases: object
- OptionalDevicesUsageConst.REMOVE — assignment (line 34)
- OptionalDevicesUsageConst.UPDATE — assignment (line 35)
- OptionalDevicesUsageConst.COPY — assignment (line 36)
- WotPlusTier — class (line 39)
  - Bases: object
- WotPlusTier.NONE — assignment (line 40)
- WotPlusTier.CORE — assignment (line 41)
- WotPlusTier.PRO — assignment (line 42)
- WotPlusTier.ALL — assignment (line 43)

## Imports and inheritance

- settings_constants -> __future__ (IMPORTS, line 2)
- settings_constants -> enum (IMPORTS, line 3)
- settings_constants.WotPlusState -> Enum (INHERITS, line 27)
- settings_constants.OptionalDevicesUsageConst -> object (INHERITS, line 33)
- settings_constants.WotPlusTier -> object (INHERITS, line 39)

## Function and method calls


## Attribute access


## Control flow and exception handling


## Name references

- None in settings_constants (line 18)
- CORE in WotPlusTier (line 43)
- PRO in WotPlusTier (line 43)
