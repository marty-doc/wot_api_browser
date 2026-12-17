# last_stand.messenger.formatters.token_quest_subformatters runtime API

- Module: last_stand.messenger.formatters.token_quest_subformatters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:03:06Z
- Symbols: 105
- Resources: 0

## Runtime symbols

### last_stand.messenger.formatters.token_quest_subformatters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "AsyncTokenQuestsSubFormatter", 
    "ILSArtefactsController", 
    "LSBattlePassPointsFormatter", 
    "LSKingRewardFormatter", 
    "LSStarterBundleFormatter", 
    "MessageData", 
    "Style", 
    "TimeFormatter", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "dependency", 
    "g_settings", 
    "getItemTypeID", 
    "getRewardsForQuests", 
    "time_utils", 
    "viewvalues"
  ]
}

### last_stand.messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "messenger.formatters.service_channel.WaitItemsSyncFormatter", 
    "messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter"
  ]
}

### last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "artefactsSorted", 
    "geArtefactIDFromOpenToken", 
    "getArtefact", 
    "getArtefactIDByIndex", 
    "getArtefactProgressPointsCost", 
    "getArtefactsCount", 
    "getAvailableArtefactProgress", 
    "getCurrentArtefactProgress", 
    "getFinalArtefact", 
    "getIndex", 
    "getKingRewardArtefact", 
    "getLackOfPointsForArtefact", 
    "getLackOfPointsForArtefacts", 
    "getLastUnopenedArtefactId", 
    "getMainGift", 
    "getMaxArtefactsProgress", 
    "getProgressPointsQuantity", 
    "getRareAttachmentsFromArtefact", 
    "isAnyArtefactsHasLootBoxGift", 
    "isArtefactHasLootBoxGift", 
    "isArtefactOpened", 
    "isArtefactReceived", 
    "isEnabled", 
    "isFinalArtefact", 
    "isKingRewardArtefact", 
    "isProgressCompleted", 
    "onArtefactSettingsUpdated", 
    "onArtefactStatusUpdated", 
    "onProgressPointsUpdated", 
    "openArtefact", 
    "regularArtefacts", 
    "remainNotOpened", 
    "resetSelectedArtefactID", 
    "selectedArtefactID"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.artefactsSorted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.geArtefactIDFromOpenToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.getArtefact

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefactID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.getArtefactIDByIndex

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.getArtefactProgressPointsCost

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefactID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.getArtefactsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.getAvailableArtefactProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.getCurrentArtefactProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.getFinalArtefact

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.getIndex

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefactID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.getKingRewardArtefact

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.getLackOfPointsForArtefact

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefactID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.getLackOfPointsForArtefacts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.getLastUnopenedArtefactId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.getMainGift

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.getMaxArtefactsProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.getProgressPointsQuantity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.getRareAttachmentsFromArtefact

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefactID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.isAnyArtefactsHasLootBoxGift

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.isArtefactHasLootBoxGift

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefactID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.isArtefactOpened

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefactID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.isArtefactReceived

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefactID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.isFinalArtefact

- Kind: method
- Signature: (self, artefect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.isKingRewardArtefact

- Kind: method
- Signature: (self, artefect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.isProgressCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.openArtefact

- Kind: method
- Signature: (self, artefactID, isSkipQuest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "artefactID", 
      "isSkipQuest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.regularArtefacts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.remainNotOpened

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefactID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.resetSelectedArtefactID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.selectedArtefactID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController"
}

### last_stand.messenger.formatters.token_quest_subformatters.LSBattlePassPointsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_LSBattlePassPointsFormatter__BATTLE_PASS_TOKEN_QUEST_PATTERN", 
    "_LSBattlePassPointsFormatter__MESSAGE_TEMPLATE", 
    "_LSBattlePassPointsFormatter__QUEST_PREFIX", 
    "_LSBattlePassPointsFormatter__buildMessage", 
    "_isQuestOfThisGroup", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter"
  ]
}

### last_stand.messenger.formatters.token_quest_subformatters.LSBattlePassPointsFormatter._LSBattlePassPointsFormatter__buildMessage

