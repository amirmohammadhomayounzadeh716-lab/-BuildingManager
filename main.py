"""Windows/Python entry point for BuildingManager."""
from building_manager.entrypoint import *

if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        traceback.print_exception(type(exc), exc, exc.__traceback__, file=sys.stderr)
        try:
            sys.stderr.flush()
        except Exception:
            pass
        AppLogger.exception(f"Application startup failed: {exc}")
        try:
            messagebox.showerror(
                T("خطای اجرای برنامه"),
                translate_error(exc),
            )
        except Exception:
            pass
