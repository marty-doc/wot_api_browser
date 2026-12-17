# gui.game_control.anonymizer_controller runtime API

- Module: gui.game_control.anonymizer_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:15Z
- Symbols: 87
- Resources: 0

## Runtime symbols

### gui.game_control.anonymizer_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AnonymizerController", 
    "BigWorld", 
    "ContactsUploader", 
    "Event", 
    "IAnonymizerController", 
    "IItemsCache", 
    "ILobbyContext", 
    "R", 
    "SystemMessages", 
    "_RSettingsError", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "g_clientUpdateManager", 
    "logging"
  ]
}

### gui.game_control.anonymizer_controller.AnonymizerController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_AnonymizerController__addListeners", 
    "_AnonymizerController__clear", 
    "_AnonymizerController__isAnonymized", 
    "_AnonymizerController__isEnabled", 
    "_AnonymizerController__isInBattle", 
    "_AnonymizerController__isRestricted", 
    "_AnonymizerController__itemsCache", 
    "_AnonymizerController__lobbyContext", 
    "_AnonymizerController__onAnonymizedStateChanged", 
    "_AnonymizerController__onCacheSPAChanged", 
    "_AnonymizerController__onContactsFeedback", 
    "_AnonymizerController__onServerSettingsChanged", 
    "_AnonymizerController__onSetAnonymizedResponse", 
    "_AnonymizerController__processContacts", 
    "_AnonymizerController__pushChangeUnavailableMessage", 
    "_AnonymizerController__removeListeners", 
    "_AnonymizerController__update", 
    "_AnonymizerController__uploader", 
    "isAnonymized", 
    "isEnabled", 
    "isInBattle", 
    "isRestricted", 
    "onAccountBecomeNonPlayer", 
    "onAvatarBecomePlayer", 
    "onConnected", 
    "onDisconnected", 
    "onLobbyInited", 
    "setAnonymized"
  ], 
  "bases": [
    "skeletons.gui.game_control.IAnonymizerController"
  ]
}

### gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.AnonymizerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/anonymizer_controller.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.AnonymizerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/anonymizer_controller.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__onAnonymizedStateChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.AnonymizerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/anonymizer_controller.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__onCacheSPAChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.AnonymizerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/anonymizer_controller.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__onContactsFeedback

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.AnonymizerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/anonymizer_controller.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__onServerSettingsChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.AnonymizerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/anonymizer_controller.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__onSetAnonymizedResponse

- Kind: method
- Signature: (self, resultID, errorCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.AnonymizerController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "resultID", 
      "errorCode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/anonymizer_controller.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__processContacts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.AnonymizerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/anonymizer_controller.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__pushChangeUnavailableMessage

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.AnonymizerController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/anonymizer_controller.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.AnonymizerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/anonymizer_controller.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.AnonymizerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/anonymizer_controller.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.AnonymizerController.isAnonymized

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.anonymizer_controller.AnonymizerController"
}

### gui.game_control.anonymizer_controller.AnonymizerController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.anonymizer_controller.AnonymizerController"
}

### gui.game_control.anonymizer_controller.AnonymizerController.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.anonymizer_controller.AnonymizerController"
}

### gui.game_control.anonymizer_controller.AnonymizerController.isRestricted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.anonymizer_controller.AnonymizerController"
}

### gui.game_control.anonymizer_controller.AnonymizerController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.AnonymizerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/anonymizer_controller.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.AnonymizerController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.AnonymizerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/anonymizer_controller.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.AnonymizerController.onConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.AnonymizerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/anonymizer_controller.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.AnonymizerController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.AnonymizerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/anonymizer_controller.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.AnonymizerController.onLobbyInited

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.AnonymizerController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/anonymizer_controller.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.AnonymizerController.setAnonymized

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.AnonymizerController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/anonymizer_controller.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.ContactsUploader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_ContactsUploader__arenaUniqueID", 
    "_ContactsUploader__callbackID", 
    "_ContactsUploader__idToActions", 
    "_ContactsUploader__idToNames", 
    "_ContactsUploader__onFlushResponse", 
    "_ContactsUploader__tryUploadContact", 
    "_flushArenaRelations", 
    "_onShadowActionDone", 
    "_onShadowActionFailed", 
    "arenaUniqueID", 
    "fini", 
    "init", 
    "isProcessing", 
    "proto", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.anonymizer_controller.ContactsUploader._ContactsUploader__onFlushResponse