- Kind: method
- Signature: (self, questID, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.LSBattlePassPointsFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "questID", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.LSBattlePassPointsFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.LSBattlePassPointsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.LSBattlePassPointsFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.LSBattlePassPointsFormatter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.LSKingRewardFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_LSKingRewardFormatter__MESSAGE_TEMPLATE", 
    "_LSKingRewardFormatter__formatSimpleTokenQuests", 
    "_isQuestOfThisGroup", 
    "format", 
    "lsArtifactsCtrl"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter"
  ]
}

### last_stand.messenger.formatters.token_quest_subformatters.LSKingRewardFormatter._LSKingRewardFormatter__formatSimpleTokenQuests

- Kind: method
- Signature: (self, message, questIDs, popUps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.LSKingRewardFormatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "message", 
      "questIDs", 
      "popUps"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.LSKingRewardFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.LSKingRewardFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.LSKingRewardFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.LSKingRewardFormatter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.LSStarterBundleFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_LSStarterBundleFormatter__QUEST_PREFIX", 
    "_isQuestOfThisGroup", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter"
  ]
}

### last_stand.messenger.formatters.token_quest_subformatters.LSStarterBundleFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.LSStarterBundleFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.LSStarterBundleFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.LSStarterBundleFormatter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.MessageData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

MessageData(data, settings)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "data", 
    "settings"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### last_stand.messenger.formatters.token_quest_subformatters.MessageData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.MessageData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.MessageData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MessageData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.MessageData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.MessageData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MessageData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.MessageData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.MessageData.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.MessageData"
}

### last_stand.messenger.formatters.token_quest_subformatters.MessageData.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.MessageData"
}

### last_stand.messenger.formatters.token_quest_subformatters.Style

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "_Style__createOutfit", 
    "_Style__dependenciesByIntCD", 
    "_Style__outfits", 
    "_Style__serialNumber", 
    "_changableTypes", 
    "_itemsCache", 
    "alternateItems", 
    "canBeEditedForVehicle", 
    "changeableSlotTypes", 
    "getAdditionalOutfit", 
    "getAlteredOutfit", 
    "getAlternateItem", 
    "getDependenciesIntCDs", 
    "getDescription", 
    "getOutfit", 
    "getRentInfo", 
    "getUpgradePrice", 
    "iconByProgressionLevel", 
    "iconUrlByProgressionLevel", 
    "is3D", 
    "isEditable", 
    "isEditedForVehicle", 
    "isInstallableOnVehicle", 
    "isItemInstallable", 
    "isLockedOnVehicle", 
    "isProgression", 
    "isProgressionPurchasable", 
    "isProgressionRequired", 
    "isProgressionRequiredCanBeEdited", 
    "isProgressive", 
    "isRentable", 
    "isRented", 
    "isWide", 
    "isWithSerialNumber", 
    "maxProgressionLevel", 
    "modelsSet", 
    "rentCount", 
    "serialNumber", 
    "userType", 
    "userTypeID"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Customization"
  ]
}

### last_stand.messenger.formatters.token_quest_subformatters.Style._Style__createOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.Style", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "season", 
      "vehicleCD", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 2013, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.Style.alternateItems

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.Style"
}

### last_stand.messenger.formatters.token_quest_subformatters.Style.canBeEditedForVehicle

- Kind: method
- Signature: (self, vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.Style", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1933, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.Style.changeableSlotTypes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.Style"
}

### last_stand.messenger.formatters.token_quest_subformatters.Style.getAdditionalOutfit

