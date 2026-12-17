# account_helpers.dog_tags runtime API

- Module: account_helpers.dog_tags
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:12Z
- Symbols: 90
- Resources: 0

## Runtime symbols

### account_helpers.dog_tags

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "AccountCommands", 
    "AccountSyncData", 
    "BigWorld", 
    "DT_PDATA_KEY", 
    "DisplayableDogTag", 
    "DogTagComponent", 
    "DogTags", 
    "Event", 
    "ExtraDataStorage", 
    "PlayerDogTag", 
    "PlayerDogTagStorage", 
    "ProgressStorage", 
    "Settings", 
    "UnlockedComponentsStorage", 
    "_logger", 
    "absolute_import", 
    "componentConfigAdapter", 
    "iteritems", 
    "logging", 
    "partial", 
    "settings_constants", 
    "synchronizeDicts", 
    "typing", 
    "userSettings"
  ]
}

### account_helpers.dog_tags.AccountSyncData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_AccountSyncData__clearPersistentCache", 
    "_AccountSyncData__getNextSyncID", 
    "_AccountSyncData__notifySubscribers", 
    "_AccountSyncData__onSyncComplete", 
    "_AccountSyncData__onSyncResponse", 
    "_AccountSyncData__savePersistentCache", 
    "_AccountSyncData__sendSyncRequest", 
    "_resynchronize", 
    "_synchronize", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "setAccount", 
    "updatePersistentCache", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.dog_tags.AccountSyncData._AccountSyncData__clearPersistentCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.AccountSyncData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSyncData.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.AccountSyncData._AccountSyncData__getNextSyncID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.AccountSyncData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSyncData.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.AccountSyncData._AccountSyncData__notifySubscribers

