# gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow runtime API

- Module: gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:33:06Z
- Symbols: 45
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ProfileTechnique", 
    "ProfileTechniqueWindow", 
    "QueuedVehicleDossierReceiver", 
    "absolute_import"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "_ProfileTechnique__dossierResyncHandler", 
    "_ProfileTechnique__getAchievementsList", 
    "_ProfileTechnique__getBattleRoyaleTableHeader", 
    "_ProfileTechnique__getBattleRoyaleTechniqueListVehicles", 
    "_ProfileTechnique__getDefaultVehicleList", 
    "_ProfileTechnique__getTableHeader", 
    "_ProfileTechnique__onServerSettingChanged", 
    "_ProfileTechnique__packAchievement", 
    "_ProfileTechnique__showMarksOnGun", 
    "_createTableBtnInfo", 
    "_dispose", 
    "_getDefaultTableHeader", 
    "_getEmptyScreenLabel", 
    "_getInitData", 
    "_getLayout", 
    "_getNecessaryStats", 
    "_getStorageData", 
    "_getStorageId", 
    "_getTechniqueListVehicles", 
    "_isPrestigeVisible", 
    "_onRegisterFlashComponent", 
    "_onUnregisterFlashComponent", 
    "_populate", 
    "_receiveVehicleDossier", 
    "_sendAccountData", 
    "_setRatingButton", 
    "_unpackVehicleParams", 
    "comparisonBasket", 
    "eventsCache", 
    "invokeUpdate", 
    "lobbyContext", 
    "requestData", 
    "requestDossier", 
    "setSeason", 
    "setSelectedTableColumn", 
    "showVehiclesRating"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ProfileTechniqueMeta.ProfileTechniqueMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._ProfileTechnique__dossierResyncHandler

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTechnique.py", 
    "first_line": 624, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._ProfileTechnique__getAchievementsList

- Kind: method
- Signature: (self, targetData, vehDossier, vehDossierDumped)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "targetData", 
      "vehDossier", 
      "vehDossierDumped"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTechnique.py", 
    "first_line": 602, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._ProfileTechnique__getBattleRoyaleTableHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTechnique.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._ProfileTechnique__getBattleRoyaleTechniqueListVehicles

