"""Register the '/save' command to save the world.

When executed, this command sends a "Saving world" message, triggers a world
save on the server, and then notifies the client that the world has been
saved.
"""

from command_api import register_command, set_command_executable,
    send_chat_message, server_save


def _save_command_callback(client_id: int, parts: list[str]) -> bool:
    """
    Callback to execute the save command.

    Returns True if executed successfully; False if usage text should be shown.
    """
    if len(parts) != 1:
        return False

    send_chat_message(client_id, "Saving world")
    server_save()
    send_chat_message(client_id, "World saved")
    return True


# Register and enable the 'save' command on import.
_command_node = register_command(
    name="save",
    help_text="/save - save the world",
    callback=_save_command_callback,
)
set_command_executable(_command_node)
Success. Updated the following files:
A /Users/joyyang/Documents/p4/register_command_save.py
**Fixing import statement**

The import line has syntax issues; I'll wrap the imports in parentheses.
M /Users/joyyang/Documents/p4/register_command_save.py
@@ -7,4 +7,8 @@
 
-from command_api import register_command, set_command_executable,
-    send_chat_message, server_save
+from command_api import (
+    register_command,
+    set_command_executable,
+    send_chat_message,
+    server_save,
+)
 
Success. Updated the following files:
M /Users/joyyang/Documents/p4/register_command_save.py
**Checking pre-commit configuration**

I'll look for the .pre-commit-config.yaml file to prepare for the next run.
fatal: not a git repository (or any of the parent directories): .git
**Verifying current paths**

It appears I'm outside the git repository. The current working directory is a bit confusing. I'll check PWD for clarity.
/Users/joyyang/Documents/p4
**Checking repository status**

I'm noticing that I'm in a directory without Git. No hooks or checks can run here.
Python 3.11.7
**Adjusting environment settings**

I need to resolve the permission error for __pycache__. I'll set PYTHONDONTWRITEBYTECODE=1 and recompile.
"""Register the '/save' command to save the world.

When executed, this command sends a "Saving world" message, triggers a world
save on the server, and then notifies the client that the world has been
saved.
"""

from command_api import (
    register_command,
    set_command_executable,
    send_chat_message,
    server_save,
)


def _save_command_callback(client_id: int, parts: list[str]) -> bool:
    """
    Callback to execute the save command.

    Returns True if executed successfully; False if usage text should be shown.
"""Register the '/save' command to save the world.

When executed, this command sends a "Saving world" message, triggers a world
save on the server, and then notifies the client that the world has been
saved.
"""

from command_api import (
    register_command,
    set_command_executable,
    send_chat_message,
    server_save,
)


def _save_command_callback(client_id: int, parts: list[str]) -> bool:
    """
    Callback to execute the save command.

    Returns True if executed successfully; False if usage text should be shown.
    """
    if len(parts) != 1:
        return False

    send_chat_message(client_id, "Saving world")
    server_save()
    send_chat_message(client_id, "World saved")
    return True


# Register and enable the 'save' command on import.
_command_node = register_command(
    name="save",
    help_text="/save - save the world",
    callback=_save_command_callback,
)
set_command_executable(_command_node)