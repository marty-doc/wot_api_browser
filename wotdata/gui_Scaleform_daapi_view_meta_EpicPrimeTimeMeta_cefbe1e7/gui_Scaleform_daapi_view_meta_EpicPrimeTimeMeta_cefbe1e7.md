# gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:38:25Z
- Symbols: 43
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "EpicPrimeTimeMeta", 
    "PrimeTimeViewBase"
  ]
}

### gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.EpicPrimeTimeMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "as_setBackgroundSourceS", 
    "as_setCloseBtnVisibilityS", 
    "as_setFullscreenModeSupportedS", 
    "as_setHeaderTextS", 
    "as_setShadowVisibilityS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase"
  ]
}

### gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.EpicPrimeTimeMeta.as_setBackgroundSourceS

- Kind: method
- Signature: (self, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.EpicPrimeTimeMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "source"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/EpicPrimeTimeMeta.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.EpicPrimeTimeMeta.as_setCloseBtnVisibilityS

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.EpicPrimeTimeMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/EpicPrimeTimeMeta.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.EpicPrimeTimeMeta.as_setFullscreenModeSupportedS

- Kind: method
- Signature: (self, isSupported)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.EpicPrimeTimeMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isSupported"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/EpicPrimeTimeMeta.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.EpicPrimeTimeMeta.as_setHeaderTextS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.EpicPrimeTimeMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/EpicPrimeTimeMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.EpicPrimeTimeMeta.as_setShadowVisibilityS

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.EpicPrimeTimeMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/EpicPrimeTimeMeta.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "_PrimeTimeViewBase__buildDataProvider", 
    "_PrimeTimeViewBase__buildServersList", 
    "_PrimeTimeViewBase__close", 
    "_PrimeTimeViewBase__continue", 
    "_PrimeTimeViewBase__getExtraSteps", 
    "_PrimeTimeViewBase__getInfoUpdatePeriod", 
    "_PrimeTimeViewBase__invalidateServersPing", 
    "_PrimeTimeViewBase__onNotifierTriggered", 
    "_PrimeTimeViewBase__onServersUpdate", 
    "_PrimeTimeViewBase__tryGoToHangar", 
    "_PrimeTimeViewBase__updateSelectedServer", 
    "_PrimeTimeViewBase__updateSelectedServerData", 
    "_PrimeTimeViewBase__updateServersDP", 
    "_PrimeTimeViewBase__updateServersList", 
    "_RES_ROOT", 
    "_clearView", 
    "_connectionMgr", 
    "_dispose", 
    "_getActualServers", 
    "_getController", 
    "_getPrbActionName", 
    "_getPrbForcedActionName", 
    "_getServerText", 
    "_getStatusText", 
    "_getTimeText", 
    "_getWarningIcon", 
    "_hasAvailableServers", 
    "_initView", 
    "_isAlertBGVisible", 
    "_onControllerUpdated", 
    "_populate", 
    "_prepareData", 
    "_reloginController", 
    "_serverPresenterClass", 
    "_startControllerListening", 
    "_stopControllerListening", 
    "apply", 
    "closeView", 
    "selectServer"
  ], 
  "bases": [
    "gui.Scaleform.daapi.LobbySubView", 
    "gui.Scaleform.daapi.view.meta.PrimeTimeMeta.PrimeTimeMeta", 
    "gui.shared.utils.scheduled_notifications.Notifiable", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener"
  ]
}

### gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._PrimeTimeViewBase__buildDataProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._PrimeTimeViewBase__buildServersList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._PrimeTimeViewBase__close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._PrimeTimeViewBase__continue

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase", 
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

### gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._PrimeTimeViewBase__getExtraSteps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._PrimeTimeViewBase__getInfoUpdatePeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._PrimeTimeViewBase__invalidateServersPing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._PrimeTimeViewBase__onNotifierTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._PrimeTimeViewBase__onServersUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._PrimeTimeViewBase__tryGoToHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._PrimeTimeViewBase__updateSelectedServer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._PrimeTimeViewBase__updateSelectedServerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._PrimeTimeViewBase__updateServersDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._PrimeTimeViewBase__updateServersList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._clearView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._getActualServers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._getController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._getPrbActionName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._getPrbForcedActionName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._getServerText

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "serverList", 
      "serverInfo", 
      "isServerNameShort"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._getStatusText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._getTimeText

- Kind: method
- Signature: (self, serverInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._getWarningIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._hasAvailableServers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._initView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._isAlertBGVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._onControllerUpdated

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._prepareData

- Kind: method
- Signature: (self, serverList, serverInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "serverList", 
      "serverInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._startControllerListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._stopControllerListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase.apply

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase.closeView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase.selectServer

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 197, 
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

- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.EpicPrimeTimeMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.EpicPrimeTimeMeta.as_setBackgroundSourceS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.EpicPrimeTimeMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.EpicPrimeTimeMeta.as_setCloseBtnVisibilityS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.EpicPrimeTimeMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.EpicPrimeTimeMeta.as_setFullscreenModeSupportedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.EpicPrimeTimeMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.EpicPrimeTimeMeta.as_setHeaderTextS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.EpicPrimeTimeMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.EpicPrimeTimeMeta.as_setShadowVisibilityS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.EpicPrimeTimeMeta — INHERITS → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._PrimeTimeViewBase__buildDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._PrimeTimeViewBase__buildServersList (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._PrimeTimeViewBase__close (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._PrimeTimeViewBase__continue (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._PrimeTimeViewBase__getExtraSteps (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._PrimeTimeViewBase__getInfoUpdatePeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._PrimeTimeViewBase__invalidateServersPing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._PrimeTimeViewBase__onNotifierTriggered (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._PrimeTimeViewBase__onServersUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._PrimeTimeViewBase__tryGoToHangar (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._PrimeTimeViewBase__updateSelectedServer (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._PrimeTimeViewBase__updateSelectedServerData (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._PrimeTimeViewBase__updateServersDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._PrimeTimeViewBase__updateServersList (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._clearView (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._getActualServers (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._getController (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._getPrbActionName (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._getPrbForcedActionName (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._getServerText (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._getStatusText (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._getTimeText (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._getWarningIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._hasAvailableServers (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._initView (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._isAlertBGVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._onControllerUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._prepareData (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._startControllerListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase._stopControllerListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase.apply (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase.selectServer (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase — INHERITS → gui.Scaleform.daapi.LobbySubView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase — INHERITS → gui.Scaleform.daapi.view.meta.PrimeTimeMeta.PrimeTimeMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.EpicPrimeTimeMeta.PrimeTimeViewBase — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:38:25Z | runtime_introspection | Read-only REPL inventory: 43 symbols and 45 relationships.