- Kind: method
- Signature: (self, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.AccountSyncData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resultID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSyncData.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.AccountSyncData._AccountSyncData__onSyncComplete

- Kind: method
- Signature: (self, syncID, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.AccountSyncData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "syncID", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSyncData.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.AccountSyncData._AccountSyncData__onSyncResponse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.AccountSyncData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "syncID", 
      "resultID", 
      "ext"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSyncData.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.AccountSyncData._AccountSyncData__savePersistentCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.AccountSyncData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSyncData.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.AccountSyncData._AccountSyncData__sendSyncRequest

- Kind: method
- Signature: (self, rqID, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.AccountSyncData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rqID", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSyncData.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.AccountSyncData._resynchronize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.AccountSyncData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSyncData.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.AccountSyncData._synchronize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.AccountSyncData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSyncData.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.AccountSyncData.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.AccountSyncData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSyncData.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.AccountSyncData.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.AccountSyncData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSyncData.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.AccountSyncData.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.AccountSyncData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "account"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSyncData.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.AccountSyncData.updatePersistentCache

- Kind: method
- Signature: (self, ext, isFullSync)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.AccountSyncData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ext", 
      "isFullSync"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSyncData.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.AccountSyncData.waitForSync

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.AccountSyncData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSyncData.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.DT_PDATA_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### account_helpers.dog_tags.DisplayableDogTag

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "fromDict", 
    "getClanTag", 
    "getComponentByType", 
    "getNickName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.dog_tags.DisplayableDogTag.fromDict

- Kind: method
- Signature: (dtDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.DisplayableDogTag", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dtDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/player_dog_tag.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.DisplayableDogTag.getClanTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.DisplayableDogTag", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/player_dog_tag.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.DisplayableDogTag.getComponentByType

- Kind: method
- Signature: (self, viewType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.DisplayableDogTag", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/player_dog_tag.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.DisplayableDogTag.getNickName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.DisplayableDogTag", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/player_dog_tag.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.DogTagComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "compId", 
    "componentDefinition", 
    "grade", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.dog_tags.DogTagComponent.compId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.dog_tags.DogTagComponent"
}

### account_helpers.dog_tags.DogTagComponent.componentDefinition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.dog_tags.DogTagComponent"
}

### account_helpers.dog_tags.DogTagComponent.grade

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.dog_tags.DogTagComponent"
}

### account_helpers.dog_tags.DogTagComponent.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.dog_tags.DogTagComponent"
}

### account_helpers.dog_tags.DogTags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_DogTags__handleResetNotifications", 
    "_DogTags__handleSynchNotifications", 
    "_DogTags__onGetCacheResponse", 
    "_DogTags__onUpdatePlayerDTCmdResponseReceived", 
    "_makeDisplayableDT", 
    "equipDT", 
    "getCache", 
    "getComponentProgress", 
    "getDisplayableDT", 
    "getDisplayableDTForComponents", 
    "getDogTagComponentForAccount", 
    "getSkillData", 
    "getUnlockedComps", 
    "getUnseenComps", 
    "getUnseenCoupledComps", 
    "getUnseenCustomizableComps", 
    "isSynchronized", 
    "lockComponentsDev", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "setAccount", 
    "setProgressDev", 
    "synchronize", 
    "unlockAllComponentsDev", 
    "unlockComponentsDev", 
    "updatePlayerDT", 
    "updateSetting", 
    "updateSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.dog_tags.DogTags._DogTags__handleResetNotifications

- Kind: method
- Signature: (self, resetData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.DogTags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resetData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.DogTags._DogTags__handleSynchNotifications

- Kind: method
- Signature: (self, dogTagsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.DogTags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dogTagsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.DogTags._DogTags__onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.DogTags", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "resultID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.DogTags._DogTags__onUpdatePlayerDTCmdResponseReceived

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.DogTags", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "resultID", 
      "requestID", 
      "errorStr", 
      "errorMsg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.DogTags._makeDisplayableDT

- Kind: method
- Signature: (clanProfile, playerDT)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.DogTags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "clanProfile", 
      "playerDT"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.DogTags.equipDT

- Kind: method
- Signature: (background, engraving)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.DogTags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "background", 
      "engraving"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.DogTags.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.DogTags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.DogTags.getComponentProgress

- Kind: method
- Signature: (self, compId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.DogTags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.DogTags.getDisplayableDT

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.DogTags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanProfile"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.DogTags.getDisplayableDTForComponents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.DogTags", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "compIds", 
      "clanProfile"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.DogTags.getDogTagComponentForAccount

- Kind: method
- Signature: (self, compId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.DogTags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.DogTags.getSkillData

- Kind: method
- Signature: (self, compId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.DogTags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.DogTags.getUnlockedComps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.DogTags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.DogTags.getUnseenComps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.DogTags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.DogTags.getUnseenCoupledComps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.DogTags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.DogTags.getUnseenCustomizableComps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.DogTags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.DogTags.isSynchronized

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.DogTags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.DogTags.lockComponentsDev

- Kind: method
- Signature: (self, componentIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.DogTags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentIds"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.DogTags.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.DogTags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.DogTags.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.DogTags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.DogTags.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.DogTags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "account"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.DogTags.setProgressDev

- Kind: method
- Signature: (self, compId, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.DogTags", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "compId", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.DogTags.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.DogTags", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isFullSync", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.DogTags.unlockAllComponentsDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.DogTags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.DogTags.unlockComponentsDev

- Kind: method
- Signature: (self, componentIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.DogTags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentIds"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.DogTags.updatePlayerDT

- Kind: method
- Signature: (self, backgroundId, engravingId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.DogTags", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "backgroundId", 
      "engravingId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.DogTags.updateSetting

- Kind: method
- Signature: (self, setting, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.DogTags", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "setting", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.DogTags.updateSettings

- Kind: method
- Signature: (self, showVictimsDogTag, showDogTagToKiller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.DogTags", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "showVictimsDogTag", 
      "showDogTagToKiller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### account_helpers.dog_tags.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.ExtraDataStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "default", 
    "empty", 
    "getSkillData", 
    "key", 
    "skillDataKey"
  ], 
  "bases": [
    "dog_tags_common.dog_tags_storage.Storage"
  ]
}

### account_helpers.dog_tags.ExtraDataStorage.default

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.ExtraDataStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.ExtraDataStorage.empty

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.ExtraDataStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.ExtraDataStorage.getSkillData

- Kind: method
- Signature: (self, compId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.ExtraDataStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.PlayerDogTag

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "fromDict", 
    "getComponentByType", 
    "getComponentIter", 
    "toDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.dog_tags.PlayerDogTag.fromDict

- Kind: method
- Signature: (dtDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.PlayerDogTag", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dtDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/player_dog_tag.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.PlayerDogTag.getComponentByType

- Kind: method
- Signature: (self, viewType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.PlayerDogTag", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/player_dog_tag.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.PlayerDogTag.getComponentIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.PlayerDogTag", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/player_dog_tag.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.PlayerDogTag.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.PlayerDogTag", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/player_dog_tag.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.PlayerDogTagStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "buildComponentForAccount", 
    "buildPlayerDogTag", 
    "default", 
    "empty", 
    "get", 
    "getData", 
    "key"
  ], 
  "bases": [
    "dog_tags_common.dog_tags_storage.Storage"
  ]
}

### account_helpers.dog_tags.PlayerDogTagStorage.buildComponentForAccount

- Kind: method
- Signature: (self, compId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.PlayerDogTagStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.PlayerDogTagStorage.buildPlayerDogTag

- Kind: method
- Signature: (self, compIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.PlayerDogTagStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compIds"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.PlayerDogTagStorage.default

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.PlayerDogTagStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.PlayerDogTagStorage.empty

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.PlayerDogTagStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.PlayerDogTagStorage.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.PlayerDogTagStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.PlayerDogTagStorage.getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.PlayerDogTagStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.ProgressStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "default", 
    "empty", 
    "get", 
    "getAllItems", 
    "key"
  ], 
  "bases": [
    "dog_tags_common.dog_tags_storage.Storage"
  ]
}

### account_helpers.dog_tags.ProgressStorage.default

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.ProgressStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.ProgressStorage.empty

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.ProgressStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.ProgressStorage.get

- Kind: method
- Signature: (self, compId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.ProgressStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.ProgressStorage.getAllItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.ProgressStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.Settings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "SHOW_DT_TO_KILLER", 
    "SHOW_VICTIMS_DT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### account_helpers.dog_tags.UnlockedComponentsStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "default", 
    "empty", 
    "getAll", 
    "isUnlocked", 
    "key"
  ], 
  "bases": [
    "dog_tags_common.dog_tags_storage.Storage"
  ]
}

### account_helpers.dog_tags.UnlockedComponentsStorage.default

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.UnlockedComponentsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.UnlockedComponentsStorage.empty

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.UnlockedComponentsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.UnlockedComponentsStorage.getAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.UnlockedComponentsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags.UnlockedComponentsStorage.isUnlocked

- Kind: method
- Signature: (self, compId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.dog_tags.UnlockedComponentsStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.dog_tags._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### account_helpers.dog_tags.componentConfigAdapter

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "_components", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_types", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_components_d", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_types_d", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_defaults", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_defaultAnimatedDogTag", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_startingDogTag", 
      "type": "dog_tags_common.config.dog_tag_framework.StartingComponents"
    }, 
    {
      "name": "_defaults_d", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "dog_tags_common.components_config._ComponentConfigAdapter"
}

### account_helpers.dog_tags.iteritems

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
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### account_helpers.dog_tags.partial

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

### account_helpers.dog_tags.synchronizeDicts

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "diff", 
      "cache", 
      "parentKey", 
      "changeList", 
      "defaultCacheType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "<default:__builtin__.type>"
    ], 
    "filename": "scripts/client_common/shared_utils/account_helpers/diff_utils.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- account_helpers.dog_tags.AccountSyncData — DECLARES_METHOD → account_helpers.dog_tags.AccountSyncData._AccountSyncData__clearPersistentCache (Runtime class dictionary)
- account_helpers.dog_tags.AccountSyncData — DECLARES_METHOD → account_helpers.dog_tags.AccountSyncData._AccountSyncData__getNextSyncID (Runtime class dictionary)
- account_helpers.dog_tags.AccountSyncData — DECLARES_METHOD → account_helpers.dog_tags.AccountSyncData._AccountSyncData__notifySubscribers (Runtime class dictionary)
- account_helpers.dog_tags.AccountSyncData — DECLARES_METHOD → account_helpers.dog_tags.AccountSyncData._AccountSyncData__onSyncComplete (Runtime class dictionary)
- account_helpers.dog_tags.AccountSyncData — DECLARES_METHOD → account_helpers.dog_tags.AccountSyncData._AccountSyncData__onSyncResponse (Runtime class dictionary)
- account_helpers.dog_tags.AccountSyncData — DECLARES_METHOD → account_helpers.dog_tags.AccountSyncData._AccountSyncData__savePersistentCache (Runtime class dictionary)
- account_helpers.dog_tags.AccountSyncData — DECLARES_METHOD → account_helpers.dog_tags.AccountSyncData._AccountSyncData__sendSyncRequest (Runtime class dictionary)
- account_helpers.dog_tags.AccountSyncData — DECLARES_METHOD → account_helpers.dog_tags.AccountSyncData._resynchronize (Runtime class dictionary)
- account_helpers.dog_tags.AccountSyncData — DECLARES_METHOD → account_helpers.dog_tags.AccountSyncData._synchronize (Runtime class dictionary)
- account_helpers.dog_tags.AccountSyncData — DECLARES_METHOD → account_helpers.dog_tags.AccountSyncData.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.dog_tags.AccountSyncData — DECLARES_METHOD → account_helpers.dog_tags.AccountSyncData.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.dog_tags.AccountSyncData — DECLARES_METHOD → account_helpers.dog_tags.AccountSyncData.setAccount (Runtime class dictionary)
- account_helpers.dog_tags.AccountSyncData — DECLARES_METHOD → account_helpers.dog_tags.AccountSyncData.updatePersistentCache (Runtime class dictionary)
- account_helpers.dog_tags.AccountSyncData — DECLARES_METHOD → account_helpers.dog_tags.AccountSyncData.waitForSync (Runtime class dictionary)
- account_helpers.dog_tags.AccountSyncData — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.dog_tags.DisplayableDogTag — DECLARES_METHOD → account_helpers.dog_tags.DisplayableDogTag.fromDict (Runtime class dictionary)
- account_helpers.dog_tags.DisplayableDogTag — DECLARES_METHOD → account_helpers.dog_tags.DisplayableDogTag.getClanTag (Runtime class dictionary)
- account_helpers.dog_tags.DisplayableDogTag — DECLARES_METHOD → account_helpers.dog_tags.DisplayableDogTag.getComponentByType (Runtime class dictionary)
- account_helpers.dog_tags.DisplayableDogTag — DECLARES_METHOD → account_helpers.dog_tags.DisplayableDogTag.getNickName (Runtime class dictionary)
- account_helpers.dog_tags.DisplayableDogTag — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.dog_tags.DogTagComponent — DECLARES_PROPERTY → account_helpers.dog_tags.DogTagComponent.compId (Runtime property descriptor)
- account_helpers.dog_tags.DogTagComponent — DECLARES_PROPERTY → account_helpers.dog_tags.DogTagComponent.componentDefinition (Runtime property descriptor)
- account_helpers.dog_tags.DogTagComponent — DECLARES_PROPERTY → account_helpers.dog_tags.DogTagComponent.grade (Runtime property descriptor)
- account_helpers.dog_tags.DogTagComponent — DECLARES_PROPERTY → account_helpers.dog_tags.DogTagComponent.value (Runtime property descriptor)
- account_helpers.dog_tags.DogTagComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.dog_tags.DogTags — DECLARES_METHOD → account_helpers.dog_tags.DogTags._DogTags__handleResetNotifications (Runtime class dictionary)
- account_helpers.dog_tags.DogTags — DECLARES_METHOD → account_helpers.dog_tags.DogTags._DogTags__handleSynchNotifications (Runtime class dictionary)
- account_helpers.dog_tags.DogTags — DECLARES_METHOD → account_helpers.dog_tags.DogTags._DogTags__onGetCacheResponse (Runtime class dictionary)
- account_helpers.dog_tags.DogTags — DECLARES_METHOD → account_helpers.dog_tags.DogTags._DogTags__onUpdatePlayerDTCmdResponseReceived (Runtime class dictionary)
- account_helpers.dog_tags.DogTags — DECLARES_METHOD → account_helpers.dog_tags.DogTags._makeDisplayableDT (Runtime class dictionary)
- account_helpers.dog_tags.DogTags — DECLARES_METHOD → account_helpers.dog_tags.DogTags.equipDT (Runtime class dictionary)
- account_helpers.dog_tags.DogTags — DECLARES_METHOD → account_helpers.dog_tags.DogTags.getCache (Runtime class dictionary)
- account_helpers.dog_tags.DogTags — DECLARES_METHOD → account_helpers.dog_tags.DogTags.getComponentProgress (Runtime class dictionary)
- account_helpers.dog_tags.DogTags — DECLARES_METHOD → account_helpers.dog_tags.DogTags.getDisplayableDT (Runtime class dictionary)
- account_helpers.dog_tags.DogTags — DECLARES_METHOD → account_helpers.dog_tags.DogTags.getDisplayableDTForComponents (Runtime class dictionary)
- account_helpers.dog_tags.DogTags — DECLARES_METHOD → account_helpers.dog_tags.DogTags.getDogTagComponentForAccount (Runtime class dictionary)
- account_helpers.dog_tags.DogTags — DECLARES_METHOD → account_helpers.dog_tags.DogTags.getSkillData (Runtime class dictionary)
- account_helpers.dog_tags.DogTags — DECLARES_METHOD → account_helpers.dog_tags.DogTags.getUnlockedComps (Runtime class dictionary)
- account_helpers.dog_tags.DogTags — DECLARES_METHOD → account_helpers.dog_tags.DogTags.getUnseenComps (Runtime class dictionary)
- account_helpers.dog_tags.DogTags — DECLARES_METHOD → account_helpers.dog_tags.DogTags.getUnseenCoupledComps (Runtime class dictionary)
- account_helpers.dog_tags.DogTags — DECLARES_METHOD → account_helpers.dog_tags.DogTags.getUnseenCustomizableComps (Runtime class dictionary)
- account_helpers.dog_tags.DogTags — DECLARES_METHOD → account_helpers.dog_tags.DogTags.isSynchronized (Runtime class dictionary)
- account_helpers.dog_tags.DogTags — DECLARES_METHOD → account_helpers.dog_tags.DogTags.lockComponentsDev (Runtime class dictionary)
- account_helpers.dog_tags.DogTags — DECLARES_METHOD → account_helpers.dog_tags.DogTags.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.dog_tags.DogTags — DECLARES_METHOD → account_helpers.dog_tags.DogTags.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.dog_tags.DogTags — DECLARES_METHOD → account_helpers.dog_tags.DogTags.setAccount (Runtime class dictionary)
- account_helpers.dog_tags.DogTags — DECLARES_METHOD → account_helpers.dog_tags.DogTags.setProgressDev (Runtime class dictionary)
- account_helpers.dog_tags.DogTags — DECLARES_METHOD → account_helpers.dog_tags.DogTags.synchronize (Runtime class dictionary)
- account_helpers.dog_tags.DogTags — DECLARES_METHOD → account_helpers.dog_tags.DogTags.unlockAllComponentsDev (Runtime class dictionary)
- account_helpers.dog_tags.DogTags — DECLARES_METHOD → account_helpers.dog_tags.DogTags.unlockComponentsDev (Runtime class dictionary)
- account_helpers.dog_tags.DogTags — DECLARES_METHOD → account_helpers.dog_tags.DogTags.updatePlayerDT (Runtime class dictionary)
- account_helpers.dog_tags.DogTags — DECLARES_METHOD → account_helpers.dog_tags.DogTags.updateSetting (Runtime class dictionary)
- account_helpers.dog_tags.DogTags — DECLARES_METHOD → account_helpers.dog_tags.DogTags.updateSettings (Runtime class dictionary)
- account_helpers.dog_tags.DogTags — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.dog_tags.Event — DECLARES_METHOD → account_helpers.dog_tags.Event.clear (Runtime class dictionary)
- account_helpers.dog_tags.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- account_helpers.dog_tags.ExtraDataStorage — DECLARES_METHOD → account_helpers.dog_tags.ExtraDataStorage.default (Runtime class dictionary)
- account_helpers.dog_tags.ExtraDataStorage — DECLARES_METHOD → account_helpers.dog_tags.ExtraDataStorage.empty (Runtime class dictionary)
- account_helpers.dog_tags.ExtraDataStorage — DECLARES_METHOD → account_helpers.dog_tags.ExtraDataStorage.getSkillData (Runtime class dictionary)
- account_helpers.dog_tags.ExtraDataStorage — INHERITS → dog_tags_common.dog_tags_storage.Storage (Runtime class __bases__)
- account_helpers.dog_tags.PlayerDogTagStorage — DECLARES_METHOD → account_helpers.dog_tags.PlayerDogTagStorage.buildComponentForAccount (Runtime class dictionary)
- account_helpers.dog_tags.PlayerDogTagStorage — DECLARES_METHOD → account_helpers.dog_tags.PlayerDogTagStorage.buildPlayerDogTag (Runtime class dictionary)
- account_helpers.dog_tags.PlayerDogTagStorage — DECLARES_METHOD → account_helpers.dog_tags.PlayerDogTagStorage.default (Runtime class dictionary)
- account_helpers.dog_tags.PlayerDogTagStorage — DECLARES_METHOD → account_helpers.dog_tags.PlayerDogTagStorage.empty (Runtime class dictionary)
- account_helpers.dog_tags.PlayerDogTagStorage — DECLARES_METHOD → account_helpers.dog_tags.PlayerDogTagStorage.get (Runtime class dictionary)
- account_helpers.dog_tags.PlayerDogTagStorage — DECLARES_METHOD → account_helpers.dog_tags.PlayerDogTagStorage.getData (Runtime class dictionary)
- account_helpers.dog_tags.PlayerDogTagStorage — INHERITS → dog_tags_common.dog_tags_storage.Storage (Runtime class __bases__)
- account_helpers.dog_tags.PlayerDogTag — DECLARES_METHOD → account_helpers.dog_tags.PlayerDogTag.fromDict (Runtime class dictionary)
- account_helpers.dog_tags.PlayerDogTag — DECLARES_METHOD → account_helpers.dog_tags.PlayerDogTag.getComponentByType (Runtime class dictionary)
- account_helpers.dog_tags.PlayerDogTag — DECLARES_METHOD → account_helpers.dog_tags.PlayerDogTag.getComponentIter (Runtime class dictionary)
- account_helpers.dog_tags.PlayerDogTag — DECLARES_METHOD → account_helpers.dog_tags.PlayerDogTag.toDict (Runtime class dictionary)
- account_helpers.dog_tags.PlayerDogTag — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.dog_tags.ProgressStorage — DECLARES_METHOD → account_helpers.dog_tags.ProgressStorage.default (Runtime class dictionary)
- account_helpers.dog_tags.ProgressStorage — DECLARES_METHOD → account_helpers.dog_tags.ProgressStorage.empty (Runtime class dictionary)
- account_helpers.dog_tags.ProgressStorage — DECLARES_METHOD → account_helpers.dog_tags.ProgressStorage.get (Runtime class dictionary)
- account_helpers.dog_tags.ProgressStorage — DECLARES_METHOD → account_helpers.dog_tags.ProgressStorage.getAllItems (Runtime class dictionary)
- account_helpers.dog_tags.ProgressStorage — INHERITS → dog_tags_common.dog_tags_storage.Storage (Runtime class __bases__)
- account_helpers.dog_tags.Settings — INHERITS → enum.Enum (Runtime class __bases__)
- account_helpers.dog_tags.UnlockedComponentsStorage — DECLARES_METHOD → account_helpers.dog_tags.UnlockedComponentsStorage.default (Runtime class dictionary)
- account_helpers.dog_tags.UnlockedComponentsStorage — DECLARES_METHOD → account_helpers.dog_tags.UnlockedComponentsStorage.empty (Runtime class dictionary)
- account_helpers.dog_tags.UnlockedComponentsStorage — DECLARES_METHOD → account_helpers.dog_tags.UnlockedComponentsStorage.getAll (Runtime class dictionary)
- account_helpers.dog_tags.UnlockedComponentsStorage — DECLARES_METHOD → account_helpers.dog_tags.UnlockedComponentsStorage.isUnlocked (Runtime class dictionary)
- account_helpers.dog_tags.UnlockedComponentsStorage — INHERITS → dog_tags_common.dog_tags_storage.Storage (Runtime class __bases__)
- account_helpers.dog_tags.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.dog_tags — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- account_helpers.dog_tags — EXPOSES_RUNTIME_INSTANCE → dog_tags_common.components_config._ComponentConfigAdapter (Instance found in module global namespace)
- account_helpers.dog_tags — IMPORTS → AccountCommands (Runtime module namespace reference)
- account_helpers.dog_tags — IMPORTS → BigWorld (Runtime module namespace reference)
- account_helpers.dog_tags — IMPORTS → dog_tags_common.settings_constants (Runtime module namespace reference)
- account_helpers.dog_tags — IMPORTS → gui.server_events.settings (Runtime module namespace reference)
- account_helpers.dog_tags — IMPORTS → logging (Runtime module namespace reference)
- account_helpers.dog_tags — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:12Z | runtime_introspection | Read-only REPL inventory: 90 symbols and 92 relationships.
