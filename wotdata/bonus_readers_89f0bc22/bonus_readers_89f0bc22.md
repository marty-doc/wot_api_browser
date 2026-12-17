# bonus_readers runtime API

- Module: bonus_readers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:51:00Z
- Symbols: 42
- Resources: 0

## Runtime symbols

### bonus_readers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "ACCOUNT_DOSSIER_DICT_BLOCKS", 
    "BlueprintTypes", 
    "DOSSIER_TYPE", 
    "DailyQuestsLevels", 
    "ENTITLEMENT_OPS", 
    "EVENT_TYPE", 
    "FloatHolder", 
    "INVOICE_LIMITS", 
    "IntHolder", 
    "MAX_LOG_EXT_INFO_LEN", 
    "NON_VEH_CD", 
    "NO_CREW_SKIN_ID", 
    "ROLES_BY_SKILLS", 
    "SEASON_TYPE_BY_NAME", 
    "SeasonType", 
    "SoftException", 
    "TYPE_CHECKING", 
    "Union", 
    "_BONUS_READERS", 
    "_RESERVED_NAMES", 
    "_SUPPORTED_BONUSES", 
    "_SUPPORTED_BONUSES_IDS", 
    "_SUPPORTED_BONUSES_NAMES", 
    "_readEntitlementSection", 
    "absolute_import", 
    "base64compat", 
    "bonusReaderLimitDecorator", 
    "calendar", 
    "checkAccountDossierOperation", 
    "checkLogExtInfoLen", 
    "division", 
    "dossiers2", 
    "g_dynamicCurrenciesData", 
    "getBonusReaders", 
    "getSupportedBonuses", 
    "getSupportedBonusesIdsNames", 
    "isUniversalFragment", 
    "items", 
    "lmap", 
    "old_div", 
    "readBonusSection", 
    "readUTC", 
    "tankmen", 
    "time", 
    "timeDataToUTC", 
    "utils", 
    "validateCustomizationItem", 
    "validateCustomizationQuestToken", 
    "vehicles", 
    "viewitems", 
    "xrange"
  ]
}

### bonus_readers.BlueprintTypes

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "blueprints.BlueprintTypes.BlueprintTypes"
}

### bonus_readers.DOSSIER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ACCOUNT", 
    "CLAN", 
    "CLUB", 
    "FORTIFIED_REGIONS", 
    "RATED7X7", 
    "TANKMAN", 
    "VEHICLE"
  ], 
  "bases": []
}

### bonus_readers.DailyQuestsLevels

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "BONUS", 
    "DAILY", 
    "DAILY_SIMPLE", 
    "EASY", 
    "EPIC", 
    "HARD", 
    "MEDIUM", 
    "NONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### bonus_readers.ENTITLEMENT_OPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "CONSUME", 
    "CONSUME_ALL", 
    "FORCED_CONSUME", 
    "FORCED_GRANT", 
    "GRANT", 
    "GRANT_ALL"
  ], 
  "bases": []
}

### bonus_readers.EVENT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ACTION", 
    "BATTLE_QUEST", 
    "C11N_PROGRESSION", 
    "ELEN_QUEST", 
    "GROUP", 
    "HANGAR_QUEST", 
    "LAST", 
    "LIKE_BATTLE_QUESTS", 
    "LIKE_TOKEN_QUESTS", 
    "MISC_DATA_RANGE", 
    "MOTIVE_QUEST", 
    "NAME_TO_TYPE", 
    "NT_QUEST", 
    "ONE_BONUS_QUEST", 
    "PERSONAL_MISSION", 
    "PERSONAL_QUEST", 
    "POTAPOV_QUEST", 
    "QUESTS_WITH_SHOP_BUTTON", 
    "QUEST_RANGE", 
    "QUEST_USE_FOR_C11N_PROGRESS", 
    "QUEST_WITHOUT_DYNAMIC_UPDATE", 
    "QUEST_WITH_DYNAMIC_CLIENT_DATA", 
    "RANKED_QUEST", 
    "REF_SYSTEM_QUEST_DEPRECATED", 
    "SHARED_QUESTS", 
    "TOKEN_QUEST", 
    "TUTORIAL", 
    "TYPE_TO_NAME"
  ], 
  "bases": []
}

