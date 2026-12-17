# dossiers2.custom.updaters runtime API

- Module: dossiers2.custom.updaters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:21Z
- Symbols: 59
- Resources: 0

## Runtime symbols

### dossiers2.custom.updaters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 59, 
  "attribute_names": [
    "ACCOUNT_DOSSIER_UPDATE_FUNCTION_TEMPLATE", 
    "ACCOUNT_DOSSIER_VERSION", 
    "AccountDossierVersionUpdater", 
    "CLAN_DOSSIER_UPDATE_FUNCTION_TEMPLATE", 
    "CLAN_DOSSIER_VERSION", 
    "CLUB_DOSSIER_UPDATE_FUNCTION_TEMPLATE", 
    "CLUB_DOSSIER_VERSION", 
    "ClanDossierVersionUpdater", 
    "ClubDossierVersionUpdater", 
    "DossierVersionUpdaterBase", 
    "LOG_DEBUG_DEV", 
    "RATED7X7_DOSSIER_UPDATE_FUNCTION_TEMPLATE", 
    "RATED7X7_DOSSIER_VERSION", 
    "RECORD_CONFIGS", 
    "Rated7x7DossierVersionUpdater", 
    "TANKMAN_DOSSIER_UPDATE_FUNCTION_TEMPLATE", 
    "TANKMAN_DOSSIER_VERSION", 
    "TankmanDossierVersionUpdater", 
    "VEHICLE_DOSSIER_MINIMAL_SUPPORTED_VERSION", 
    "VEHICLE_DOSSIER_UPDATE_FUNCTION_TEMPLATE", 
    "VEHICLE_DOSSIER_VERSION", 
    "VehicleDossierVersionUpdater", 
    "VersionUpdaterBase", 
    "_count7x7awards", 
    "_countBattleHeroesBasedOn7x7Medals", 
    "_medalKayClass", 
    "_rankedAchievmentClass", 
    "absolute_import", 
    "addBlock", 
    "addRecords", 
    "addSeasonRecord", 
    "archiveCutSeasons", 
    "archiveMaxSeasons", 
    "archiveSeasons", 
    "division", 
    "dossiers2", 
    "getBinarySetValue", 
    "getBlockCompDescr", 
    "getBlockSize", 
    "getDictBlockRecordValues", 
    "getHeader", 
    "getNewBinarySetBlockValues", 
    "getNewStaticSizeBlockValues", 
    "getStaticSizeBlockRecordValues", 
    "partial", 
    "removeBlock", 
    "removeRecords", 
    "setBlockCompDescr", 
    "setStaticSizeBlockRecordValues", 
    "setVersion", 
    "singleton", 
    "struct", 
    "sys", 
    "updateBinaryBlockRecords", 
    "updateDictRecords", 
    "updateStaticSizeBlockRecords", 
    "viewitems", 
    "viewvalues", 
    "xrange"
  ]
}

### dossiers2.custom.updaters.ACCOUNT_DOSSIER_UPDATE_FUNCTION_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### dossiers2.custom.updaters.ACCOUNT_DOSSIER_VERSION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### dossiers2.custom.updaters.AccountDossierVersionUpdater

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_updaters", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_template", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_module", 
      "type": "__builtin__.module"
    }, 
    {
      "name": "_latestVersion", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_DossierVersionUpdaterBase__logID", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_startVersion", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "dossiers2.custom.updaters.AccountDossierVersionUpdater"
}

### dossiers2.custom.updaters.CLAN_DOSSIER_UPDATE_FUNCTION_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### dossiers2.custom.updaters.CLAN_DOSSIER_VERSION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### dossiers2.custom.updaters.CLUB_DOSSIER_UPDATE_FUNCTION_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### dossiers2.custom.updaters.CLUB_DOSSIER_VERSION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### dossiers2.custom.updaters.ClanDossierVersionUpdater

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_updaters", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_template", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_module", 
      "type": "__builtin__.module"
    }, 
    {
      "name": "_latestVersion", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_DossierVersionUpdaterBase__logID", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_startVersion", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "dossiers2.custom.updaters.ClanDossierVersionUpdater"
}

