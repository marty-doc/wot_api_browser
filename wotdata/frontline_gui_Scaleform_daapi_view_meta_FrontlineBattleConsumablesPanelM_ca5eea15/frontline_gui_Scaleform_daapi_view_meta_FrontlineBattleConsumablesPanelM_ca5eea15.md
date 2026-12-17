# frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta runtime API

- Module: frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:59Z
- Symbols: 42
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ConsumablesPanelMeta", 
    "FrontlineBattleConsumablesPanelMeta"
  ]
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "as_addEquipmentSlotS", 
    "as_addOptionalDeviceSlotS", 
    "as_addRespawnSlotS", 
    "as_addRoleSkillSlotS", 
    "as_addShellSlotS", 
    "as_handleAsObserverS", 
    "as_handleAsReplayS", 
    "as_hideGlowS", 
    "as_isVisibleS", 
    "as_resetS", 
    "as_setCoolDownPosAsPercentS", 
    "as_setCoolDownTimeS", 
    "as_setCoolDownTimeSnapshotS", 
    "as_setCurrentShellS", 
    "as_setEquipmentActivatedS", 
    "as_setGlowS", 
    "as_setItemQuantityInSlotS", 
    "as_setItemTimeQuantityInSlotS", 
    "as_setKeysToSlotsS", 
    "as_setNextShellS", 
    "as_setOptionalDeviceUsedS", 
    "as_setPanelSettingsS", 
    "as_setRespawnSlotQuantityS", 
    "as_setRespawnSlotStateS", 
    "as_setRoleSkillSlotCounterS", 
    "as_setRoleSkillSlotProgressS", 
    "as_setSPGShotResultS", 
    "as_setShellModeS", 
    "as_showEquipmentSlotsS", 
    "as_suppressNextShellBlinkS", 
    "as_updateTooltipS", 
    "onClickedToSlot", 
    "onPanelHidden", 
    "onPanelShown"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_addEquipmentSlotS

