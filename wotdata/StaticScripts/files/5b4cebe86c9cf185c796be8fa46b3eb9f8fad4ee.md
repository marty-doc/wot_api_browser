# Static script analysis

- Source: scripts/client/gui/impl/lobby/account_completion/common/base_wgnp_overlay_view.pyc
- Source type: loose
- Package: 
- SHA-1: 0ffd1a9b1e09d1e6d5d26a6b6edd48173e68ce18
- Status: **BYTECODE_DECOMPILED**
- Module: base_wgnp_overlay_view

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- BaseWGNPOverlayView — class (line 12)
  - Bases: BaseOverlayView
- BaseWGNPOverlayView.__metaclass__ — assignment (line 13)
- BaseWGNPOverlayView.__slots__ — assignment (line 14)
- BaseWGNPOverlayView._TITLE — assignment (line 15)
- BaseWGNPOverlayView._SUBTITLE — assignment (line 16)
- BaseWGNPOverlayView.viewModel — property (line 18)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- BaseWGNPOverlayView.activate — method (line 22)
  - Arguments: self
- BaseWGNPOverlayView.deactivate — method (line 27)
  - Arguments: self
- BaseWGNPOverlayView._onLoading — method (line 32)
  - Arguments: self
- BaseWGNPOverlayView._confirmClickedHandler — method (line 37)
  - Arguments: self
  - Decorators: Attribute(value=Name(id='wg_async', ctx=Load()), attr='wg_async', ctx=Load())
- BaseWGNPOverlayView._confirmClickedHandler.response — assignment (line 45)
- BaseWGNPOverlayView._warningTimerHandler — method (line 55)
  - Arguments: self
- BaseWGNPOverlayView._updateConfirmButtonAvailability — method (line 59)
  - Arguments: self
  - Decorators: Name(id='abstractmethod', ctx=Load())
- BaseWGNPOverlayView._validateInput — method (line 63)
  - Arguments: self
  - Decorators: Name(id='abstractmethod', ctx=Load())
- BaseWGNPOverlayView._doRequest — method (line 67)
  - Arguments: self
  - Decorators: Name(id='abstractmethod', ctx=Load())
- BaseWGNPOverlayView._handleSuccess — method (line 71)
  - Arguments: self; response
- BaseWGNPOverlayView._handleError — method (line 74)
  - Arguments: self; response
  - Decorators: Name(id='abstractmethod', ctx=Load())
- BaseWGNPOverlayView._setWarning — method (line 78)
  - Arguments: self; text; countDown
  - Defaults: Str(s=''); Num(n=0)

## Imports and inheritance

- base_wgnp_overlay_view -> abc (IMPORTS, line 2)
- base_wgnp_overlay_view -> typing (IMPORTS, line 3)
- base_wgnp_overlay_view -> wg_async (IMPORTS, line 4)
- base_wgnp_overlay_view -> gui.impl.gen (IMPORTS, line 5)
- base_wgnp_overlay_view -> gui.impl.lobby.account_completion.common.base_overlay_view (IMPORTS, line 6)
- base_wgnp_overlay_view -> gui.impl.lobby.account_completion.curtain.curtain_view (IMPORTS, line 7)
- base_wgnp_overlay_view -> wg_async (IMPORTS, line 9)
- base_wgnp_overlay_view -> gui.impl.gen.view_models.views.lobby.account_completion.common.base_wgnp_overlay_view_model (IMPORTS, line 10)
- base_wgnp_overlay_view.BaseWGNPOverlayView -> BaseOverlayView (INHERITS, line 12)

## Function and method calls

- BaseWGNPOverlayView -> R.invalid (line 15)
- BaseWGNPOverlayView -> R.invalid (line 16)
- BaseWGNPOverlayView.viewModel -> super().getViewModel (line 20)
- BaseWGNPOverlayView.viewModel -> super (line 20)
- BaseWGNPOverlayView.activate -> super().activate (line 23)
- BaseWGNPOverlayView.activate -> super (line 23)
- BaseWGNPOverlayView.deactivate -> super().deactivate (line 30)
- BaseWGNPOverlayView.deactivate -> super (line 30)
- BaseWGNPOverlayView._onLoading -> super()._onLoading (line 33)
- BaseWGNPOverlayView._onLoading -> super (line 33)
- BaseWGNPOverlayView._onLoading -> self.viewModel.setTitle (line 34)
- BaseWGNPOverlayView._onLoading -> self.viewModel.setSubTitle (line 35)
- BaseWGNPOverlayView._confirmClickedHandler -> self.viewModel.setIsConfirmEnabled (line 41)
- BaseWGNPOverlayView._confirmClickedHandler -> self._validateInput (line 42)
- BaseWGNPOverlayView._confirmClickedHandler -> self._setWaiting (line 44)
- BaseWGNPOverlayView._confirmClickedHandler -> wg_async.wg_await (line 45)
- BaseWGNPOverlayView._confirmClickedHandler -> self._doRequest (line 45)
- BaseWGNPOverlayView._confirmClickedHandler -> self._setWaiting (line 48)
- BaseWGNPOverlayView._confirmClickedHandler -> self._updateConfirmButtonAvailability (line 49)
- BaseWGNPOverlayView._confirmClickedHandler -> response.isSuccess (line 50)
- BaseWGNPOverlayView._confirmClickedHandler -> self._handleSuccess (line 51)
- BaseWGNPOverlayView._confirmClickedHandler -> self._handleError (line 53)
- BaseWGNPOverlayView._warningTimerHandler -> self._setWarning (line 56)
- BaseWGNPOverlayView._warningTimerHandler -> self._updateConfirmButtonAvailability (line 57)
- BaseWGNPOverlayView._handleSuccess -> CurtainWindow.getInstance().close (line 72)
- BaseWGNPOverlayView._handleSuccess -> CurtainWindow.getInstance (line 72)
- BaseWGNPOverlayView._setWarning -> self.viewModel.transaction (line 79)
- BaseWGNPOverlayView._setWarning -> model.setWarningText (line 80)
- BaseWGNPOverlayView._setWarning -> model.setWarningCountdown (line 81)
- BaseWGNPOverlayView._setWarning -> model.setIsConfirmEnabled (line 82)