### dossiers2.custom.updaters.ClubDossierVersionUpdater

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_updaters", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_template", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_module", 
      "type": "__builtin__.module"
    }, 
    {
      "name": "_latestVersion", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_DossierVersionUpdaterBase__logID", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_startVersion", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "dossiers2.custom.updaters.ClubDossierVersionUpdater"
}

### dossiers2.custom.updaters.DossierVersionUpdaterBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "updateVersion"
  ], 
  "bases": [
    "VersionUpdater.VersionUpdaterBase"
  ]
}

### dossiers2.custom.updaters.DossierVersionUpdaterBase.updateVersion

- Kind: method
- Signature: (self, currentVersion, compDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.updaters.DossierVersionUpdaterBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currentVersion", 
      "compDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/custom/updaters.py", 
    "first_line": 7583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.updaters.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### dossiers2.custom.updaters.RATED7X7_DOSSIER_UPDATE_FUNCTION_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### dossiers2.custom.updaters.RATED7X7_DOSSIER_VERSION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### dossiers2.custom.updaters.Rated7x7DossierVersionUpdater

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_updaters", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_template", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_module", 
      "type": "__builtin__.module"
    }, 
    {
      "name": "_latestVersion", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_DossierVersionUpdaterBase__logID", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_startVersion", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "dossiers2.custom.updaters.Rated7x7DossierVersionUpdater"
}

### dossiers2.custom.updaters.TANKMAN_DOSSIER_UPDATE_FUNCTION_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### dossiers2.custom.updaters.TANKMAN_DOSSIER_VERSION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### dossiers2.custom.updaters.TankmanDossierVersionUpdater

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_updaters", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_template", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_module", 
      "type": "__builtin__.module"
    }, 
    {
      "name": "_latestVersion", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_DossierVersionUpdaterBase__logID", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_startVersion", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "dossiers2.custom.updaters.TankmanDossierVersionUpdater"
}

### dossiers2.custom.updaters.VEHICLE_DOSSIER_MINIMAL_SUPPORTED_VERSION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### dossiers2.custom.updaters.VEHICLE_DOSSIER_UPDATE_FUNCTION_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### dossiers2.custom.updaters.VEHICLE_DOSSIER_VERSION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### dossiers2.custom.updaters.VehicleDossierVersionUpdater

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_updaters", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_template", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_module", 
      "type": "__builtin__.module"
    }, 
    {
      "name": "_latestVersion", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_DossierVersionUpdaterBase__logID", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_startVersion", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "dossiers2.custom.updaters.VehicleDossierVersionUpdater"
}

### dossiers2.custom.updaters.VersionUpdaterBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_VersionUpdaterBase__buildUpdaters", 
    "_VersionUpdaterBase__getUpdaters", 
    "_updateToLatestVersion", 
    "latestVersion"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dossiers2.custom.updaters.VersionUpdaterBase._VersionUpdaterBase__buildUpdaters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.updaters.VersionUpdaterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/VersionUpdater.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.updaters.VersionUpdaterBase._VersionUpdaterBase__getUpdaters

