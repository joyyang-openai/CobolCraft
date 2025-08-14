"""
Module to register the 'save' command, which saves the world and notifies the client.
"""

from framework import register_command, set_command_executable, send_chat_message, server_save


def _save_callback(client_id: int, parts: list[str]) -> bool:
    """
    Execute the save command.

    Args:
        client_id: ID of the requesting client.
        parts: Parsed command arguments.

    Returns:
        True if the command executed; False if usage should be printed.
    """
    # Ensure exactly one part (the command itself) without extra arguments
    if len(parts) != 1:
        return False

    send_chat_message(client_id, "Saving world")
    server_save()
    send_chat_message(client_id, "World saved")

    return True


def register_save_command() -> None:
    """
    Register the 'save' command callback with the command registry.
    """
    node = register_command(
        name="save",
        help_text="/save - save the world",
        callback=_save_callback,
    )
    set_command_executable(node)


# Register the command at import time
register_save_command()
Success. Updated the following files:
A /Users/joyyang/Documents/p4/register_save.py
absent
fatal: not a git repository (or any of the parent directories): .git
"""
Module to register the 'save' command, which saves the world and notifies the client.
"""

from framework import register_command, set_command_executable, send_chat_message, server_save


def _save_callback(client_id: int, parts: list[str]) -> bool:
    """
    Execute the save command.

    Args:
        client_id: ID of the requesting client.
        parts: Parsed command arguments.

    Returns:
        True if the command executed; False if usage should be printed.
    """
    # Ensure exactly one part (the command itself) without extra arguments
    if len(parts) != 1:
        return False

    send_chat_message(client_id, "Saving world")
    server_save()
    send_chat_message(client_id, "World saved")

    return True


def register_save_command() -> None:
    """
    Register the 'save' command callback with the command registry.
    """
    node = register_command(
        name="save",
        help_text="/save - save the world",
        callback=_save_callback,
    )
    set_command_executable(node)


# Register the command at import time
register_save_command()