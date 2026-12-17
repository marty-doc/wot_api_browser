# gui.game_control.extension_stubs.comp7_light_controller runtime API

- Module: gui.game_control.extension_stubs.comp7_light_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:29Z
- Symbols: 72
- Resources: 0

## Runtime symbols

### gui.game_control.extension_stubs.comp7_light_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "Comp7LightController", 
    "Event", 
    "IComp7LightController", 
    "PrimeTimeStatus", 
    "absolute_import"
  ]
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "battleModifiers", 
    "fini", 
    "getAllSeasons", 
    "getClosestStateChangeTime", 
    "getCurrentCycleID", 
    "getCurrentCycleInfo", 
    "getCurrentOrNextActiveCycleNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getEventEndTimestamp", 
    "getLeftTimeToPrimeTimesEnd", 
    "getModeSettings", 
    "getNextSeason", 
    "getPeriodInfo", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getPreviousSeason", 
    "getPrimeTimeStatus", 
    "getPrimeTimes", 
    "getPrimeTimesForDay", 
    "getQuestsTimerLeft", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getSeason", 
    "getSeasonsPassed", 
    "getTimer", 
    "hasAnySeason", 
    "hasAvailablePrimeTimeServers", 
    "hasConfiguredPrimeTimeServers", 
    "hasPrimeTimesLeftForCurrentCycle", 
    "hasPrimeTimesPassedForCurrentCycle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isBattlesPossible", 
    "isEnabled", 
    "isFrozen", 
    "isInPrimeTime", 
    "isModePrbActive", 
    "isNotSet", 
    "isOffline", 
    "isProgressionActive", 
    "isSuitableVehicle", 
    "isWithinSeasonTime", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IComp7LightController"
  ]
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController"
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getAllSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getClosestStateChangeTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getCurrentCycleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getCurrentOrNextActiveCycleNumber

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getEventEndTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getLeftTimeToPrimeTimesEnd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getNextSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getPeriodInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getPreviousSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getPrimeTimeStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getPrimeTimes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getPrimeTimesForDay

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "selectedTime", 
      "groupIdentical"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getQuestsTimerLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getSeason

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getSeasonsPassed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.hasAnySeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.hasAvailablePrimeTimeServers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.hasConfiguredPrimeTimeServers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.hasPrimeTimesLeftForCurrentCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.hasPrimeTimesPassedForCurrentCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController"
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.isBattlesPossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.isInPrimeTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.isNotSet

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController"
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.isProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.isWithinSeasonTime

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_light_controller.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "battleModifiers", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isEnabled", 
    "isFrozen", 
    "isModePrbActive", 
    "isOffline", 
    "isProgressionActive", 
    "isSuitableVehicle", 
    "onModeConfigChanged", 
    "onStatusTick", 
    "onStatusUpdated", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController"
}

### gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController"
}

### gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController"
}

### gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController.isProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_light_controller.PrimeTimeStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.fini (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getAllSeasons (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getClosestStateChangeTime (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getCurrentCycleID (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getCurrentCycleInfo (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getCurrentOrNextActiveCycleNumber (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getCurrentSeason (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getEventEndTimestamp (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getLeftTimeToPrimeTimesEnd (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getModeSettings (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getNextSeason (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getPeriodInfo (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getPreannouncedSeason (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getPreviousSeason (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getPrimeTimeStatus (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getPrimeTimes (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getPrimeTimesForDay (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getQuestsTimerLeft (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getRoleEquipment (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getSeason (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getSeasonsPassed (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.getTimer (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.hasAnySeason (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.hasAvailablePrimeTimeServers (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.hasConfiguredPrimeTimeServers (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.hasPrimeTimesLeftForCurrentCycle (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.hasPrimeTimesPassedForCurrentCycle (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.hasSuitableVehicles (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.isAvailable (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.isBattlesPossible (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.isEnabled (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.isFrozen (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.isInPrimeTime (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.isModePrbActive (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.isNotSet (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.isProgressionActive (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.isSuitableVehicle (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.isWithinSeasonTime (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_PROPERTY → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.battleModifiers (Runtime property descriptor)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_PROPERTY → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.isBanned (Runtime property descriptor)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — DECLARES_PROPERTY → gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController.isOffline (Runtime property descriptor)
- gui.game_control.extension_stubs.comp7_light_controller.Comp7LightController — INHERITS → skeletons.gui.game_control.IComp7LightController (Runtime class __bases__)
- gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController.isAvailable (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController.isEnabled (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController.isFrozen (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController.isModePrbActive (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController.isProgressionActive (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController — DECLARES_PROPERTY → gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController.battleModifiers (Runtime property descriptor)
- gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController — DECLARES_PROPERTY → gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController.isBanned (Runtime property descriptor)
- gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController — DECLARES_PROPERTY → gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController.isOffline (Runtime property descriptor)
- gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.extension_stubs.comp7_light_controller.IComp7LightController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.game_control.extension_stubs.comp7_light_controller.PrimeTimeStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.extension_stubs.comp7_light_controller — IMPORTS → Event (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:29Z | runtime_introspection | Read-only REPL inventory: 72 symbols and 73 relationships.