- Kind: method
- Signature: (self, _, resultID, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.ContactsUploader", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "_", 
      "resultID", 
      "__"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/anonymizer/contacts_uploader.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.ContactsUploader._ContactsUploader__tryUploadContact

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.ContactsUploader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbID", 
      "leftActions"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/anonymizer/contacts_uploader.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.ContactsUploader._flushArenaRelations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.ContactsUploader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/anonymizer/contacts_uploader.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.ContactsUploader._onShadowActionDone

- Kind: method
- Signature: (self, dbID, actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.ContactsUploader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbID", 
      "actionID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/anonymizer/contacts_uploader.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.ContactsUploader._onShadowActionFailed

- Kind: method
- Signature: (self, dbID, actionID, error)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.ContactsUploader", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dbID", 
      "actionID", 
      "error"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/anonymizer/contacts_uploader.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.ContactsUploader.arenaUniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.anonymizer_controller.ContactsUploader"
}

### gui.game_control.anonymizer_controller.ContactsUploader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.ContactsUploader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/anonymizer/contacts_uploader.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.ContactsUploader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.ContactsUploader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/anonymizer/contacts_uploader.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.ContactsUploader.isProcessing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.anonymizer_controller.ContactsUploader"
}

### gui.game_control.anonymizer_controller.ContactsUploader.start

- Kind: method
- Signature: (self, arenaUniqueID, contactsBlob)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.ContactsUploader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaUniqueID", 
      "contactsBlob"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/anonymizer/contacts_uploader.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.ContactsUploader.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.ContactsUploader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/anonymizer/contacts_uploader.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.Event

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

### gui.game_control.anonymizer_controller.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.Event", 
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

### gui.game_control.anonymizer_controller.IAnonymizerController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "isAnonymized", 
    "isEnabled", 
    "isInBattle", 
    "isRestricted", 
    "onStateChanged", 
    "setAnonymized"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.anonymizer_controller.IAnonymizerController.isAnonymized

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.anonymizer_controller.IAnonymizerController"
}

### gui.game_control.anonymizer_controller.IAnonymizerController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.anonymizer_controller.IAnonymizerController"
}

### gui.game_control.anonymizer_controller.IAnonymizerController.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.anonymizer_controller.IAnonymizerController"
}

### gui.game_control.anonymizer_controller.IAnonymizerController.isRestricted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.anonymizer_controller.IAnonymizerController"
}

### gui.game_control.anonymizer_controller.IAnonymizerController.setAnonymized

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.IAnonymizerController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 925, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.game_control.anonymizer_controller.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.anonymizer_controller.IItemsCache"
}

### gui.game_control.anonymizer_controller.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.anonymizer_controller.IItemsCache"
}

### gui.game_control.anonymizer_controller.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.anonymizer_controller.IItemsCache"
}

### gui.game_control.anonymizer_controller.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.anonymizer_controller.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext"
}

### gui.game_control.anonymizer_controller.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext", 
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
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext", 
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
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext", 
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
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext"
}

