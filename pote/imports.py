import os
from IPython import get_ipython

def in_vscode_notebook():
    try: ip = get_ipython()
    except NameError: return False
    return (
        ip is not None
        and ip.__class__.__name__ == "ZMQInteractiveShell"
        and os.environ.get("VSCODE_PID") is not None
    )