### bonus_readers.FloatHolder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "as_integer_ratio", 
    "fromhex", 
    "hex", 
    "isMaterialized", 
    "is_integer", 
    "materialize", 
    "newval", 
    "rate"
  ], 
  "bases": [
    "__builtin__.float"
  ]
}

### bonus_readers.FloatHolder.as_integer_ratio

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bonus_readers.FloatHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/bonus_readers.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### bonus_readers.FloatHolder.fromhex

- Kind: method
- Signature: (cls, s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bonus_readers.FloatHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "s"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/bonus_readers.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### bonus_readers.FloatHolder.hex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bonus_readers.FloatHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/bonus_readers.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### bonus_readers.FloatHolder.isMaterialized

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bonus_readers.FloatHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/bonus_readers.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### bonus_readers.FloatHolder.is_integer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bonus_readers.FloatHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/bonus_readers.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### bonus_readers.FloatHolder.materialize

- Kind: method
- Signature: (self, substitutions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bonus_readers.FloatHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "substitutions"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/bonus_readers.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### bonus_readers.INVOICE_LIMITS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "BATTLE_PASS_POINTS", 
    "BERTHS_MAX", 
    "BLUEPRINTS_MAX", 
    "BPCOIN_MAX", 
    "CREDITS_MAX", 
    "CREW_SKINS", 
    "CRYSTAL_MAX", 
    "ENTITLEMENTS_MAX", 
    "EQUIP_COIN_MAX", 
    "EVENT_COIN_MAX", 
    "FORT_RESOURCE_MAX", 
    "FREEXP_MAX", 
    "GOLD_MAX", 
    "GOODIES_MAX", 
    "NON_PERMANENT_CUST_MAX", 
    "PERMANENT_CUST_MAX", 
    "PREMIUM_DAYS_MAX", 
    "RANKED_BONUS_BATTLES_MAX", 
    "RANKED_DAILY_BATTLES_MAX", 
    "SLOTS_MAX", 
    "TMAN_FREEXP_MAX", 
    "TMAN_SKILLS_MAX", 
    "TOKENS_MAX"
  ], 
  "bases": []
}

### bonus_readers.IntHolder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "bit_length", 
    "isMaterialized", 
    "materialize", 
    "newval", 
    "rate"
  ], 
  "bases": [
    "__builtin__.int"
  ]
}

### bonus_readers.IntHolder.bit_length

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bonus_readers.IntHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/bonus_readers.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### bonus_readers.IntHolder.isMaterialized

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bonus_readers.IntHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/bonus_readers.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### bonus_readers.IntHolder.materialize