## Attribute access

- typing.TYPE_CHECKING [LOAD] (line 8)
- R.invalid [LOAD] (line 15)
- R.invalid [LOAD] (line 16)
- super().getViewModel [LOAD] (line 20)
- super().activate [LOAD] (line 23)
- self.viewModel.onConfirmClicked [STORE] (line 24)
- self.viewModel [LOAD] (line 24)
- self._confirmClickedHandler [LOAD] (line 24)
- self.viewModel.onWarningTimer [STORE] (line 25)
- self.viewModel [LOAD] (line 25)
- self._warningTimerHandler [LOAD] (line 25)
- self.viewModel.onConfirmClicked [STORE] (line 28)
- self.viewModel [LOAD] (line 28)
- self._confirmClickedHandler [LOAD] (line 28)
- self.viewModel.onWarningTimer [STORE] (line 29)
- self.viewModel [LOAD] (line 29)
- self._warningTimerHandler [LOAD] (line 29)
- super().deactivate [LOAD] (line 30)
- super()._onLoading [LOAD] (line 33)
- self.viewModel.setTitle [LOAD] (line 34)
- self.viewModel [LOAD] (line 34)
- self._TITLE [LOAD] (line 34)
- self.viewModel.setSubTitle [LOAD] (line 35)
- self.viewModel [LOAD] (line 35)
- self._SUBTITLE [LOAD] (line 35)
- self.isActive [LOAD] (line 39)
- self.viewModel.setIsConfirmEnabled [LOAD] (line 41)
- self.viewModel [LOAD] (line 41)
- self._validateInput [LOAD] (line 42)
- self._setWaiting [LOAD] (line 44)
- wg_async.wg_await [LOAD] (line 45)
- self._doRequest [LOAD] (line 45)
- self.isActive [LOAD] (line 46)
- self._setWaiting [LOAD] (line 48)
- self._updateConfirmButtonAvailability [LOAD] (line 49)
- response.isSuccess [LOAD] (line 50)
- self._handleSuccess [LOAD] (line 51)
- self._handleError [LOAD] (line 53)
- self._setWarning [LOAD] (line 56)
- self._updateConfirmButtonAvailability [LOAD] (line 57)
- CurtainWindow.getInstance().close [LOAD] (line 72)
- CurtainWindow.getInstance [LOAD] (line 72)
- self.viewModel.transaction [LOAD] (line 79)
- self.viewModel [LOAD] (line 79)
- model.setWarningText [LOAD] (line 80)
- model.setWarningCountdown [LOAD] (line 81)
- model.setIsConfirmEnabled [LOAD] (line 82)

## Control flow and exception handling

- IF in base_wgnp_overlay_view (line 8)
- RETURN in BaseWGNPOverlayView.viewModel (line 20)
- AUGMENTED_ASSIGNMENT in BaseWGNPOverlayView.activate (line 24)
- AUGMENTED_ASSIGNMENT in BaseWGNPOverlayView.activate (line 25)
- AUGMENTED_ASSIGNMENT in BaseWGNPOverlayView.deactivate (line 28)
- AUGMENTED_ASSIGNMENT in BaseWGNPOverlayView.deactivate (line 29)
- IF in BaseWGNPOverlayView._confirmClickedHandler (line 39)
- RETURN in BaseWGNPOverlayView._confirmClickedHandler (line 40)
- IF in BaseWGNPOverlayView._confirmClickedHandler (line 42)
- RETURN in BaseWGNPOverlayView._confirmClickedHandler (line 43)
- YIELD in BaseWGNPOverlayView._confirmClickedHandler (line 45)
- IF in BaseWGNPOverlayView._confirmClickedHandler (line 46)
- RETURN in BaseWGNPOverlayView._confirmClickedHandler (line 47)
- IF in BaseWGNPOverlayView._confirmClickedHandler (line 50)
- RAISE in BaseWGNPOverlayView._updateConfirmButtonAvailability (line 61)
- RAISE in BaseWGNPOverlayView._validateInput (line 65)
- RAISE in BaseWGNPOverlayView._doRequest (line 69)
- RAISE in BaseWGNPOverlayView._handleError (line 76)
- WITH in BaseWGNPOverlayView._setWarning (line 79)