- Kind: method
- Signature: (self, targetData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTechnique.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._ProfileTechnique__getDefaultVehicleList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "addVehiclesThatInHangarOnly"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTechnique.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._ProfileTechnique__getTableHeader

- Kind: method
- Signature: (self, isFallout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isFallout"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTechnique.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._ProfileTechnique__onServerSettingChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTechnique.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._ProfileTechnique__packAchievement

- Kind: method
- Signature: (self, stats, vehDossier, record, vehDossierDumped)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "stats", 
      "vehDossier", 
      "record", 
      "vehDossierDumped"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTechnique.py", 
    "first_line": 628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._ProfileTechnique__showMarksOnGun

- Kind: method
- Signature: (self, vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleIntCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTechnique.py", 
    "first_line": 643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._createTableBtnInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique", 
  "signature_details": {
    "arg_count": 12, 
    "argument_names": [
      "self", 
      "iconId", 
      "buttonWidth", 
      "sortOrder", 
      "toolTip", 
      "defaultSortDirection", 
      "label", 
      "iconSource", 
      "inverted", 
      "sortType", 
      "showSeparator", 
      "enabled"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "False", 
      "numeric", 
      "True", 
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTechnique.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTechnique.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._getDefaultTableHeader

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isFallout", 
      "showMarkOfMastery"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTechnique.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._getEmptyScreenLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTechnique.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._getInitData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "accountDossier", 
      "isFallout"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTechnique.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._getLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTechnique.py", 
    "first_line": 573, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._getNecessaryStats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accountDossier"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTechnique.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._getStorageData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTechnique.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._getStorageId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTechnique.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._getTechniqueListVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "addVehiclesThatInHangarOnly"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTechnique.py", 
    "first_line": 376, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._isPrestigeVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTechnique.py", 
    "first_line": 595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTechnique.py", 
    "first_line": 559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._onUnregisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTechnique.py", 
    "first_line": 567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTechnique.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._receiveVehicleDossier

- Kind: method
- Signature: (self, vehicleIntCD, databaseId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleIntCD", 
      "databaseId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTechnique.py", 
    "first_line": 461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._sendAccountData

- Kind: method
- Signature: (self, targetData, accountDossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "accountDossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTechnique.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._setRatingButton

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTechnique.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._unpackVehicleParams

- Kind: method
- Signature: (self, vehParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehParams"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTechnique.py", 
    "first_line": 585, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique.invokeUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTechnique.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique.requestData

- Kind: method
- Signature: (self, vehicleId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTechnique.py", 
    "first_line": 458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique.requestDossier

- Kind: method
- Signature: (self, bType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTechnique.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique.setSeason

- Kind: method
- Signature: (self, seasonId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTechnique.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique.setSelectedTableColumn

- Kind: method
- Signature: (self, index, sortDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "sortDirection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTechnique.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique.showVehiclesRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTechnique.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechniqueWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_ProfileTechniqueWindow__requestedDataReceived", 
    "_dispose", 
    "_setRatingButton", 
    "invokeUpdate", 
    "requestData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileTechnique.ProfileTechnique"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechniqueWindow._ProfileTechniqueWindow__requestedDataReceived

- Kind: method
- Signature: (self, databaseID, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechniqueWindow", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "databaseID", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTechniqueWindow.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechniqueWindow._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechniqueWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTechniqueWindow.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechniqueWindow._setRatingButton

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechniqueWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTechniqueWindow.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechniqueWindow.invokeUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechniqueWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTechniqueWindow.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechniqueWindow.requestData

- Kind: method
- Signature: (self, vehicleId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechniqueWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTechniqueWindow.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.QueuedVehicleDossierReceiver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_QueuedVehicleDossierReceiver__requestData", 
    "dispose", 
    "invoke", 
    "itemsCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.QueuedVehicleDossierReceiver._QueuedVehicleDossierReceiver__requestData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.QueuedVehicleDossierReceiver", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.QueuedVehicleDossierReceiver.dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.QueuedVehicleDossierReceiver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/QueuedVehicleDossierReceiver.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.QueuedVehicleDossierReceiver.invoke

- Kind: method
- Signature: (self, databaseID, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.QueuedVehicleDossierReceiver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "databaseID", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/QueuedVehicleDossierReceiver.py", 
    "first_line": 23, 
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

- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechniqueWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechniqueWindow._ProfileTechniqueWindow__requestedDataReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechniqueWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechniqueWindow._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechniqueWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechniqueWindow._setRatingButton (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechniqueWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechniqueWindow.invokeUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechniqueWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechniqueWindow.requestData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechniqueWindow — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileTechnique.ProfileTechnique (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._ProfileTechnique__dossierResyncHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._ProfileTechnique__getAchievementsList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._ProfileTechnique__getBattleRoyaleTableHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._ProfileTechnique__getBattleRoyaleTechniqueListVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._ProfileTechnique__getDefaultVehicleList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._ProfileTechnique__getTableHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._ProfileTechnique__onServerSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._ProfileTechnique__packAchievement (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._ProfileTechnique__showMarksOnGun (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._createTableBtnInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._getDefaultTableHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._getEmptyScreenLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._getInitData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._getLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._getNecessaryStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._getStorageData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._getStorageId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._getTechniqueListVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._isPrestigeVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._onUnregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._receiveVehicleDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._sendAccountData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._setRatingButton (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique._unpackVehicleParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique.invokeUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique.requestData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique.requestDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique.setSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique.setSelectedTableColumn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique.showVehiclesRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.ProfileTechnique — INHERITS → gui.Scaleform.daapi.view.meta.ProfileTechniqueMeta.ProfileTechniqueMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.QueuedVehicleDossierReceiver — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.QueuedVehicleDossierReceiver._QueuedVehicleDossierReceiver__requestData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.QueuedVehicleDossierReceiver — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.QueuedVehicleDossierReceiver.dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.QueuedVehicleDossierReceiver — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.QueuedVehicleDossierReceiver.invoke (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTechniqueWindow.QueuedVehicleDossierReceiver — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:33:06Z | runtime_introspection | Read-only REPL inventory: 45 symbols and 44 relationships.