- Kind: method
- Signature: (self, substitutions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bonus_readers.IntHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "substitutions"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/bonus_readers.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### bonus_readers.MAX_LOG_EXT_INFO_LEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### bonus_readers.NON_VEH_CD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### bonus_readers.NO_CREW_SKIN_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### bonus_readers.SeasonType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "COMMON_SEASONS", 
    "DESERT", 
    "EVENT", 
    "RANGE", 
    "REGULAR", 
    "SEASONS", 
    "SUMMER", 
    "UNDEFINED", 
    "WINTER", 
    "fromArenaKind"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### bonus_readers.SeasonType.fromArenaKind

- Kind: method
- Signature: (arenaKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bonus_readers.SeasonType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaKind"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_constants.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### bonus_readers.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### bonus_readers.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### bonus_readers._readEntitlementSection

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "section", 
      "checkLimit", 
      "readOp"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/bonus_readers.py", 
    "first_line": 1004, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### bonus_readers.bonusReaderLimitDecorator

- Kind: function
- Signature: (invoiceLimit, readFunction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "invoiceLimit", 
      "readFunction"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/bonus_readers.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### bonus_readers.checkAccountDossierOperation

- Kind: function
- Signature: (dossierType, blockName, recordName, opType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "dossierType", 
      "blockName", 
      "recordName", 
      "opType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/invoices_helpers.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### bonus_readers.checkLogExtInfoLen

- Kind: function
- Signature: (info, infoName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "info", 
      "infoName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/bonus_readers.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### bonus_readers.getBonusReaders

- Kind: function
- Signature: (bonusTypes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonusTypes"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/bonus_readers.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### bonus_readers.getSupportedBonuses

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/bonus_readers.py", 
    "first_line": 1618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### bonus_readers.getSupportedBonusesIdsNames

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/bonus_readers.py", 
    "first_line": 1629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### bonus_readers.isUniversalFragment

- Kind: function
- Signature: (maybeFragment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "maybeFragment"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/blueprints/FragmentTypes.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### bonus_readers.lmap

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "map(function, sequence[, sequence, ...]) -> list\n\nReturn a list of the results of applying the function to the items of\nthe argument sequence(s).  If more than one sequence is given, the\nfunction is called with an argument list consisting of the corresponding\nitem of each sequence, substituting None for missing values when not all\nsequences have the same length.  If the function is None, return a list of\nthe items of the sequence (or a list of tuples if more than one sequence).", 
    "kind": "native_callable"
  }
}

### bonus_readers.old_div

- Kind: function
- Signature: (a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/past/utils/__init__.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### bonus_readers.readBonusSection

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "bonusRange", 
      "section", 
      "eventType", 
      "checkLimit"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/common/bonus_readers.py", 
    "first_line": 1725, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### bonus_readers.readUTC

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "section", 
      "field", 
      "default"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/bonus_readers.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### bonus_readers.timeDataToUTC

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "timeData", 
      "default"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/bonus_readers.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### bonus_readers.validateCustomizationItem

- Kind: function
- Signature: (custData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "custData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/account_shared.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### bonus_readers.validateCustomizationQuestToken

- Kind: function
- Signature: (id, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "id", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/customization_quests_common.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### bonus_readers.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### bonus_readers.xrange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- bonus_readers.DailyQuestsLevels — INHERITS → __builtin__.object (Runtime class __bases__)
- bonus_readers.FloatHolder — DECLARES_METHOD → bonus_readers.FloatHolder.as_integer_ratio (Runtime class dictionary)
- bonus_readers.FloatHolder — DECLARES_METHOD → bonus_readers.FloatHolder.fromhex (Runtime class dictionary)
- bonus_readers.FloatHolder — DECLARES_METHOD → bonus_readers.FloatHolder.hex (Runtime class dictionary)
- bonus_readers.FloatHolder — DECLARES_METHOD → bonus_readers.FloatHolder.isMaterialized (Runtime class dictionary)
- bonus_readers.FloatHolder — DECLARES_METHOD → bonus_readers.FloatHolder.is_integer (Runtime class dictionary)
- bonus_readers.FloatHolder — DECLARES_METHOD → bonus_readers.FloatHolder.materialize (Runtime class dictionary)
- bonus_readers.FloatHolder — INHERITS → __builtin__.float (Runtime class __bases__)
- bonus_readers.IntHolder — DECLARES_METHOD → bonus_readers.IntHolder.bit_length (Runtime class dictionary)
- bonus_readers.IntHolder — DECLARES_METHOD → bonus_readers.IntHolder.isMaterialized (Runtime class dictionary)
- bonus_readers.IntHolder — DECLARES_METHOD → bonus_readers.IntHolder.materialize (Runtime class dictionary)
- bonus_readers.IntHolder — INHERITS → __builtin__.int (Runtime class __bases__)
- bonus_readers.SeasonType — DECLARES_METHOD → bonus_readers.SeasonType.fromArenaKind (Runtime class dictionary)
- bonus_readers.SeasonType — INHERITS → __builtin__.object (Runtime class __bases__)
- bonus_readers.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- bonus_readers.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- bonus_readers — EXPOSES_RUNTIME_INSTANCE → blueprints.BlueprintTypes.BlueprintTypes (Instance found in module global namespace)
- bonus_readers — IMPORTS → calendar (Runtime module namespace reference)
- bonus_readers — IMPORTS → dossiers2 (Runtime module namespace reference)
- bonus_readers — IMPORTS → items (Runtime module namespace reference)
- bonus_readers — IMPORTS → items.tankmen (Runtime module namespace reference)
- bonus_readers — IMPORTS → items.utils (Runtime module namespace reference)
- bonus_readers — IMPORTS → items.vehicles (Runtime module namespace reference)
- bonus_readers — IMPORTS → py2to3.compat.base64compat (Runtime module namespace reference)
- bonus_readers — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:51:00Z | runtime_introspection | Read-only REPL inventory: 42 symbols and 25 relationships.