## Name references

- typing in base_wgnp_overlay_view (line 8)
- ABCMeta in BaseWGNPOverlayView (line 13)
- R in BaseWGNPOverlayView (line 15)
- R in BaseWGNPOverlayView (line 16)
- super in BaseWGNPOverlayView.viewModel (line 20)
- BaseWGNPOverlayView in BaseWGNPOverlayView.viewModel (line 20)
- self in BaseWGNPOverlayView.viewModel (line 20)
- super in BaseWGNPOverlayView.activate (line 23)
- BaseWGNPOverlayView in BaseWGNPOverlayView.activate (line 23)
- self in BaseWGNPOverlayView.activate (line 23)
- args in BaseWGNPOverlayView.activate (line 23)
- kwargs in BaseWGNPOverlayView.activate (line 23)
- self in BaseWGNPOverlayView.activate (line 24)
- self in BaseWGNPOverlayView.activate (line 24)
- self in BaseWGNPOverlayView.activate (line 25)
- self in BaseWGNPOverlayView.activate (line 25)
- self in BaseWGNPOverlayView.deactivate (line 28)
- self in BaseWGNPOverlayView.deactivate (line 28)
- self in BaseWGNPOverlayView.deactivate (line 29)
- self in BaseWGNPOverlayView.deactivate (line 29)
- super in BaseWGNPOverlayView.deactivate (line 30)
- BaseWGNPOverlayView in BaseWGNPOverlayView.deactivate (line 30)
- self in BaseWGNPOverlayView.deactivate (line 30)
- super in BaseWGNPOverlayView._onLoading (line 33)
- BaseWGNPOverlayView in BaseWGNPOverlayView._onLoading (line 33)
- self in BaseWGNPOverlayView._onLoading (line 33)
- args in BaseWGNPOverlayView._onLoading (line 33)
- kwargs in BaseWGNPOverlayView._onLoading (line 33)
- self in BaseWGNPOverlayView._onLoading (line 34)
- self in BaseWGNPOverlayView._onLoading (line 34)
- self in BaseWGNPOverlayView._onLoading (line 35)
- self in BaseWGNPOverlayView._onLoading (line 35)
- self in BaseWGNPOverlayView._confirmClickedHandler (line 39)
- self in BaseWGNPOverlayView._confirmClickedHandler (line 41)
- False in BaseWGNPOverlayView._confirmClickedHandler (line 41)
- self in BaseWGNPOverlayView._confirmClickedHandler (line 42)
- self in BaseWGNPOverlayView._confirmClickedHandler (line 44)
- True in BaseWGNPOverlayView._confirmClickedHandler (line 44)
- wg_async in BaseWGNPOverlayView._confirmClickedHandler (line 45)
- self in BaseWGNPOverlayView._confirmClickedHandler (line 45)
- self in BaseWGNPOverlayView._confirmClickedHandler (line 46)
- self in BaseWGNPOverlayView._confirmClickedHandler (line 48)
- False in BaseWGNPOverlayView._confirmClickedHandler (line 48)
- self in BaseWGNPOverlayView._confirmClickedHandler (line 49)
- response in BaseWGNPOverlayView._confirmClickedHandler (line 50)
- self in BaseWGNPOverlayView._confirmClickedHandler (line 51)
- response in BaseWGNPOverlayView._confirmClickedHandler (line 51)
- self in BaseWGNPOverlayView._confirmClickedHandler (line 53)
- response in BaseWGNPOverlayView._confirmClickedHandler (line 53)
- self in BaseWGNPOverlayView._warningTimerHandler (line 56)
- self in BaseWGNPOverlayView._warningTimerHandler (line 57)
- NotImplementedError in BaseWGNPOverlayView._updateConfirmButtonAvailability (line 61)
- NotImplementedError in BaseWGNPOverlayView._validateInput (line 65)
- NotImplementedError in BaseWGNPOverlayView._doRequest (line 69)
- CurtainWindow in BaseWGNPOverlayView._handleSuccess (line 72)
- NotImplementedError in BaseWGNPOverlayView._handleError (line 76)
- self in BaseWGNPOverlayView._setWarning (line 79)
- model in BaseWGNPOverlayView._setWarning (line 80)
- text in BaseWGNPOverlayView._setWarning (line 80)
- model in BaseWGNPOverlayView._setWarning (line 81)
- countDown in BaseWGNPOverlayView._setWarning (line 81)
- model in BaseWGNPOverlayView._setWarning (line 82)
- countDown in BaseWGNPOverlayView._setWarning (line 82)
