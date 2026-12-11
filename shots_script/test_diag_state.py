def test_dump_state():
    from PySide6.QtWidgets import QApplication
    from tools.paint import PaintTool
    app = QApplication.instance()
    out = []
    out.append(f"mods={int(QApplication.keyboardModifiers().value) if hasattr(QApplication.keyboardModifiers(),'value') else QApplication.keyboardModifiers()}")
    out.append(f"mouse={QApplication.mouseButtons()}")
    for k in ("sample_armed", "current_texture", "current_material", "current_is_default", "current_color", "current_opacity"):
        out.append(f"{k}={getattr(PaintTool, k, None)!r}"[:200])
    out.append(f"modal={QApplication.activeModalWidget()!r} popup={QApplication.activePopupWidget()!r}")
    out.append(f"toplevels={len(app.topLevelWidgets())} visible={sum(1 for w in app.topLevelWidgets() if w.isVisible())}")
    out.append(f"focus={QApplication.focusWidget()!r}")
    open("shots/diag_state.txt", "a").write("\n".join(out) + "\n----\n")
