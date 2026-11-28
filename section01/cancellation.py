def can_cancel(elapsed_minutes: int) -> bool:
    if elapsed_minutes < 15:
        return True
    else:
        return False