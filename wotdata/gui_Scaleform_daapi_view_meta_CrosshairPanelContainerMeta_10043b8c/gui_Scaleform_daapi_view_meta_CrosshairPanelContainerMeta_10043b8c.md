# gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:38:11Z
- Symbols: 79
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "CrosshairPanelContainerMeta", 
    "DAAPISimpleContainerMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 74, 
  "attribute_names": [
    "as_addSpeedometerS", 
    "as_autoloaderUpdateS", 
    "as_blinkReloadTimeS", 
    "as_cancelDualGunChargeS", 
    "as_clearAverageDamageS", 
    "as_clearDistanceS", 
    "as_createGunMarkerS", 
    "as_destroyGunMarkerS", 
    "as_hideBoostS", 
    "as_isFadedS", 
    "as_playSound", 
    "as_recreateDeviceS", 
    "as_removeSpeedometerS", 
    "as_runCameraTransitionFxS", 
    "as_setAccuracyStacksProgressS", 
    "as_setAimDamageStageS", 
    "as_setAlternateZoomPositionS", 
    "as_setAmmoStockS", 
    "as_setAutoloaderPercentS", 
    "as_setAutoloaderReloadasPercentS", 
    "as_setAutoloaderReloadingS", 
    "as_setAutoreloaderSurgeStateS", 
    "as_setAuxiliaryRocketLauncherActiveS", 
    "as_setAverageDamageS", 
    "as_setBoostAsPercentS", 
    "as_setBurnoutWarningS", 
    "as_setChargeGunActiveS", 
    "as_setChargeGunStateS", 
    "as_setChargeableBurstModeS", 
    "as_setClipParamsS", 
    "as_setDispersionCircleThicknessS", 
    "as_setDistanceS", 
    "as_setEngineCrushErrorS", 
    "as_setGunMarkerColorS", 
    "as_setGunMarkersIndicatorsS", 
    "as_setHealthS", 
    "as_setIsInControllableReloadS", 
    "as_setLowChargeInitialTimeS", 
    "as_setLowChargeTimeLeftS", 
    "as_setNetSeparatorTypeS", 
    "as_setNetSeparatorVisibleS", 
    "as_setNetTypeS", 
    "as_setNetVisibleS", 
    "as_setReloadBoostBorderBlinkS", 
    "as_setReloadBoostBorderS", 
    "as_setReloadBoostS", 
    "as_setReloadingAsPercentS", 
    "as_setReloadingCounterShownS", 
    "as_setReloadingS", 
    "as_setScaleS", 
    "as_setSecondaryGunMarkerActiveS", 
    "as_setSettingsS", 
    "as_setSharedLayoutS", 
    "as_setShellCalibrationStateS", 
    "as_setShellChangeTimeS", 
    "as_setShotFlyTimesS", 
    "as_setSizeS", 
    "as_setSpeedModeS", 
    "as_setTwinGunMarkerActiveS", 
    "as_setTwinGunMarkerStateS", 
    "as_setViewS", 
    "as_setZoomS", 
    "as_showBoostS", 
    "as_showPenetrationFxS", 
    "as_showShotS", 
    "as_startDualGunChargingS", 
    "as_stopBurnoutWarningS", 
    "as_stopEngineCrushErrorS", 
    "as_updateAmmoStateS", 
    "as_updateBurnoutS", 
    "as_updateDualGunMarkerStateS", 
    "as_updatePlayerInfoS", 
    "as_updateScaleWidgetS", 
    "as_updateSpeedS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.DAAPISimpleContainerMeta.DAAPISimpleContainerMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_addSpeedometerS

- Kind: method
- Signature: (self, maxSpeedNormalMode, maxSpeedSpeedMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "maxSpeedNormalMode", 
      "maxSpeedSpeedMode"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_autoloaderUpdateS

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "timeLeft", 
      "baseTime", 
      "isCritical", 
      "isTimerOn", 
      "isRedText"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_blinkReloadTimeS

- Kind: method
- Signature: (self, blinkType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "blinkType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_cancelDualGunChargeS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_clearAverageDamageS

- Kind: method
- Signature: (self, immediate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "immediate"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_clearDistanceS

- Kind: method
- Signature: (self, immediate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "immediate"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_createGunMarkerS

- Kind: method
- Signature: (self, viewID, linkage, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "viewID", 
      "linkage", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_destroyGunMarkerS

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_hideBoostS

- Kind: method
- Signature: (self, showAnimation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "showAnimation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_isFadedS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_playSound

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_recreateDeviceS

- Kind: method
- Signature: (self, offsetX, offsetY)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "offsetX", 
      "offsetY"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_removeSpeedometerS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_runCameraTransitionFxS

- Kind: method
- Signature: (self, direction, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "direction", 
      "duration"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setAccuracyStacksProgressS

- Kind: method
- Signature: (self, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "count"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setAimDamageStageS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setAlternateZoomPositionS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setAmmoStockS

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "quantity", 
      "quantityInClip", 
      "clipState", 
      "clipReloaded"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setAutoloaderPercentS

- Kind: method
- Signature: (self, percent, sec, isCritical, isTimerOn, isTimerRed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "percent", 
      "sec", 
      "isCritical", 
      "isTimerOn", 
      "isTimerRed"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setAutoloaderReloadasPercentS

- Kind: method
- Signature: (self, percent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "percent"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setAutoloaderReloadingS

- Kind: method
- Signature: (self, duration, baseTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "duration", 
      "baseTime"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setAutoreloaderSurgeStateS

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setAuxiliaryRocketLauncherActiveS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setAverageDamageS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setBoostAsPercentS

- Kind: method
- Signature: (self, percent, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "percent", 
      "duration"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setBurnoutWarningS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setChargeGunActiveS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setChargeGunStateS

- Kind: method
- Signature: (self, progress, stacks, isShootBlock)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "progress", 
      "stacks", 
      "isShootBlock"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setChargeableBurstModeS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setClipParamsS

- Kind: method
- Signature: (self, clipCapacity, burst, reloadingType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "clipCapacity", 
      "burst", 
      "reloadingType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setDispersionCircleThicknessS

- Kind: method
- Signature: (self, isBold)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isBold"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setDistanceS

- Kind: method
- Signature: (self, dist)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dist"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setEngineCrushErrorS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setGunMarkerColorS

- Kind: method
- Signature: (self, name, colorName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "colorName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setGunMarkersIndicatorsS

- Kind: method
- Signature: (self, indicators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "indicators"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setHealthS

- Kind: method
- Signature: (self, percent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "percent"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setIsInControllableReloadS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setLowChargeInitialTimeS

- Kind: method
- Signature: (self, baseTime, lowChargeTime, almostFinishedTime, lowChargeCap)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "baseTime", 
      "lowChargeTime", 
      "almostFinishedTime", 
      "lowChargeCap"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setLowChargeTimeLeftS

- Kind: method
- Signature: (self, timeLeft, state, isReplay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "timeLeft", 
      "state", 
      "isReplay"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setNetSeparatorTypeS

- Kind: method
- Signature: (self, netSeparatorType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "netSeparatorType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setNetSeparatorVisibleS

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setNetTypeS

- Kind: method
- Signature: (self, netType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "netType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setNetVisibleS

- Kind: method
- Signature: (self, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mask"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setReloadBoostBorderBlinkS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setReloadBoostBorderS

- Kind: method
- Signature: (self, boostVisible, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "boostVisible", 
      "active"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setReloadBoostS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setReloadingAsPercentS

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "time", 
      "percent", 
      "isReloading", 
      "isShotAvailable"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setReloadingCounterShownS

- Kind: method
- Signature: (self, visible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "visible"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setReloadingS

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "duration", 
      "baseTime", 
      "startTime", 
      "isReloading", 
      "isShotAvailable"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setScaleS

- Kind: method
- Signature: (self, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scale"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setSecondaryGunMarkerActiveS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setSettingsS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setSharedLayoutS

- Kind: method
- Signature: (self, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 376, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setShellCalibrationStateS

- Kind: method
- Signature: (self, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mask"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setShellChangeTimeS

- Kind: method
- Signature: (self, quickChangerIsActive, intuitionCooldown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "quickChangerIsActive", 
      "intuitionCooldown"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setShotFlyTimesS

- Kind: method
- Signature: (self, shotFlyTimes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shotFlyTimes"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setSizeS

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "width", 
      "height"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setSpeedModeS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setTwinGunMarkerActiveS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setTwinGunMarkerStateS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setViewS

- Kind: method
- Signature: (self, viewId, settingId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewId", 
      "settingId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setZoomS

- Kind: method
- Signature: (self, zoomStr, zoomFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "zoomStr", 
      "zoomFactor"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_showBoostS

- Kind: method
- Signature: (self, duration, baseTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "duration", 
      "baseTime"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_showPenetrationFxS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_showShotS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_startDualGunChargingS

- Kind: method
- Signature: (self, timeLeft, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "timeLeft", 
      "totalTime"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_stopBurnoutWarningS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_stopEngineCrushErrorS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_updateAmmoStateS

- Kind: method
- Signature: (self, ammoState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ammoState"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_updateBurnoutS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_updateDualGunMarkerStateS

- Kind: method
- Signature: (self, markerState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerState"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_updatePlayerInfoS

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_updateScaleWidgetS

- Kind: method
- Signature: (self, positionValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "positionValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_updateSpeedS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrosshairPanelContainerMeta.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.DAAPISimpleContainerMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "as_disposeS", 
    "as_populateS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule"
  ]
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.DAAPISimpleContainerMeta.as_disposeS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.DAAPISimpleContainerMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/DAAPISimpleContainerMeta.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.DAAPISimpleContainerMeta.as_populateS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.DAAPISimpleContainerMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/DAAPISimpleContainerMeta.py", 
    "first_line": 11, 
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

- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_addSpeedometerS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_autoloaderUpdateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_blinkReloadTimeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_cancelDualGunChargeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_clearAverageDamageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_clearDistanceS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_createGunMarkerS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_destroyGunMarkerS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_hideBoostS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_isFadedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_playSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_recreateDeviceS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_removeSpeedometerS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_runCameraTransitionFxS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setAccuracyStacksProgressS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setAimDamageStageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setAlternateZoomPositionS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setAmmoStockS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setAutoloaderPercentS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setAutoloaderReloadasPercentS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setAutoloaderReloadingS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setAutoreloaderSurgeStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setAuxiliaryRocketLauncherActiveS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setAverageDamageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setBoostAsPercentS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setBurnoutWarningS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setChargeGunActiveS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setChargeGunStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setChargeableBurstModeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setClipParamsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setDispersionCircleThicknessS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setDistanceS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setEngineCrushErrorS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setGunMarkerColorS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setGunMarkersIndicatorsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setHealthS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setIsInControllableReloadS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setLowChargeInitialTimeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setLowChargeTimeLeftS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setNetSeparatorTypeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setNetSeparatorVisibleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setNetTypeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setNetVisibleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setReloadBoostBorderBlinkS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setReloadBoostBorderS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setReloadBoostS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setReloadingAsPercentS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setReloadingCounterShownS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setReloadingS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setScaleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setSecondaryGunMarkerActiveS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setSettingsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setSharedLayoutS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setShellCalibrationStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setShellChangeTimeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setShotFlyTimesS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setSizeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setSpeedModeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setTwinGunMarkerActiveS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setTwinGunMarkerStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setViewS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_setZoomS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_showBoostS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_showPenetrationFxS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_showShotS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_startDualGunChargingS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_stopBurnoutWarningS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_stopEngineCrushErrorS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_updateAmmoStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_updateBurnoutS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_updateDualGunMarkerStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_updatePlayerInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_updateScaleWidgetS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta.as_updateSpeedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta — INHERITS → gui.Scaleform.daapi.view.meta.DAAPISimpleContainerMeta.DAAPISimpleContainerMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.DAAPISimpleContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.DAAPISimpleContainerMeta.as_disposeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.DAAPISimpleContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.DAAPISimpleContainerMeta.as_populateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.DAAPISimpleContainerMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:38:11Z | runtime_introspection | Read-only REPL inventory: 79 symbols and 78 relationships.
