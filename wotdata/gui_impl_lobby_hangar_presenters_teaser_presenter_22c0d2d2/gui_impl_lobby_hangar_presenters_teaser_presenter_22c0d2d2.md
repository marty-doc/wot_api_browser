# gui.impl.lobby.hangar.presenters.teaser_presenter runtime API

- Module: gui.impl.lobby.hangar.presenters.teaser_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:21:19Z
- Symbols: 78
- Resources: 0

## Runtime symbols

### gui.impl.lobby.hangar.presenters.teaser_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "GF_RES_PROTOCOL", 
    "IPromoController", 
    "IPromoLogger", 
    "ImageHelper", 
    "PROMO_SOUNDS", 
    "PromoLogActions", 
    "SoundGroups", 
    "TeaserModel", 
    "TeaserPresenter", 
    "Type", 
    "ViewComponent", 
    "absolute_import", 
    "dependency", 
    "getTextureLinkByID", 
    "partial"
  ]
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.GF_RES_PROTOCOL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CACHED_IMG", 
    "CAMO", 
    "IMG", 
    "PNUM", 
    "SWF"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "getPromoCount", 
    "getUrlWithAuthParams", 
    "isActive", 
    "isPromoOpen", 
    "isTeaserOpen", 
    "onNewTeaserReceived", 
    "onPromoCountChanged", 
    "onTeaserClosed", 
    "onTeaserShown", 
    "setNewTeaserData", 
    "setUnreadPromoCount", 
    "showFieldPost", 
    "showLastTeaserPromo", 
    "showPromo", 
    "subscribePresenter", 
    "unsubscribePresenter"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.getPromoCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 860, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.getUrlWithAuthParams

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 881, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.isPromoOpen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController"
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.isTeaserOpen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 878, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.setNewTeaserData

- Kind: method
- Signature: (self, teaserData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "teaserData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 866, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.setUnreadPromoCount

- Kind: method
- Signature: (self, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 875, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.showFieldPost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.showLastTeaserPromo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.showPromo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "url", 
      "closeCallback", 
      "source"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 863, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.subscribePresenter

- Kind: method
- Signature: (self, presentCb)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "presentCb"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 884, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.unsubscribePresenter

- Kind: method
- Signature: (self, presentCb)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "presentCb"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 887, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "fini", 
    "getLoggingFuture", 
    "logAction", 
    "logTeaserAction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoLogger.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/promo.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoLogger.getLoggingFuture

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoLogger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "teaserData"
    ], 
    "code_flags": 75, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/promo.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoLogger.logAction

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/promo.py", 
    "first_line": 2, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoLogger.logTeaserAction

- Kind: method
- Signature: (self, teaserData, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoLogger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "teaserData"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/promo.py", 
    "first_line": 5, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ImageHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getMemoryTexturePath", 
    "removeTextureFromMemory", 
    "requestImageByUrl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ImageHelper.getMemoryTexturePath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ImageHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "image", 
      "temp"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/image_helper.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ImageHelper.removeTextureFromMemory

- Kind: method
- Signature: (textureID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ImageHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "textureID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/image_helper.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ImageHelper.requestImageByUrl

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ImageHelper", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "url", 
      "callback", 
      "size", 
      "defaultGetter"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/image_helper.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.PROMO_SOUNDS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "INFO_TEASER", 
    "SALE_TEASER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.PromoLogActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CLOSED_BY_USER", 
    "GET_MOST_IMPORTANT", 
    "KILLED_BY_SYSTEM", 
    "OPEN_FROM_MENU", 
    "OPEN_FROM_TEASER", 
    "OPEN_IN_OLD", 
    "RECEIVED_WGNC"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getDescription", 
    "getFinishTime", 
    "getImage", 
    "getIsVideo", 
    "getPostCounter", 
    "getText", 
    "getType", 
    "onClick", 
    "onClose", 
    "setDescription", 
    "setFinishTime", 
    "setImage", 
    "setIsVideo", 
    "setPostCounter", 
    "setText", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/teaser_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/teaser_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.getFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/teaser_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.getImage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/teaser_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.getIsVideo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/teaser_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.getPostCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/teaser_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.getText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/teaser_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/teaser_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/teaser_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.setFinishTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/teaser_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.setImage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/teaser_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.setIsVideo

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/teaser_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.setPostCounter

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/teaser_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.setText

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/teaser_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/teaser_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_SALE_PROMO_TYPE", 
    "_TeaserPresenter__clear", 
    "_TeaserPresenter__onClick", 
    "_TeaserPresenter__onClose", 
    "_TeaserPresenter__onImageLoaded", 
    "_TeaserPresenter__onTeaserReceived", 
    "_TeaserPresenter__prepareData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_promoController", 
    "prepare", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter._TeaserPresenter__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/teaser_presenter.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter._TeaserPresenter__onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/teaser_presenter.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter._TeaserPresenter__onClose

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byUser"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/teaser_presenter.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter._TeaserPresenter__onImageLoaded

- Kind: method
- Signature: (self, requestedTeaserID, image)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "requestedTeaserID", 
      "image"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/teaser_presenter.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter._TeaserPresenter__onTeaserReceived

- Kind: method
- Signature: (self, teaserData, showCallback, closeCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "teaserData", 
      "showCallback", 
      "closeCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/teaser_presenter.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter._TeaserPresenter__prepareData

- Kind: method
- Signature: (self, teaserData, promoCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "teaserData", 
      "promoCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/teaser_presenter.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/teaser_presenter.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/teaser_presenter.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/teaser_presenter.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter"
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.Type

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "NEWS", 
    "NONE", 
    "SHOPPROMO", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resId"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "viewFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "destroy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.getTextureLinkByID

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "imageID", 
      "prefix"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "img://"
    ], 
    "filename": "scripts/client/gui/shared/image_helper.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.teaser_presenter.partial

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.hangar.presenters.teaser_presenter.GF_RES_PROTOCOL — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.getPromoCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.getUrlWithAuthParams (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.isActive (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.isTeaserOpen (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.setNewTeaserData (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.setUnreadPromoCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.showFieldPost (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.showLastTeaserPromo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.showPromo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.subscribePresenter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.unsubscribePresenter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController.isPromoOpen (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoLogger — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoLogger.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoLogger — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoLogger.getLoggingFuture (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoLogger — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoLogger.logAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoLogger — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoLogger.logTeaserAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.IPromoLogger — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ImageHelper — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.ImageHelper.getMemoryTexturePath (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ImageHelper — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.ImageHelper.removeTextureFromMemory (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ImageHelper — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.ImageHelper.requestImageByUrl (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ImageHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.teaser_presenter.PROMO_SOUNDS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.teaser_presenter.PromoLogActions — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.getDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.getFinishTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.getImage (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.getIsVideo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.getPostCounter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.getText (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.getType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.setDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.setFinishTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.setImage (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.setIsVideo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.setPostCounter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.setText (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel.setType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter._TeaserPresenter__clear (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter._TeaserPresenter__onClick (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter._TeaserPresenter__onClose (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter._TeaserPresenter__onImageLoaded (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter._TeaserPresenter__onTeaserReceived (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter._TeaserPresenter__prepareData (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter.prepare (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.teaser_presenter.TeaserPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.teaser_presenter.Type — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.teaser_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.teaser_presenter.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.teaser_presenter — IMPORTS → SoundGroups (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.teaser_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:21:19Z | runtime_introspection | Read-only REPL inventory: 78 symbols and 78 relationships.