- Kind: method
- Signature: (self, idx, keyCode, sfKeyCode, quantity, timeRemaining, reloadingTime, iconPath, tooltipText, animation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "idx", 
      "keyCode", 
      "sfKeyCode", 
      "quantity", 
      "timeRemaining", 
      "reloadingTime", 
      "iconPath", 
      "tooltipText", 
      "animation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConsumablesPanelMeta.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_addOptionalDeviceSlotS

- Kind: method
- Signature: (self, idx, timeRemaining, iconPath, tooltipText, isTooltipSpecial, intCD, isUsed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "idx", 
      "timeRemaining", 
      "iconPath", 
      "tooltipText", 
      "isTooltipSpecial", 
      "intCD", 
      "isUsed"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConsumablesPanelMeta.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_addRespawnSlotS

- Kind: method
- Signature: (self, idx, keyCode, sfKeyCode, quantity, tooltipText, isTooltipSpecial, isAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "idx", 
      "keyCode", 
      "sfKeyCode", 
      "quantity", 
      "tooltipText", 
      "isTooltipSpecial", 
      "isAvailable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConsumablesPanelMeta.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_addRoleSkillSlotS

- Kind: method
- Signature: (self, idx, keyCode, sfKeyCode, quantity, timeRemaining, reloadingTime, iconPath, tooltipText, animation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "idx", 
      "keyCode", 
      "sfKeyCode", 
      "quantity", 
      "timeRemaining", 
      "reloadingTime", 
      "iconPath", 
      "tooltipText", 
      "animation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConsumablesPanelMeta.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_addShellSlotS

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "idx", 
      "keyCode", 
      "sfKeyCode", 
      "quantity", 
      "clipCapacity", 
      "shellIconPath", 
      "noShellIconPath", 
      "tooltipText", 
      "isInfinity"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConsumablesPanelMeta.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_handleAsObserverS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConsumablesPanelMeta.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_handleAsReplayS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConsumablesPanelMeta.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_hideGlowS

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConsumablesPanelMeta.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_isVisibleS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConsumablesPanelMeta.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_resetS

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slots"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConsumablesPanelMeta.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_setCoolDownPosAsPercentS

- Kind: method
- Signature: (self, idx, percent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idx", 
      "percent"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConsumablesPanelMeta.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_setCoolDownTimeS

- Kind: method
- Signature: (self, idx, duration, baseTime, startTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "idx", 
      "duration", 
      "baseTime", 
      "startTime"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConsumablesPanelMeta.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_setCoolDownTimeSnapshotS

- Kind: method
- Signature: (self, idx, time, isBaseTime, isFlash)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "idx", 
      "time", 
      "isBaseTime", 
      "isFlash"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConsumablesPanelMeta.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_setCurrentShellS

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConsumablesPanelMeta.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_setEquipmentActivatedS

- Kind: method
- Signature: (self, idx, isActivated)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idx", 
      "isActivated"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConsumablesPanelMeta.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_setGlowS

- Kind: method
- Signature: (self, idx, glowID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idx", 
      "glowID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConsumablesPanelMeta.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_setItemQuantityInSlotS

- Kind: method
- Signature: (self, idx, quantity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idx", 
      "quantity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConsumablesPanelMeta.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_setItemTimeQuantityInSlotS

- Kind: method
- Signature: (self, idx, quantity, timeRemaining, maxTime, animation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "idx", 
      "quantity", 
      "timeRemaining", 
      "maxTime", 
      "animation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConsumablesPanelMeta.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_setKeysToSlotsS

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slots"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConsumablesPanelMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_setNextShellS

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConsumablesPanelMeta.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_setOptionalDeviceUsedS

- Kind: method
- Signature: (self, idx, isUsed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idx", 
      "isUsed"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConsumablesPanelMeta.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_setPanelSettingsS

- Kind: method
- Signature: (self, settingsId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settingsId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConsumablesPanelMeta.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_setRespawnSlotQuantityS

- Kind: method
- Signature: (self, idx, quantity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idx", 
      "quantity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConsumablesPanelMeta.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_setRespawnSlotStateS

- Kind: method
- Signature: (self, idx, isAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idx", 
      "isAvailable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConsumablesPanelMeta.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_setRoleSkillSlotCounterS

- Kind: method
- Signature: (self, idx, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idx", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConsumablesPanelMeta.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_setRoleSkillSlotProgressS

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "idx", 
      "level", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0", 
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConsumablesPanelMeta.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_setSPGShotResultS

- Kind: method
- Signature: (self, shellIdx, shotResult)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "shellIdx", 
      "shotResult"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConsumablesPanelMeta.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_setShellModeS

- Kind: method
- Signature: (self, shellIdx, shellMode, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "shellIdx", 
      "shellMode", 
      "isActive"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConsumablesPanelMeta.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_showEquipmentSlotsS

- Kind: method
- Signature: (self, show)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "show"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConsumablesPanelMeta.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_suppressNextShellBlinkS

- Kind: method
- Signature: (self, suppress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "suppress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConsumablesPanelMeta.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_updateTooltipS

- Kind: method
- Signature: (self, idx, tooltipStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idx", 
      "tooltipStr"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConsumablesPanelMeta.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.onClickedToSlot

- Kind: method
- Signature: (self, keyCode, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "keyCode", 
      "idx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConsumablesPanelMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.onPanelHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConsumablesPanelMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.onPanelShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConsumablesPanelMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.FrontlineBattleConsumablesPanelMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "as_addEpicBattleEquipmentSlotS", 
    "as_showPossibleStacksS", 
    "as_updateLevelInformationS", 
    "as_updateLockedInformationS", 
    "as_updateStacksS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta"
  ]
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.FrontlineBattleConsumablesPanelMeta.as_addEpicBattleEquipmentSlotS

- Kind: method
- Signature: (self, idx, keyCode, sfKeyCode, quantity, timeRemaining, reloadingTime, iconPath, isTooltipSpecial, tooltipText, animation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.FrontlineBattleConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 11, 
    "argument_names": [
      "self", 
      "idx", 
      "keyCode", 
      "sfKeyCode", 
      "quantity", 
      "timeRemaining", 
      "reloadingTime", 
      "iconPath", 
      "isTooltipSpecial", 
      "tooltipText", 
      "animation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineBattleConsumablesPanelMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.FrontlineBattleConsumablesPanelMeta.as_showPossibleStacksS

- Kind: method
- Signature: (self, idx, stack)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.FrontlineBattleConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idx", 
      "stack"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineBattleConsumablesPanelMeta.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.FrontlineBattleConsumablesPanelMeta.as_updateLevelInformationS

- Kind: method
- Signature: (self, idx, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.FrontlineBattleConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idx", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineBattleConsumablesPanelMeta.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.FrontlineBattleConsumablesPanelMeta.as_updateLockedInformationS

- Kind: method
- Signature: (self, idx, lockedID, tooltipStr, isSlotEmpty)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.FrontlineBattleConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "idx", 
      "lockedID", 
      "tooltipStr", 
      "isSlotEmpty"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineBattleConsumablesPanelMeta.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.FrontlineBattleConsumablesPanelMeta.as_updateStacksS

- Kind: method
- Signature: (self, idx, stack)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.FrontlineBattleConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idx", 
      "stack"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineBattleConsumablesPanelMeta.py", 
    "first_line": 31, 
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

- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_addEquipmentSlotS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_addOptionalDeviceSlotS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_addRespawnSlotS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_addRoleSkillSlotS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_addShellSlotS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_handleAsObserverS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_handleAsReplayS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_hideGlowS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_isVisibleS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_resetS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_setCoolDownPosAsPercentS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_setCoolDownTimeS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_setCoolDownTimeSnapshotS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_setCurrentShellS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_setEquipmentActivatedS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_setGlowS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_setItemQuantityInSlotS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_setItemTimeQuantityInSlotS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_setKeysToSlotsS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_setNextShellS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_setOptionalDeviceUsedS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_setPanelSettingsS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_setRespawnSlotQuantityS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_setRespawnSlotStateS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_setRoleSkillSlotCounterS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_setRoleSkillSlotProgressS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_setSPGShotResultS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_setShellModeS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_showEquipmentSlotsS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_suppressNextShellBlinkS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.as_updateTooltipS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.onClickedToSlot (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.onPanelHidden (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta.onPanelShown (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.ConsumablesPanelMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.FrontlineBattleConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.FrontlineBattleConsumablesPanelMeta.as_addEpicBattleEquipmentSlotS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.FrontlineBattleConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.FrontlineBattleConsumablesPanelMeta.as_showPossibleStacksS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.FrontlineBattleConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.FrontlineBattleConsumablesPanelMeta.as_updateLevelInformationS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.FrontlineBattleConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.FrontlineBattleConsumablesPanelMeta.as_updateLockedInformationS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.FrontlineBattleConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.FrontlineBattleConsumablesPanelMeta.as_updateStacksS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.FrontlineBattleConsumablesPanelMeta — INHERITS → gui.Scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:01:59Z | runtime_introspection | Read-only REPL inventory: 42 symbols and 41 relationships.