- Kind: method
- Signature: (self, level, season, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.Style", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "level", 
      "season", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 2005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.Style.getAlteredOutfit

- Kind: method
- Signature: (self, itemType, itemID, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.Style", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemType", 
      "itemID", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.Style.getAlternateItem

- Kind: method
- Signature: (self, itemType, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.Style", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemType", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1848, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.Style.getDependenciesIntCDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.Style", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.Style.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.Style", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1855, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.Style.getOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.Style", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "season", 
      "vehicleCD", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.Style.getRentInfo

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.Style", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1880, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.Style.getUpgradePrice

- Kind: method
- Signature: (self, currentLvl, targetLvl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.Style", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currentLvl", 
      "targetLvl"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.Style.iconByProgressionLevel

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.Style", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.Style.iconUrlByProgressionLevel

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.Style", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 2001, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.Style.is3D

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.Style"
}

### last_stand.messenger.formatters.token_quest_subformatters.Style.isEditable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.Style"
}

### last_stand.messenger.formatters.token_quest_subformatters.Style.isEditedForVehicle

- Kind: method
- Signature: (self, vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.Style", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1985, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.Style.isInstallableOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.Style", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:gui.shared.utils.requesters.ItemsRequester.RequestCriteria>"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.Style.isItemInstallable

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.Style", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1970, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.Style.isLockedOnVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.Style"
}

### last_stand.messenger.formatters.token_quest_subformatters.Style.isProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.Style"
}

### last_stand.messenger.formatters.token_quest_subformatters.Style.isProgressionPurchasable

- Kind: method
- Signature: (self, progressionLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.Style", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progressionLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1925, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.Style.isProgressionRequired

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.Style"
}

### last_stand.messenger.formatters.token_quest_subformatters.Style.isProgressionRequiredCanBeEdited

- Kind: method
- Signature: (self, vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.Style", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.Style.isProgressive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.Style"
}

### last_stand.messenger.formatters.token_quest_subformatters.Style.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.Style"
}

### last_stand.messenger.formatters.token_quest_subformatters.Style.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.Style"
}

### last_stand.messenger.formatters.token_quest_subformatters.Style.isWide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.Style", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1921, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.Style.isWithSerialNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.Style"
}

### last_stand.messenger.formatters.token_quest_subformatters.Style.maxProgressionLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.Style"
}

### last_stand.messenger.formatters.token_quest_subformatters.Style.modelsSet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.Style"
}

### last_stand.messenger.formatters.token_quest_subformatters.Style.rentCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.Style"
}

### last_stand.messenger.formatters.token_quest_subformatters.Style.serialNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.Style"
}

### last_stand.messenger.formatters.token_quest_subformatters.Style.userType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.Style"
}

### last_stand.messenger.formatters.token_quest_subformatters.Style.userTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.Style"
}

### last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_messageDateTimeFormat", 
    "getActualMsgTimeStr", 
    "getLongDatetimeFormat", 
    "getLongTimeFormat", 
    "getMessageEmptyFormatU", 
    "getMessageLongDatetimeFormat", 
    "getMessageLongTimeFormat", 
    "getMessageShortDateFormat", 
    "getMessageTimeFormat", 
    "getShortDateFormat", 
    "getShortDatetimeFormat", 
    "getShortTimeDateFormat", 
    "getShortTimeFormat"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter.getActualMsgTimeStr