### gui.game_control.anonymizer_controller.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.anonymizer_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.anonymizer_controller._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.game_control.anonymizer_controller.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_control.anonymizer_controller.AnonymizerController — DECLARES_METHOD → gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__addListeners (Runtime class dictionary)
- gui.game_control.anonymizer_controller.AnonymizerController — DECLARES_METHOD → gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__clear (Runtime class dictionary)
- gui.game_control.anonymizer_controller.AnonymizerController — DECLARES_METHOD → gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__onAnonymizedStateChanged (Runtime class dictionary)
- gui.game_control.anonymizer_controller.AnonymizerController — DECLARES_METHOD → gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__onCacheSPAChanged (Runtime class dictionary)
- gui.game_control.anonymizer_controller.AnonymizerController — DECLARES_METHOD → gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__onContactsFeedback (Runtime class dictionary)
- gui.game_control.anonymizer_controller.AnonymizerController — DECLARES_METHOD → gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__onServerSettingsChanged (Runtime class dictionary)
- gui.game_control.anonymizer_controller.AnonymizerController — DECLARES_METHOD → gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__onSetAnonymizedResponse (Runtime class dictionary)
- gui.game_control.anonymizer_controller.AnonymizerController — DECLARES_METHOD → gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__processContacts (Runtime class dictionary)
- gui.game_control.anonymizer_controller.AnonymizerController — DECLARES_METHOD → gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__pushChangeUnavailableMessage (Runtime class dictionary)
- gui.game_control.anonymizer_controller.AnonymizerController — DECLARES_METHOD → gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__removeListeners (Runtime class dictionary)
- gui.game_control.anonymizer_controller.AnonymizerController — DECLARES_METHOD → gui.game_control.anonymizer_controller.AnonymizerController._AnonymizerController__update (Runtime class dictionary)
- gui.game_control.anonymizer_controller.AnonymizerController — DECLARES_METHOD → gui.game_control.anonymizer_controller.AnonymizerController.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.anonymizer_controller.AnonymizerController — DECLARES_METHOD → gui.game_control.anonymizer_controller.AnonymizerController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.anonymizer_controller.AnonymizerController — DECLARES_METHOD → gui.game_control.anonymizer_controller.AnonymizerController.onConnected (Runtime class dictionary)
- gui.game_control.anonymizer_controller.AnonymizerController — DECLARES_METHOD → gui.game_control.anonymizer_controller.AnonymizerController.onDisconnected (Runtime class dictionary)
- gui.game_control.anonymizer_controller.AnonymizerController — DECLARES_METHOD → gui.game_control.anonymizer_controller.AnonymizerController.onLobbyInited (Runtime class dictionary)
- gui.game_control.anonymizer_controller.AnonymizerController — DECLARES_METHOD → gui.game_control.anonymizer_controller.AnonymizerController.setAnonymized (Runtime class dictionary)
- gui.game_control.anonymizer_controller.AnonymizerController — DECLARES_PROPERTY → gui.game_control.anonymizer_controller.AnonymizerController.isAnonymized (Runtime property descriptor)
- gui.game_control.anonymizer_controller.AnonymizerController — DECLARES_PROPERTY → gui.game_control.anonymizer_controller.AnonymizerController.isEnabled (Runtime property descriptor)
- gui.game_control.anonymizer_controller.AnonymizerController — DECLARES_PROPERTY → gui.game_control.anonymizer_controller.AnonymizerController.isInBattle (Runtime property descriptor)
- gui.game_control.anonymizer_controller.AnonymizerController — DECLARES_PROPERTY → gui.game_control.anonymizer_controller.AnonymizerController.isRestricted (Runtime property descriptor)
- gui.game_control.anonymizer_controller.AnonymizerController — INHERITS → skeletons.gui.game_control.IAnonymizerController (Runtime class __bases__)
- gui.game_control.anonymizer_controller.ContactsUploader — DECLARES_METHOD → gui.game_control.anonymizer_controller.ContactsUploader._ContactsUploader__onFlushResponse (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ContactsUploader — DECLARES_METHOD → gui.game_control.anonymizer_controller.ContactsUploader._ContactsUploader__tryUploadContact (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ContactsUploader — DECLARES_METHOD → gui.game_control.anonymizer_controller.ContactsUploader._flushArenaRelations (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ContactsUploader — DECLARES_METHOD → gui.game_control.anonymizer_controller.ContactsUploader._onShadowActionDone (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ContactsUploader — DECLARES_METHOD → gui.game_control.anonymizer_controller.ContactsUploader._onShadowActionFailed (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ContactsUploader — DECLARES_METHOD → gui.game_control.anonymizer_controller.ContactsUploader.fini (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ContactsUploader — DECLARES_METHOD → gui.game_control.anonymizer_controller.ContactsUploader.init (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ContactsUploader — DECLARES_METHOD → gui.game_control.anonymizer_controller.ContactsUploader.start (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ContactsUploader — DECLARES_METHOD → gui.game_control.anonymizer_controller.ContactsUploader.stop (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ContactsUploader — DECLARES_PROPERTY → gui.game_control.anonymizer_controller.ContactsUploader.arenaUniqueID (Runtime property descriptor)
- gui.game_control.anonymizer_controller.ContactsUploader — DECLARES_PROPERTY → gui.game_control.anonymizer_controller.ContactsUploader.isProcessing (Runtime property descriptor)
- gui.game_control.anonymizer_controller.ContactsUploader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.anonymizer_controller.Event — DECLARES_METHOD → gui.game_control.anonymizer_controller.Event.clear (Runtime class dictionary)
- gui.game_control.anonymizer_controller.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.game_control.anonymizer_controller.IAnonymizerController — DECLARES_METHOD → gui.game_control.anonymizer_controller.IAnonymizerController.setAnonymized (Runtime class dictionary)
- gui.game_control.anonymizer_controller.IAnonymizerController — DECLARES_PROPERTY → gui.game_control.anonymizer_controller.IAnonymizerController.isAnonymized (Runtime property descriptor)
- gui.game_control.anonymizer_controller.IAnonymizerController — DECLARES_PROPERTY → gui.game_control.anonymizer_controller.IAnonymizerController.isEnabled (Runtime property descriptor)
- gui.game_control.anonymizer_controller.IAnonymizerController — DECLARES_PROPERTY → gui.game_control.anonymizer_controller.IAnonymizerController.isInBattle (Runtime property descriptor)
- gui.game_control.anonymizer_controller.IAnonymizerController — DECLARES_PROPERTY → gui.game_control.anonymizer_controller.IAnonymizerController.isRestricted (Runtime property descriptor)
- gui.game_control.anonymizer_controller.IAnonymizerController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.anonymizer_controller.IItemsCache — DECLARES_METHOD → gui.game_control.anonymizer_controller.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.anonymizer_controller.IItemsCache — DECLARES_METHOD → gui.game_control.anonymizer_controller.IItemsCache.init (Runtime class dictionary)
- gui.game_control.anonymizer_controller.IItemsCache — DECLARES_METHOD → gui.game_control.anonymizer_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.anonymizer_controller.IItemsCache — DECLARES_METHOD → gui.game_control.anonymizer_controller.IItemsCache.update (Runtime class dictionary)
- gui.game_control.anonymizer_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.anonymizer_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.anonymizer_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.anonymizer_controller.IItemsCache.items (Runtime property descriptor)
- gui.game_control.anonymizer_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.anonymizer_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.anonymizer_controller.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.anonymizer_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.anonymizer_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.anonymizer_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.anonymizer_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.anonymizer_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.anonymizer_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.anonymizer_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.anonymizer_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.anonymizer_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.anonymizer_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.anonymizer_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.anonymizer_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.anonymizer_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.anonymizer_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.anonymizer_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.anonymizer_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.anonymizer_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.anonymizer_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.anonymizer_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.anonymizer_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.anonymizer_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.anonymizer_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.anonymizer_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.anonymizer_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.anonymizer_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.anonymizer_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.anonymizer_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.anonymizer_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.anonymizer_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.anonymizer_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.anonymizer_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.anonymizer_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.anonymizer_controller.ILobbyContext — DECLARES_PROPERTY → gui.game_control.anonymizer_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.anonymizer_controller.ILobbyContext — DECLARES_PROPERTY → gui.game_control.anonymizer_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.anonymizer_controller.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.anonymizer_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.anonymizer_controller — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.game_control.anonymizer_controller — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.game_control.anonymizer_controller — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.game_control.anonymizer_controller — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.game_control.anonymizer_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.game_control.anonymizer_controller — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:15Z | runtime_introspection | Read-only REPL inventory: 87 symbols and 91 relationships.
