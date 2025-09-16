from functools import wraps
import base64


def catch_error_and_return(func):
    @wraps(func)
    def _catch_error_and_return(*args, **kwargs):
        func_name = func.__name__
        print(func_name + " was called")
        try:
            return func(*args, **kwargs)
        except Exception as ex:
            print(f"Error with {func_name}: {ex}")
            return f"Error with {func_name}: {ex}"

    return _catch_error_and_return


def base64_decode(file_base64):
    return base64.b64decode(file_base64)