- Kind: method
- Signature: (cls, timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "timestamp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter.getLongDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter.getLongTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageEmptyFormatU

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageLongDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageLongTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageShortDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter.getShortDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter.getShortDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter.getShortTimeDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter.getShortTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "func", 
      "cbname", 
      "cbwrapper"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "callback", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.getItemTypeID

- Kind: function
- Signature: (bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonusName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.getRewardsForQuests

- Kind: function
- Signature: (message, questIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "message", 
      "questIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel_helpers.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.messenger.formatters.token_quest_subformatters.viewvalues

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter — INHERITS → messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- last_stand.messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter — INHERITS → messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter (Runtime class __bases__)
- last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.artefactsSorted (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.geArtefactIDFromOpenToken (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.getArtefact (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.getArtefactIDByIndex (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.getArtefactProgressPointsCost (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.getArtefactsCount (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.getAvailableArtefactProgress (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.getCurrentArtefactProgress (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.getFinalArtefact (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.getIndex (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.getKingRewardArtefact (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.getLackOfPointsForArtefact (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.getLackOfPointsForArtefacts (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.getLastUnopenedArtefactId (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.getMainGift (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.getMaxArtefactsProgress (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.getProgressPointsQuantity (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.getRareAttachmentsFromArtefact (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.isAnyArtefactsHasLootBoxGift (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.isArtefactHasLootBoxGift (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.isArtefactOpened (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.isArtefactReceived (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.isEnabled (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.isFinalArtefact (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.isKingRewardArtefact (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.isProgressCompleted (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.openArtefact (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.regularArtefacts (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.remainNotOpened (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.resetSelectedArtefactID (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController — DECLARES_PROPERTY → last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController.selectedArtefactID (Runtime property descriptor)
- last_stand.messenger.formatters.token_quest_subformatters.ILSArtefactsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.messenger.formatters.token_quest_subformatters.LSBattlePassPointsFormatter — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.LSBattlePassPointsFormatter._LSBattlePassPointsFormatter__buildMessage (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.LSBattlePassPointsFormatter — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.LSBattlePassPointsFormatter._isQuestOfThisGroup (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.LSBattlePassPointsFormatter — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.LSBattlePassPointsFormatter.format (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.LSBattlePassPointsFormatter — INHERITS → messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter (Runtime class __bases__)
- last_stand.messenger.formatters.token_quest_subformatters.LSKingRewardFormatter — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.LSKingRewardFormatter._LSKingRewardFormatter__formatSimpleTokenQuests (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.LSKingRewardFormatter — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.LSKingRewardFormatter._isQuestOfThisGroup (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.LSKingRewardFormatter — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.LSKingRewardFormatter.format (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.LSKingRewardFormatter — INHERITS → messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter (Runtime class __bases__)
- last_stand.messenger.formatters.token_quest_subformatters.LSStarterBundleFormatter — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.LSStarterBundleFormatter._isQuestOfThisGroup (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.LSStarterBundleFormatter — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.LSStarterBundleFormatter.format (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.LSStarterBundleFormatter — INHERITS → messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter (Runtime class __bases__)
- last_stand.messenger.formatters.token_quest_subformatters.MessageData — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.MessageData._asdict (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.MessageData — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.MessageData._make (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.MessageData — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.MessageData._replace (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.MessageData — DECLARES_PROPERTY → last_stand.messenger.formatters.token_quest_subformatters.MessageData.data (Runtime property descriptor)
- last_stand.messenger.formatters.token_quest_subformatters.MessageData — DECLARES_PROPERTY → last_stand.messenger.formatters.token_quest_subformatters.MessageData.settings (Runtime property descriptor)
- last_stand.messenger.formatters.token_quest_subformatters.MessageData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- last_stand.messenger.formatters.token_quest_subformatters.Style — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.Style._Style__createOutfit (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.Style — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.Style.canBeEditedForVehicle (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.Style — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.Style.getAdditionalOutfit (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.Style — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.Style.getAlteredOutfit (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.Style — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.Style.getAlternateItem (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.Style — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.Style.getDependenciesIntCDs (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.Style — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.Style.getDescription (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.Style — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.Style.getOutfit (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.Style — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.Style.getRentInfo (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.Style — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.Style.getUpgradePrice (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.Style — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.Style.iconByProgressionLevel (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.Style — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.Style.iconUrlByProgressionLevel (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.Style — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.Style.isEditedForVehicle (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.Style — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.Style.isInstallableOnVehicle (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.Style — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.Style.isItemInstallable (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.Style — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.Style.isProgressionPurchasable (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.Style — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.Style.isProgressionRequiredCanBeEdited (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.Style — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.Style.isWide (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.Style — DECLARES_PROPERTY → last_stand.messenger.formatters.token_quest_subformatters.Style.alternateItems (Runtime property descriptor)
- last_stand.messenger.formatters.token_quest_subformatters.Style — DECLARES_PROPERTY → last_stand.messenger.formatters.token_quest_subformatters.Style.changeableSlotTypes (Runtime property descriptor)
- last_stand.messenger.formatters.token_quest_subformatters.Style — DECLARES_PROPERTY → last_stand.messenger.formatters.token_quest_subformatters.Style.is3D (Runtime property descriptor)
- last_stand.messenger.formatters.token_quest_subformatters.Style — DECLARES_PROPERTY → last_stand.messenger.formatters.token_quest_subformatters.Style.isEditable (Runtime property descriptor)
- last_stand.messenger.formatters.token_quest_subformatters.Style — DECLARES_PROPERTY → last_stand.messenger.formatters.token_quest_subformatters.Style.isLockedOnVehicle (Runtime property descriptor)
- last_stand.messenger.formatters.token_quest_subformatters.Style — DECLARES_PROPERTY → last_stand.messenger.formatters.token_quest_subformatters.Style.isProgression (Runtime property descriptor)
- last_stand.messenger.formatters.token_quest_subformatters.Style — DECLARES_PROPERTY → last_stand.messenger.formatters.token_quest_subformatters.Style.isProgressionRequired (Runtime property descriptor)
- last_stand.messenger.formatters.token_quest_subformatters.Style — DECLARES_PROPERTY → last_stand.messenger.formatters.token_quest_subformatters.Style.isProgressive (Runtime property descriptor)
- last_stand.messenger.formatters.token_quest_subformatters.Style — DECLARES_PROPERTY → last_stand.messenger.formatters.token_quest_subformatters.Style.isRentable (Runtime property descriptor)
- last_stand.messenger.formatters.token_quest_subformatters.Style — DECLARES_PROPERTY → last_stand.messenger.formatters.token_quest_subformatters.Style.isRented (Runtime property descriptor)
- last_stand.messenger.formatters.token_quest_subformatters.Style — DECLARES_PROPERTY → last_stand.messenger.formatters.token_quest_subformatters.Style.isWithSerialNumber (Runtime property descriptor)
- last_stand.messenger.formatters.token_quest_subformatters.Style — DECLARES_PROPERTY → last_stand.messenger.formatters.token_quest_subformatters.Style.maxProgressionLevel (Runtime property descriptor)
- last_stand.messenger.formatters.token_quest_subformatters.Style — DECLARES_PROPERTY → last_stand.messenger.formatters.token_quest_subformatters.Style.modelsSet (Runtime property descriptor)
- last_stand.messenger.formatters.token_quest_subformatters.Style — DECLARES_PROPERTY → last_stand.messenger.formatters.token_quest_subformatters.Style.rentCount (Runtime property descriptor)
- last_stand.messenger.formatters.token_quest_subformatters.Style — DECLARES_PROPERTY → last_stand.messenger.formatters.token_quest_subformatters.Style.serialNumber (Runtime property descriptor)
- last_stand.messenger.formatters.token_quest_subformatters.Style — DECLARES_PROPERTY → last_stand.messenger.formatters.token_quest_subformatters.Style.userType (Runtime property descriptor)
- last_stand.messenger.formatters.token_quest_subformatters.Style — DECLARES_PROPERTY → last_stand.messenger.formatters.token_quest_subformatters.Style.userTypeID (Runtime property descriptor)
- last_stand.messenger.formatters.token_quest_subformatters.Style — INHERITS → gui.shared.gui_items.customization.c11n_items.Customization (Runtime class __bases__)
- last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter.getActualMsgTimeStr (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter.getLongDatetimeFormat (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter.getLongTimeFormat (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageEmptyFormatU (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageLongDatetimeFormat (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageLongTimeFormat (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageShortDateFormat (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageTimeFormat (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter.getShortDateFormat (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter.getShortDatetimeFormat (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter.getShortTimeDateFormat (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter — DECLARES_METHOD → last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter.getShortTimeFormat (Runtime class dictionary)
- last_stand.messenger.formatters.token_quest_subformatters.TimeFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.messenger.formatters.token_quest_subformatters — IMPORTS → helpers.dependency (Runtime module namespace reference)
- last_stand.messenger.formatters.token_quest_subformatters — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:03:06Z | runtime_introspection | Read-only REPL inventory: 105 symbols and 102 relationships.