- Kind: method
- Signature: (self, startVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.updaters.VersionUpdaterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "startVersion"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/VersionUpdater.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.updaters.VersionUpdaterBase._updateToLatestVersion

- Kind: method
- Signature: (self, versionOrGetter, checkerForCallback, logID, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.custom.updaters.VersionUpdaterBase", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "versionOrGetter", 
      "checkerForCallback", 
      "logID"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/VersionUpdater.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### dossiers2.custom.updaters.VersionUpdaterBase.latestVersion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dossiers2.custom.updaters.VersionUpdaterBase"
}

### dossiers2.custom.updaters._count7x7awards

- Kind: function
- Signature: (ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "ctx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/custom/updaters.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.updaters._countBattleHeroesBasedOn7x7Medals

- Kind: function
- Signature: (ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "ctx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/custom/updaters.py", 
    "first_line": 1321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.updaters._medalKayClass

- Kind: function
- Signature: (battleHeroes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "battleHeroes"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/custom/updaters.py", 
    "first_line": 1337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.updaters._rankedAchievmentClass

- Kind: function
- Signature: (counter, achievmentName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "counter", 
      "achievmentName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/custom/updaters.py", 
    "first_line": 2645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.updaters.addBlock

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "updateCtx", 
      "block", 
      "blockFormat", 
      "blockValues"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/dossiers2/common/updater_utils.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.updaters.addRecords

- Kind: function
- Signature: (updateCtx, block, recordFormats, defaults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "updateCtx", 
      "block", 
      "recordFormats", 
      "defaults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/updater_utils.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.updaters.addSeasonRecord

- Kind: function
- Signature: (updateCtx, seasonKey, fields, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "updateCtx", 
      "seasonKey", 
      "fields", 
      "values"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/custom/comp7_helpers.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.updaters.archiveCutSeasons

- Kind: function
- Signature: (archiveName, seasonsNumber, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "archiveName", 
      "seasonsNumber", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/custom/comp7_helpers.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.updaters.archiveMaxSeasons

- Kind: function
- Signature: (archiveName, seasonsNumber, ctx, maxSeasonsPacking)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "archiveName", 
      "seasonsNumber", 
      "ctx", 
      "maxSeasonsPacking"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/custom/comp7_helpers.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.updaters.archiveSeasons

- Kind: function
- Signature: (archiveName, seasonsNumber, ctx, seasonsPacking, seasonsNewPacking)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "archiveName", 
      "seasonsNumber", 
      "ctx", 
      "seasonsPacking", 
      "seasonsNewPacking"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/custom/comp7_helpers.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.updaters.getBinarySetValue

- Kind: function
- Signature: (updateCtx, block, byteNum, bitNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "updateCtx", 
      "block", 
      "byteNum", 
      "bitNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/updater_utils.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.updaters.getBlockCompDescr

- Kind: function
- Signature: (updateCtx, block)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "updateCtx", 
      "block"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/updater_utils.py", 
    "first_line": 622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.updaters.getBlockSize

- Kind: function
- Signature: (updateCtx, block)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "updateCtx", 
      "block"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/updater_utils.py", 
    "first_line": 615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.updaters.getDictBlockRecordValues

- Kind: function
- Signature: (updateCtx, block, keyFormat, valueFormat)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "updateCtx", 
      "block", 
      "keyFormat", 
      "valueFormat"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/updater_utils.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.updaters.getHeader

- Kind: function
- Signature: (updateCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "updateCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/updater_utils.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.updaters.getNewBinarySetBlockValues

- Kind: function
- Signature: (layout, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "layout", 
      "values"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/updater_utils.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.updaters.getNewStaticSizeBlockValues

- Kind: function
- Signature: (layoutWithFormat, defaults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "layoutWithFormat", 
      "defaults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/updater_utils.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.updaters.getStaticSizeBlockRecordValues

- Kind: function
- Signature: (updateCtx, block, recordsPacking)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "updateCtx", 
      "block", 
      "recordsPacking"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/updater_utils.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.updaters.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dossiers2.custom.updaters.removeBlock

- Kind: function
- Signature: (updateCtx, block)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "updateCtx", 
      "block"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/updater_utils.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.updaters.removeRecords

- Kind: function
- Signature: (updateCtx, block, recordsPacking)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "updateCtx", 
      "block", 
      "recordsPacking"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/updater_utils.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.updaters.setBlockCompDescr

- Kind: function
- Signature: (updateCtx, block, blockCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "updateCtx", 
      "block", 
      "blockCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/updater_utils.py", 
    "first_line": 643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.updaters.setStaticSizeBlockRecordValues

- Kind: function
- Signature: (updateCtx, block, recordsPacking, recordsValues)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "updateCtx", 
      "block", 
      "recordsPacking", 
      "recordsValues"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/updater_utils.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.updaters.setVersion

- Kind: function
- Signature: (updateCtx, version)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "updateCtx", 
      "version"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/updater_utils.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.updaters.singleton

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.updaters.updateBinaryBlockRecords

- Kind: function
- Signature: (updateCtx, block, records)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "updateCtx", 
      "block", 
      "records"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/updater_utils.py", 
    "first_line": 533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.updaters.updateDictRecords

- Kind: function
- Signature: (updateCtx, block, keyFormat, valueFormat, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "updateCtx", 
      "block", 
      "keyFormat", 
      "valueFormat", 
      "values"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/updater_utils.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.updaters.updateStaticSizeBlockRecords

- Kind: function
- Signature: (updateCtx, block, records)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "updateCtx", 
      "block", 
      "records"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/updater_utils.py", 
    "first_line": 487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.updaters.viewitems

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

### dossiers2.custom.updaters.viewvalues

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
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dossiers2.custom.updaters.xrange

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

- dossiers2.custom.updaters.DossierVersionUpdaterBase — DECLARES_METHOD → dossiers2.custom.updaters.DossierVersionUpdaterBase.updateVersion (Runtime class dictionary)
- dossiers2.custom.updaters.DossierVersionUpdaterBase — INHERITS → VersionUpdater.VersionUpdaterBase (Runtime class __bases__)
- dossiers2.custom.updaters.VersionUpdaterBase — DECLARES_METHOD → dossiers2.custom.updaters.VersionUpdaterBase._VersionUpdaterBase__buildUpdaters (Runtime class dictionary)
- dossiers2.custom.updaters.VersionUpdaterBase — DECLARES_METHOD → dossiers2.custom.updaters.VersionUpdaterBase._VersionUpdaterBase__getUpdaters (Runtime class dictionary)
- dossiers2.custom.updaters.VersionUpdaterBase — DECLARES_METHOD → dossiers2.custom.updaters.VersionUpdaterBase._updateToLatestVersion (Runtime class dictionary)
- dossiers2.custom.updaters.VersionUpdaterBase — DECLARES_PROPERTY → dossiers2.custom.updaters.VersionUpdaterBase.latestVersion (Runtime property descriptor)
- dossiers2.custom.updaters.VersionUpdaterBase — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.custom.updaters.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.custom.updaters.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.custom.updaters — EXPOSES_RUNTIME_INSTANCE → dossiers2.custom.updaters.AccountDossierVersionUpdater (Instance found in module global namespace)
- dossiers2.custom.updaters — EXPOSES_RUNTIME_INSTANCE → dossiers2.custom.updaters.ClanDossierVersionUpdater (Instance found in module global namespace)
- dossiers2.custom.updaters — EXPOSES_RUNTIME_INSTANCE → dossiers2.custom.updaters.ClubDossierVersionUpdater (Instance found in module global namespace)
- dossiers2.custom.updaters — EXPOSES_RUNTIME_INSTANCE → dossiers2.custom.updaters.Rated7x7DossierVersionUpdater (Instance found in module global namespace)
- dossiers2.custom.updaters — EXPOSES_RUNTIME_INSTANCE → dossiers2.custom.updaters.TankmanDossierVersionUpdater (Instance found in module global namespace)
- dossiers2.custom.updaters — EXPOSES_RUNTIME_INSTANCE → dossiers2.custom.updaters.VehicleDossierVersionUpdater (Instance found in module global namespace)
- dossiers2.custom.updaters — IMPORTS → dossiers2 (Runtime module namespace reference)
- dossiers2.custom.updaters — IMPORTS → struct (Runtime module namespace reference)
- dossiers2.custom.updaters — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:21Z | runtime_introspection | Read-only REPL inventory: 59 symbols and 18 relationships.
